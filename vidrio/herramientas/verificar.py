#!/usr/bin/env python3
"""Revisa la skin, el plugin y el repositorio antes de publicarlos.

Desde la 1.18 cada Kodi de casa instala solo la versión que publica el homelab (y Vidrio la instala él mismo si Kodi no
lo hace). Un error de sintaxis en service.py o un XML roto llegaría a todos los equipos a la vez, y con service.py roto
tampoco llegaría el arreglo: habría que reinstalar a mano en cada uno. Esto lo frena antes, sin Kodi ni dispositivos:

- Python: todos los .py compilan con la sintaxis de Python 3.11 (Kodi 21 de Android y Mac; el Apple TV trae 3.14).
- XML: todos los .xml de los add-ons están bien formados (skin, settings.xml, addon.xml).
- addon.xml: el id coincide con la carpeta, la versión es x.y.z y la skin no pide un plugin más nuevo que el que hay.
- Textos: cada número de texto del plugin que se usa (ADDON.getLocalizedString, settings.xml, $ADDON[...] en la skin)
  existe en todos los strings.po, y ningún strings.po repite un número.
- Posiciones: la regla de "terminado" de la 1.19.0 (faltan 20 s o menos) y la de "apenas empezado" (menos de 2 min).
- Versión (con --publicar): si la skin o el plugin cambiaron desde la última versión publicada (etiqueta vX.Y.Z) pero
  su addon.xml sigue con el mismo número, Kodi no lo actualizaría: hay que subir la versión.

Uso: python3 herramientas/verificar.py [--publicar]
repo.py lo corre solo y no arma el repositorio si algo falla. Termina con código 1 si hay errores.
"""
import ast
import glob
import importlib.util
import os
import re
import subprocess
import sys
import tempfile
import types
import xml.etree.ElementTree as ET

VIDRIO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAIZ = os.path.dirname(VIDRIO)
ADDONS = ['plugin.video.vidrio', 'skin.vidrio', 'repository.vidrio']
CARPETAS_PY = ADDONS + ['herramientas', 'homelab', 'fork']
PYTHON_MINIMO = (3, 11)
PLUGIN = os.path.join(VIDRIO, 'plugin.video.vidrio')


def _rel(ruta):
    return os.path.relpath(ruta, RAIZ)


def _archivos(carpeta, extension):
    for raiz, dirs, archivos in os.walk(os.path.join(VIDRIO, carpeta)):
        dirs[:] = sorted(d for d in dirs if d != '__pycache__')
        for nombre in sorted(archivos):
            if nombre.endswith(extension):
                yield os.path.join(raiz, nombre)


def _leer(ruta):
    with open(ruta, encoding='utf-8') as fh:
        return fh.read()


def numero(v):
    return tuple(int(x) for x in re.findall(r'\d+', v or '0'))


def revisar_python():
    errores = []
    for carpeta in CARPETAS_PY:
        for ruta in _archivos(carpeta, '.py'):
            try:
                ast.parse(_leer(ruta), ruta, feature_version=PYTHON_MINIMO)
            except SyntaxError as e:
                errores.append(f'{_rel(ruta)}:{e.lineno}: {e.msg}')
    return errores


def revisar_xml():
    errores = []
    for carpeta in ADDONS:
        for ruta in _archivos(carpeta, '.xml'):
            try:
                ET.parse(ruta)
            except ET.ParseError as e:
                errores.append(f'{_rel(ruta)}: XML mal formado ({e})')
    return errores


def cabecera(carpeta):
    raiz = ET.parse(os.path.join(VIDRIO, carpeta, 'addon.xml')).getroot()
    pide = {imp.get('addon'): imp.get('version') for imp in raiz.iter('import')}
    return raiz.get('id'), raiz.get('version'), pide


def revisar_addons():
    errores, versiones, pedidos = [], {}, {}
    for carpeta in ADDONS:
        try:
            aid, ver, pide = cabecera(carpeta)
        except (OSError, ET.ParseError) as e:
            errores.append(f'{carpeta}/addon.xml: no se pudo leer ({e})')
            continue
        if aid != carpeta:
            errores.append(f'{carpeta}/addon.xml: el id es "{aid}" y la carpeta "{carpeta}"')
        if not re.fullmatch(r'\d+\.\d+\.\d+', ver or ''):
            errores.append(f'{carpeta}/addon.xml: versión "{ver}" (tiene que ser x.y.z)')
        versiones[carpeta], pedidos[carpeta] = ver, pide
    for carpeta, pide in pedidos.items():
        for otro, minima in pide.items():
            if otro in versiones and numero(minima) > numero(versiones[otro]):
                errores.append(f'{carpeta} pide {otro} {minima} y el de este repositorio es {versiones[otro]}')
    return errores


def _textos(ruta):
    ids = re.findall(r'^msgctxt\s+"#(\d+)"', _leer(ruta), re.M)
    repetidos = sorted({i for i in ids if ids.count(i) > 1})
    return set(ids), repetidos


