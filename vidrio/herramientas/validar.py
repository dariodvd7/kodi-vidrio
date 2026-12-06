#!/usr/bin/env python3
"""Revisa los addon.xml antes de empaquetar (lo corre GitHub Actions en cada push, PR y tag).

- Cada addon.xml (plugin, skin, repositorio) es XML válido, su id coincide con la carpeta y la versión es X.Y.Z.
- La versión del plugin que pide la skin no es mayor que la del plugin.
- Todos los .py del plugin compilan.
- Con --tag vX.Y.Z: el tag coincide con la versión del plugin.

Uso: python3 herramientas/validar.py [--tag v1.19.0]
"""
import os
import re
import sys
import xml.etree.ElementTree as ET

VIDRIO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ADDONS = ['plugin.video.vidrio', 'skin.vidrio', 'repository.vidrio']
VERSION = re.compile(r'^\d+\.\d+\.\d+$')


def numeros(version):
    return tuple(int(n) for n in version.split('.'))


def main():
    errores = []
    versiones = {}
    raices = {}
    for carpeta in ADDONS:
        ruta = os.path.join(VIDRIO, carpeta, 'addon.xml')
        try:
            raiz = ET.parse(ruta).getroot()
        except (OSError, ET.ParseError) as e:
            errores.append(f'{carpeta}/addon.xml no se puede leer: {e}')
            continue
        raices[carpeta] = raiz
        if raiz.tag != 'addon':
            errores.append(f'{carpeta}/addon.xml: la raíz es <{raiz.tag}>, no <addon>')
        if raiz.get('id') != carpeta:
            errores.append(f'{carpeta}/addon.xml: id="{raiz.get("id")}" no coincide con la carpeta')
        version = raiz.get('version') or ''
        if not VERSION.match(version):
            errores.append(f'{carpeta}/addon.xml: versión "{version}" no es X.Y.Z')
        else:
            versiones[carpeta] = version
        if raiz.find("extension[@point='xbmc.addon.metadata']") is None:
            errores.append(f'{carpeta}/addon.xml: falta la extensión xbmc.addon.metadata')
        print(f'{carpeta} {version}')

    plugin = versiones.get('plugin.video.vidrio')
    skin = raices.get('skin.vidrio')
    if plugin and skin is not None:
        pide = skin.find("requires/import[@addon='plugin.video.vidrio']")
        if pide is not None and VERSION.match(pide.get('version') or '') \
                and numeros(pide.get('version')) > numeros(plugin):
            errores.append(f'skin.vidrio pide plugin.video.vidrio {pide.get("version")} y el plugin es {plugin}')

    for raiz_dir, dirs, archivos in os.walk(os.path.join(VIDRIO, 'plugin.video.vidrio')):
        dirs[:] = [d for d in dirs if d != '__pycache__']
        for nombre in archivos:
            if nombre.endswith('.py'):
                ruta = os.path.join(raiz_dir, nombre)
                try:
                    with open(ruta, encoding='utf-8') as fh:
                        compile(fh.read(), ruta, 'exec')
                except (SyntaxError, UnicodeDecodeError) as e:
                    errores.append(f'{os.path.relpath(ruta, VIDRIO)} no compila: {e}')

    if '--tag' in sys.argv:
        tag = sys.argv[sys.argv.index('--tag') + 1]
        if plugin and tag != f'v{plugin}':
            errores.append(f'el tag {tag} no coincide con la versión del plugin ({plugin}): '
                           f'subir version= en plugin.video.vidrio/addon.xml o usar el tag v{plugin}')

    for error in errores:
        print('ERROR:', error, file=sys.stderr)
    sys.exit(1 if errores else 0)


if __name__ == '__main__':
    main()