def revisar_textos():
    errores = []
    usados = {}
    for ruta in list(_archivos('plugin.video.vidrio', '.py')):
        for n in re.findall(r'ADDON\.getLocalizedString\(\s*(\d+)\s*\)', _leer(ruta)):
            usados.setdefault(n, _rel(ruta))
    ajustes = os.path.join(PLUGIN, 'resources', 'settings.xml')
    for n in re.findall(r'\blabel="(\d{5})"', _leer(ajustes)) + re.findall(r'<(?:label|heading|help)>(\d{5})<',
                                                                           _leer(ajustes)):
        usados.setdefault(n, _rel(ajustes))
    for ruta in _archivos('skin.vidrio', '.xml'):
        for n in re.findall(r'\$ADDON\[plugin\.video\.vidrio (\d+)\]', _leer(ruta)):
            usados.setdefault(n, _rel(ruta))
    for po in sorted(glob.glob(os.path.join(PLUGIN, 'resources', 'language', '*', 'strings.po'))):
        ids, repetidos = _textos(po)
        if repetidos:
            errores.append(f'{_rel(po)}: números repetidos {", ".join(repetidos)}')
        for n in sorted(set(usados) - ids):
            errores.append(f'{_rel(po)}: falta el texto #{n} (se usa en {usados[n]})')
    return errores


def _cargar_posiciones(perfil):
    """Carga resources/lib/posiciones.py con xbmcaddon y xbmcvfs de mentira (perfil en una carpeta temporal)."""
    falsos = {}
    xbmcaddon = types.ModuleType('xbmcaddon')
    xbmcaddon.Addon = lambda *a: types.SimpleNamespace(getAddonInfo=lambda clave: perfil)
    xbmcvfs = types.ModuleType('xbmcvfs')
    xbmcvfs.translatePath = lambda ruta: ruta
    for nombre, modulo in (('xbmcaddon', xbmcaddon), ('xbmcvfs', xbmcvfs)):
        falsos[nombre] = sys.modules.get(nombre)
        sys.modules[nombre] = modulo
    try:
        spec = importlib.util.spec_from_file_location(
            'vidrio_posiciones', os.path.join(PLUGIN, 'resources', 'lib', 'posiciones.py'))
        modulo = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(modulo)
        return modulo
    finally:
        for nombre, antes in falsos.items():
            if antes is None:
                sys.modules.pop(nombre, None)
            else:
                sys.modules[nombre] = antes


def revisar_posiciones():
    errores = []
    with tempfile.TemporaryDirectory() as perfil:
        try:
            p = _cargar_posiciones(perfil)
        except Exception as e:  # noqa: BLE001 (cualquier falla al importar es un error a reportar)
            return [f'posiciones.py no carga: {e!r}']
        casos = [
            # (descripción, posición, total, debería quedar anotado)
            ('episodio de 30 min cortado en los créditos (93 %)', 1674, 1800, True),
            ('faltan exactamente 20 s', 1780, 1800, False),
            ('faltan 5 s', 1795, 1800, False),
            ('apenas empezado (90 s)', 90, 1800, False),
        ]
        for texto, posicion, total, anotado in casos:
            p.anotar('serie.mkv', 600, 1800)  # punto previo, para ver que "apenas empezado" no lo borra
            p.anotar('serie.mkv', posicion, total)
            quedo = p.punto('serie.mkv')
            if posicion < p.MINIMO:
                if quedo != (600.0, 1800.0):
                    errores.append(f'posiciones: {texto}: borró o cambió el punto anterior ({quedo})')
            elif bool(quedo) != anotado:
                errores.append(f'posiciones: {texto}: {"debería" if anotado else "no debería"} quedar anotado')
        if p.anotar('x.mkv', 500, 0) is not None or p.anotar('', 500, 1000) is not None:
            errores.append('posiciones: anotó algo sin archivo o sin duración')
    return errores


def _git(*args):
    r = subprocess.run(['git', '-C', RAIZ, *args], capture_output=True, text=True)
    return r.returncode, r.stdout.strip()


def revisar_version():
    """Errores si la skin o el plugin cambiaron desde la última etiqueta publicada sin subir el número de versión."""
    codigo, etiqueta = _git('describe', '--tags', '--abbrev=0', '--match', 'v[0-9]*')
    if codigo or not etiqueta:
        return [], 'sin etiquetas vX.Y.Z: no se revisó el número de versión'
    errores = []
    for carpeta in ('plugin.video.vidrio', 'skin.vidrio'):
        ruta = f'vidrio/{carpeta}'
        codigo, _ = _git('diff', '--quiet', etiqueta, '--', ruta)
        if codigo == 0:
            continue
        codigo, antes = _git('show', f'{etiqueta}:{ruta}/addon.xml')
        if codigo:
            continue
        m = re.search(r'<addon[^>]*\sversion="([^"]+)"', antes)
        ahora = cabecera(carpeta)[1]
        if m and numero(ahora) <= numero(m.group(1)):
            errores.append(f'{carpeta} cambió desde {etiqueta} y sigue en la versión {ahora}: '
                           'subila en su addon.xml o Kodi no lo va a actualizar')
    return errores, None


def verificar(publicar=False):
    """Corre todo, imprime el resultado y devuelve la lista de errores."""
    partes = [('Python', revisar_python), ('XML', revisar_xml), ('addon.xml', revisar_addons),
              ('textos', revisar_textos), ('posiciones', revisar_posiciones)]
    errores = []
    for nombre, funcion in partes:
        encontrados = funcion()
        print(f'{"ok " if not encontrados else "MAL"} {nombre}')
        errores += encontrados
    if publicar:
        encontrados, aviso = revisar_version()
        print(f'{"ok " if not encontrados else "MAL"} versión' + (f' ({aviso})' if aviso else ''))
        errores += encontrados
    for e in errores:
        print('  -', e)
    return errores


def main():
    sys.exit(1 if verificar('--publicar' in sys.argv) else 0)


if __name__ == '__main__':
    main()
