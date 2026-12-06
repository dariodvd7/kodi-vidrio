# Vidrio: skin estilo Apple TV para Kodi

Inicio al estilo de la app TV del Apple TV, pensado para Kodi 22 **sin biblioteca** en el Apple TV (también anda en
Kodi 21 de la Mac).

- **Héroe arriba**: fanart del título con foco, etiqueta (PELÍCULA/SERIE y puntaje), título, año · géneros · duración ·
  clasificación, sinopsis en español y botón Ver/Episodios. El borde de abajo se difumina hacia el fondo.
- **Tráiler de fondo**: si el foco queda 3 segundos sobre un título, el servicio de `plugin.video.vidrio` reproduce el
  tráiler de YouTube en modo ventana y la skin lo muestra en el héroe. Se corta al mover el foco o salir del inicio.
- **Barra de vidrio** arriba: Inicio, Películas, Series, Géneros, Buscar, Archivos, Ajustes, Salir.
- **Control**: ▲▼ entre filas y hasta la barra; ◀▶ entre pestañas. Atrás en una fila sube a la barra; Atrás en la
  barra cierra Kodi. El vidrio es simulado
  (Kodi no tiene desenfoque en tiempo real): panel traslúcido con brillo y filete claro.
- **Filas**: Agregadas recientemente, Películas, Series, Acción, Comedia, Drama, Suspenso, Ciencia ficción. Tarjetas
  apaisadas con esquinas redondeadas; la enfocada crece y muestra el título.
- **Ficha** (`DialogVideoInfo.xml` propia): tapa el inicio, fanart difuminado, título, datos, lema y sinopsis en
  español, panel de vidrio con título original, género, duración, clasificación y estudio, y botones de vidrio
  Reproducir / Reanudar / Ver tráiler. Las películas y episodios se reproducen a través del add-on
  (`?reproducir=`), así Kodi no reemplaza los datos con los del scraper de la carpeta (en inglés).
- **Pantalla de Películas / Series** (`Custom_1151_VidrioGrilla.xml`, ventana 1151, pestañas de la barra):
  encabezado con el título enfocado (fanart difuminado, datos, sinopsis), píldoras de orden (A-Z, Recientes, Año,
  Puntaje: `?orden=`) y grilla de pósters con esquinas redondeadas. Una película abre la ficha; una serie, su pantalla.
- **Géneros** (`Custom_1153_VidrioGeneros.xml`, ventana 1153): tarjetas de vidrio con el fondo del título mejor
  puntuado de cada género (uno distinto por género), nombre y cantidad; los más grandes primero. Abre la grilla 1151
  con `Vidrio.GrillaQ=genero=…` y `Vidrio.GrillaTitulo`.
- **Ventanas internas de Kodi en vidrio** (diálogos, ajustes de subtítulos/audio, menús, listas, teclado, ajustes de
  add-ons, páginas de configuración): `herramientas/vidrio_global.py` reemplaza en los XML de Estuary los fondos de
  diálogo, barras de foco y botones por `glass_dialog`, `glass_focus` y `glass_nofo`, y ajusta `colors/defaults.xml`
  (foco blanco, fondos oscuros). El fondo común de diálogos (`DialogBackgroundCommons` en `Includes.xml`), el menú
  contextual y el teclado se cambiaron a mano: panel de vidrio, sin franja de encabezado ni logo, fondo más oscuro.
- **Búsqueda** (`Custom_1152_VidrioBuscar.xml`, ventana 1152, pestaña Buscar): campo de vidrio; vacío muestra lo agregado
  últimamente; con texto busca películas y series sin acentos ni mayúsculas, por título, título original y género
  (`?buscar=1&ventana=1&texto=`), ordenado por cuánto coincide.
- **Pantalla de serie** (`Custom_1150_VidrioSerie.xml`, ventana 1150): encabezado con fanart difuminado, título, datos y
  sinopsis; temporadas como píldoras de vidrio y episodios como tarjetas de vidrio con la captura del episodio (Jellyfin la sirve
  achicada a 640 px en `http://192.168.1.50:8097/Items/<id>/Images/Primary`, sin sesión), número, título, duración y
  sinopsis. Se abre desde el inicio, la pestaña Series y Buscar (`?abrir_serie=`). Elegir un episodio lo reproduce.
  El catálogo usa el texto después de `S01E05` del nombre del archivo, o "Episodio N", cuando Jellyfin no tiene título
  del episodio, el título original de Sonarr cuando TMDb no tiene título en español (Jellyfin deja "Episodio N"; quedan
  95 de 1823 sin título), y los datos de Radarr cuando Jellyfin no identificó una película.
- **Reproductor** (`VideoOSD.xml` propia): panel de vidrio con título, barra de avance, tiempo, "Termina a las", tiempo
  restante, audio y subtítulos en uso, y botones Pausa/Reproducir, −10 s, +10 s, **Subtítulos** (osdsubtitlesettings),
  **Audio** (osdaudiosettings), **Buscar subtítulos** (a4kSubtitles), Siguiente, Más y Detener. La barra de Estuary de
  arriba y la de avance se ocultan mientras están los controles.
- **Ajustes** (`Settings.xml` propia): tarjetas de vidrio en tres secciones: Vidrio (tráileres y subtítulos, proveedores
  de subtítulos, actualizar catálogo, YouTube), Kodi y Herramientas.
- **Subtítulos en español**: el servicio deja español como idioma preferido y a4kSubtitles con búsqueda y descarga
  automática. Si el video trae subtítulos en español, se usan; si no, a4kSubtitles los busca y baja solo.

## Piezas
| Carpeta | Qué es |
|---|---|
| `skin.vidrio/` | La skin: copia de Estuary 21 (GPL-2 / CC BY-SA 4.0) con `Home.xml` nuevo, `Includes_Vidrio.xml` y texturas en `media/vidrio/`. El resto de las ventanas (ficha, reproductor, ajustes) son las de Estuary. Pide `xbmc.gui` 5.17.0: sirve para Kodi 21 y 22. |
| `plugin.video.vidrio/` | Add-on: listados con datos completos (`?lista=peliculas|series|recientes|generos`, `?genero=`, `?serie=`, `?buscar=1`) y servicio (tráiler de fondo y subtítulos). |
| `homelab/catalogo.py` | Arma `/srv/kodi-addons/vidrio/catalogo.json` (Samba `KodiAddons`) con textos en español de Jellyfin (es-419), tráileres de Radarr y Jellyfin, y duración de Radarr/Sonarr. Instalado en `/opt/kodi-artwork/`, corre a diario a las 04:15 después de `caratulas.py`. |
| `herramientas/` | `texturas.py` (genera las texturas), `includes.py` (genera `Includes_Vidrio.xml`; no editar ese archivo a mano), Home original de Estuary. |
| `dist/` | Zips e IPA armados (fuera de git; `herramientas/zips.py`, `fork/armar_ipa.py`; publicados en Releases). |

## Títulos y sinopsis
`homelab/catalogo.py`: el título es el original si la película o serie es de habla inglesa o española (idioma original
de Radarr/Sonarr); si no, el título en español. El título en español queda en `titulo_es` y la búsqueda lo usa
("21 gramos" encuentra *21 Grams*). Se quita el año pegado al final. La sinopsis va en español: si Jellyfin la tiene
en inglés o vacía, se pide a Seerr (TMDb, es-MX y después es-ES); si TMDb no la tiene, sale de
`homelab/sinopsis_es.json` (traducciones propias, por `movie:<tmdb>`, `tv:<tmdb>` o `tv:carpeta:<carpeta>`; el
catálogo avisa cuáles faltan). Si Jellyfin identificó mal una película (otro código de TMDb que Radarr) o dejó el
nombre del archivo, valen los datos de Radarr y el título y la sinopsis en español de Seerr. En el homelab,
`sinopsis_es.json` va al lado de `catalogo.py` en `/opt/kodi-artwork/`.

## Red de casa (`local.json`)
Si Kodi usa la skin y el plugin directo desde esta carpeta (enlaces simbólicos, como en el Mac), el catálogo por
defecto es el de ejemplo: poner la ruta real en los ajustes del plugin (`addon_data/plugin.video.vidrio/settings.xml`,
ajuste `catalogo`).

En el repositorio la IP del homelab es la de ejemplo, `192.168.1.50`. La real va en `vidrio/local.json` (fuera de git;
copiar `local.ejemplo.json`): `herramientas/zips.py` y `fork/armar_ipa.py` la ponen en el catálogo del plugin al
empaquetar (con `--generico`, la de ejemplo). En el homelab, `catalogo.py` la toma de la variable `VIDRIO_HOMELAB`
(sin ella usa la de ejemplo): en el cron, `VIDRIO_HOMELAB=<ip> /opt/kodi-artwork/catalogo.py`.

## Instalar
1. En Kodi: Add-ons → Instalar desde un archivo zip → `smb://192.168.1.50/KodiAddons/` → `plugin.video.vidrio-1.3.6.zip`,
   después `skin.vidrio-1.3.2.zip` (versiones actuales: add-on 1.3.6, skin 1.3.2). La skin pide el add-on, por eso va
   primero.
2. Para tráileres: instalar YouTube (`plugin.video.youtube`) del repositorio oficial. Funciona sin clave propia de la API.
3. Interfaz → Skin → Vidrio.

## YouTube en macOS/tvOS (parche)
El add-on de YouTube sirve el manifiesto del tráiler desde un servidor local. En macOS y tvOS su función
`get_connect_address` falla (conectar un socket UDP al puerto 0 da Errno 49) y usa `xbmc.getIPAddress()`, que en el
Apple TV devolvía 10.207.65.146, una IP que no conecta: error "Cannot download the stream manifest file". El servicio de
Vidrio agrega al final de `plugin.video.youtube/.../kodion/network/http_server.py` una versión de esa función que usa
127.0.0.1 cuando el servidor escucha ahí, pone `kodion.http.listen` en 127.0.0.1 y reinicia el add-on de YouTube. Lo
revisa cada ~5 minutos, así que se vuelve a aplicar si YouTube se actualiza y pisa el archivo. Se puede desactivar
apagando "Reproducir el tráiler de fondo" en los ajustes de Vidrio.

Si los tráileres fallan dos veces seguidas, el servicio no los vuelve a intentar hasta reiniciar Kodi (cada fallo
muestra un cartel de error).

**Tubed** (`plugin.video.tubed` 2.0.0, el "Tube" del repositorio oficial) quedó instalado en el Apple TV, pero no sirve:
su código para obtener el video es de 2021 y YouTube ya no le responde (`ContentNoResponse`).

## Trakt (seguimiento de lo que se ve)
- Add-on oficial **Trakt** (`script.trakt` 3.9.0, repositorio de Kodi). Identifica lo reproducido fuera de la biblioteca
  con la propiedad `Window(home).script.trakt.ids`: el add-on Vidrio la pone al reproducir (`?reproducir=`) con los
  códigos de la película (TMDb, IMDb) o de la serie (TVDB, TMDb, IMDb); temporada y episodio salen del reproductor.
  Los códigos vienen del catálogo (Radarr/Sonarr, y Jellyfin si faltan): 252/252 películas, 90/91 series.
- El servicio de Vidrio deja Trakt sin la pregunta para puntuar al terminar (`rate_movie`, `rate_episode`), con **Excluir HTTP** activado (los tráileres de YouTube llegan por http y no deben
  contar) y **Excluir plugins** desactivado.
- **Siguiente episodio**: "Continuar viendo" suma, de las series del historial de Trakt (`/sync/history/episodes`),
  el episodio que sigue al último que terminaste (si no hay otro a medias de esa serie), todo ordenado por fecha.
  La fila se recarga al volver Kodi de segundo plano o del reposo (Android deja Kodi vivo y el inicio no se recarga
  solo), al arrancar el servicio y cada 5 minutos con el inicio en pantalla: lo visto en otro equipo aparece.
- **Continuar viendo** (fila 5100, la primera del inicio) y pestaña **Trakt** (grilla 1151 con `lista=trakt`): salen de
  Trakt (`/sync/playback` y `/sync/watchlist`) con el token y el cliente de script.trakt (`resources/lib/trakt.py`, sin
  otra vinculación), cruzados con el catálogo por TMDb/IMDb/TVDB. Elegir uno reproduce con `?reproducir=…&desde=<%>`
  (propiedad `StartPercent`): retoma donde quedó. La tarjeta muestra la barra de progreso y "Te quedan …". Las
  respuestas se guardan 1 min (lista: 10 min); al cortar algo que no sea un tráiler, el servicio borra esa caché a los
  8 s y cambia `Window(home).Property(Vidrio.Trakt)`, que va en la ruta de la fila: la skin la recarga. La fila se
  oculta si no hay nada, y la navegación la saltea. Kodi no recarga una lista oculta: la lista 5099, fuera de la
  pantalla y siempre activa, carga lo mismo, y la fila aparece (y se carga) cuando esa tiene algo. `PlayMedia` desde el inicio deja el video detrás del inicio (se
  oye pero no se ve): el servicio pasa a pantalla completa, una sola vez, cada video del usuario que arranca con el
  inicio en pantalla. El plugin trae su propio `_scproxy.py` para que `urllib` ande en
  el Apple TV.
- Vincular la cuenta: Ajustes de Trakt → Autorizar (o `RunScript(script.trakt,action=auth_info)`), y en
  https://auth.trakt.tv/activate ingresar el código que muestra Kodi.
- Mac y Apple TV: instalado, vinculado y probado (22/11: "21 gramos" llega con sus códigos y el corte pasado el 1 %).
- En el Apple TV el Python de Kodi 22 RC2 no trae `_scproxy` y `urllib.request` lo importa: el servicio de Trakt no
  arranca ("No module named '_scproxy'"). `script.module.dateutil-2.8.2.1-kodi.zip` (en `KodiAddons` y `dist/`) es el
  dateutil 2.8.2 con un `_scproxy.py` mínimo; Trakt depende de dateutil, así que lo encuentra. `requests` 2.31.0.1 trae
  el mismo arreglo para YouTube.

## Apple TV: ajustes que no hay que cambiar
El 22/11 Kodi en el Apple TV se cerraba a los 2-3 segundos de abrir, con el inicio ya dibujado y sin error en el log.
Se arregló reinstalando Kodi limpio con atvloadly (borrar la app en el Apple TV y `POST /api/apps/1/reinstall`). Los
datos viejos tenían la interfaz en 3840x2160 a 23,98 Hz, y Kodi usaba el teclado de tvOS: abrirlo cerraba Kodi. En la
instalación nueva quedaron:
- `input.tvosusekodikeyboard` = activado (teclado de Kodi, no el de tvOS).
- `videoplayer.adjustrefreshrate` = 0 (no cambia la frecuencia al reproducir) y `videoscreen.screenmode` = DESKTOP.
- Idioma `resource.language.es_ar`, país Argentina, subtítulos en español.
- En el Apple TV: Ajustes → Video y audio → Ajustar contenido desactivado.
Kodi guarda los ajustes al salir: si se cierra solo, los cambios hechos por JSON-RPC en esa sesión se pierden.
Las imágenes de las carpetas de películas se achicaron (carátula 1000x1500, fondo 1920x1080); `caratulas.py` copia
las nuevas a tamaño completo.

## Kodi Vidrio (IPA con todo adentro)
`fork/armar_ipa.py` arma `dist/Kodi-Vidrio-22.0rc2.ipa` a partir del IPA oficial (`../Kodi-22.0rc2-tvos.ipa`), sin
recompilar Kodi:
- Se llama **Kodi Vidrio** y su identificador es `org.xbmc.kodi-tvos.vidrio`: se instala al lado del Kodi oficial, con
  sus propios datos.
- Trae adentro (en `addon-manifest.xml` como opcionales, así arrancan activos) la skin y el plugin Vidrio de este
  repositorio, YouTube (con el parche de conexión local ya aplicado), Trakt y su botón de lista, el español de
  Argentina y sus dependencias, bajados del repositorio oficial de Kodi 22 ("piers"), y a4kSubtitles con su
  repositorio (`fork/extra/`).
- Valores de fábrica: skin Vidrio, `es_ar`, Argentina, subtítulos en español, teclado de Kodi, sin cambio de
  frecuencia, orígenes desconocidos y control remoto (JSON-RPC 9090) activados.
- `_scproxy.py` en el Python de la app: ya no hacen falta los requests/dateutil parcheados.
- Trakt no viene vinculado (es de cada cuenta): la primera vez muestra el código para https://auth.trakt.tv/activate.

Rearmar (otra versión de Vidrio o de Kodi: `--ipa` y `--salida`): `python3 fork/armar_ipa.py`. Instalar con
atvloadly: página del Apple TV → IPA URL (servir el archivo un rato con `python3 -m http.server` en el Mac) o IPA
file, la cuenta, "Remove extensions" activado. Instalado y probado el 22/11 (arranca con todo puesto, sin errores).
Reinstalar encima conserva los ajustes de Kodi (están en NSUserDefaults) pero borra los datos de los add-ons
(`Library/Caches`): hay que volver a vincular Trakt. El servicio recarga "Continuar viendo" solo al vincularlo (y
otra vez a los 70 s: recién vinculada, Trakt puede responder la lista vacía). Para actualizar solo Vidrio sin perder
Trakt: agregar `smb://<homelab>/KodiAddons/` como fuente e instalar `plugin.video.vidrio-<versión>.zip` encima.

## Android TV (TCL)
Kodi 21.2 en un TCL Smart TV Pro (Android TV 11): solo la skin y el plugin, sin IPA. Pasos: activar el control remoto
(`services.esallinterfaces`) y los orígenes desconocidos, agregar `smb://<homelab>/KodiAddons/` como fuente, instalar
`plugin.video.vidrio` y `skin.vidrio` desde zip, el español (Argentina), YouTube y Trakt del repositorio oficial y
a4kSubtitles (repositorio y add-on) desde zip; país Argentina, subtítulos en español, sin cambio de frecuencia; skin
Vidrio y vincular Trakt. En Android no hacen falta `_scproxy` ni el teclado de tvOS; el parche de YouTube no molesta.

## Guía de TV y DGO
- `homelab/guia.py` (cron cada 3 h, `/etc/cron.d/kodi-guia`) arma `guia.json` al lado del catálogo con la programación
  de open-epg.com (XMLTV público `argentina.xml.gz`, horarios en UTC; en diciembre de 2026 open-epg unió en ese
  archivo los viejos `argentina1/2/3`, que ahora dan 404) y los
  logos de la lista pública de canales de DIRECTV Argentina (iptv-org/epg). Desde una hora antes hasta 36 horas
  después, canales agrupados (Aire, Noticias, Deportes, Películas y series, Infantiles, Documentales, Música,
  Internacionales, Otros), sin entradas de apps, radios ni canales para adultos. Rechaza XML con DOCTYPE/ENTITY.
  Si ninguna fuente trae programación sale con error y deja la guía anterior (salud.py avisa que no se actualiza).
  Con el archivo unido los ids cambiaron ("EL TRECE.ar" pasó a "ElTrece.ar"): el id viejo va en `otros_ids` para
  que "Mis canales" guardado en cada equipo siga andando. TNT Sports (básico) no está en el archivo nuevo.
- Plugin: `?lista=guia&grupo=<grupo>` (canales con el programa al aire, horario, "Quedan …", lo que sigue y la barra
  de progreso por `setResumePoint`). La guía se guarda 10 min en el perfil.
- Skin: ventana 1154 (`herramientas/guia_ventana.py` genera `Custom_1154_VidrioGuia.xml` e `Includes_Guia.xml`).
  En Android la pestaña se llama **DGO**: elegir un canal o "Abrir DGO" abre la app (`StartAndroidActivity
  (com.directv.dtvlatam)`), que se ve fuera de Kodi (DRM Widevine, sin API pública); "Atrás" vuelve a Kodi. En el
  Apple TV la pestaña es **Guía** (Kodi para tvOS no tiene ningún comando para abrir otra app; ver abajo).
- **Enlaces de DGO en Android** (APK `com.directv.dtvlatam` 5.82.0, `DeepLinkKt.processDeepLink`, visto con JADX):
  `SplashRouterActivity` acepta cualquier `dtvmobile://` o `dtvbrazil://`. Rutas: `dtvmobile://live` (o `main`,
  `watch`, `sports`, `kids`) abre esa pestaña; `…/home/lander/<canal>` la página de un canal; `…/player/<tipo>/<id>`
  y `…/home/pdp/<tipo>/<id>` un contenido. El canal y el id son internos de DGO (solo los da su API privada; los
  logos públicos `stations/<canal>.png` devuelven la misma imagen para cualquier nombre), así que la guía del TCL abre
  **TV en vivo** (skin 1.3.4, probado en el TCL):
  `StartAndroidActivity(com.directv.dtvlatam,android.intent.action.VIEW,,dtvmobile://dgo/home/live?reopened=true,268468224,,,,com.directvgo.presentation.tv.splash.router.SplashRouterActivity)`.
  Tres detalles: Kodi arma el intent con `setDataAndType(enlace, "")` y ese tipo vacío no coincide con el filtro de DGO,
  así que hay que nombrar la clase (con la clase explícita Android no compara filtros; sin ella DGO abría su inicio);
  las banderas `NEW_TASK | CLEAR_TASK` hacen que DGO arranque de cero y procese el enlace aunque ya estuviera abierta;
  y `reopened=true` (solo en enlaces `/home/…`) saltea "¿Quién está viendo?" si ya hay un perfil activo.
  Páginas de marca (plugin 1.3.9): `…/home/lander/<clave>` con las claves de `landerUris` del JS de la web
  (`HBO`, `Universal`, `DISCOVERY`, `Lionsgate`, `ONDIRECTV`, `SERIES`, `movies`; distinguen mayúsculas). HBO,
  Universal y DISCOVERY muestran sus canales en vivo; `guia.clave_dgo` las asigna a esos canales y el resto abre TV en
  vivo. Una clave inexistente da "¡Ups! Algo pasó" (M2-1998).
  Canales puntuales (plugin 1.4.0, `guia.CANALES_DGO`): `…/player/live/<id>`. Los `CH01…` se sacaron de la web de
  DGO con sesión iniciada, tocando cada canal en su grilla y confirmando el nombre en su ficha (`/home/pdp/live/<id>`).
  En la tele ese enlace pasa por "¿Quién está viendo?" (DeepLinkKt no lee `reopened` en `/player/…`) y abre la ficha
  del canal (`tvPdpActivity`), con "Ver canal": dos clics, probado en el TCL.
  DGO no abre con la depuración USB activa. La app de tvOS no acepta ninguno de estos esquemas.
- **Abrir DGO en el Apple TV** (plugin 1.3.6, skin 1.3.1): el Python de Kodi para tvOS trae `ctypes`, y
  `resources/lib/abrir.py` llama a `openURL:options:completionHandler:` con el runtime de Objective-C, en el hilo
  principal (`dispatch_async_f`), y arma a mano el block que devuelve el resultado. Lo ejecuta el **servicio**
  (`Window(home).Property(Vidrio.Abrir)`; la ruta `?abrir=<enlace>` solo deja el pedido): si lo llamara el plugin,
  tvOS respondería cuando el proceso ya terminó y Kodi se cierra. DGO no acepta ningún esquema propio (se probaron 25,
  y `https://www.directvgo.com`), así que la guía abre su página de la App Store
  (`itms-apps://apps.apple.com/ar/app/id1349939060`), que queda con el foco en "Abrir": un clic más y entra.

## Probado
- Mac, Kodi 21.3: inicio, filas, datos en español, navegación con flechas, tráiler de YouTube de fondo con el
  difuminado; se corta al mover el foco.
- Apple TV, Kodi 22 RC2: navegación con flechas (filas ↔ barra de arriba ↔ pestañas) y tráiler de YouTube de fondo
  ("21 gramos", empieza en 480p).
- Diagnóstico: `plugin://plugin.video.vidrio/?log=kodi.log` (o `kodi.old.log`, con `desde=` y `cuantas=`) devuelve las
  líneas del log como listado, para leerlo por JSON-RPC con `Files.GetDirectory`. `?copiar_log=1` lo copia a
  `smb://192.168.1.50/KodiLogs/` (ese recurso se crea solo cuando hace falta y se borra después).

## Análisis de Kodi para tvOS
`../analisis/COMO-ESTA-HECHO.md`.

## Actualizaciones automáticas (repository.vidrio)

- `herramientas/repo.py --subir` arma el repositorio (`addons.xml`, su `.md5` y cada zip con su `.sha256`) con la IP
  real y lo sube al homelab, a `/srv/kodi-addons/repo`. Lo sirve un nginx de solo lectura (`homelab/kodi-repo/`,
  instalado en `/opt/kodi-repo`) en el puerto 8099, solo en la IP de la red local; cualquier otra ruta da 404.
- Para publicar: subir la versión en el `addon.xml` de la skin o el plugin y correr `repo.py --subir`.
- En cada Kodi, una sola vez: instalar `repository.vidrio-<versión>.zip` desde un zip (está en la carpeta compartida)
  y poner Ajustes → Sistema → Add-ons → Actualizaciones en **"Cualquier repositorio"**. Con "solo oficiales", Kodi no
  actualiza la skin ni el plugin (instalados desde un zip, origen "a mano") y para cambiarlos pide desinstalarlos,
  cosa que no puede porque la skin depende del plugin.
- El servicio del plugin (1.4.2+) pide `UpdateAddonRepos` al arrancar Kodi y al volver de segundo plano (como mucho
  cada 30 minutos), así una versión nueva llega al abrir Kodi y no en la revisión diaria.
- Kodi avisa en el log que el repositorio usa HTTP sin cifrar: es la red de casa; los zips se verifican con su sha256.
- Probado en el TCL: plugin 1.4.1 → 1.4.2 y repositorio 1.0.0 → 1.0.1 desde el homelab.

## Publicar una versión en GitHub (Releases)

El workflow `.github/workflows/addon.yml` corre `herramientas/validar.py` (addon.xml válidos, id y versión X.Y.Z,
los `.py` del plugin compilan, la skin no pide un plugin más nuevo que el del repositorio) y arma los zips con
`herramientas/zips.py --generico` (IP de ejemplo) en cada push a `main` y en cada PR. Los zips quedan como artefacto
de la corrida ("zips").

1. Subir `version=` en `plugin.video.vidrio/addon.xml` (y en `skin.vidrio/addon.xml` si cambió la skin), commit y
   merge a `main`.
2. Crear el tag con la versión del plugin y subirlo: `git tag v1.20.0 && git push origin v1.20.0`.
   Si el tag no coincide con la versión del plugin, el workflow falla y no publica nada.
3. El workflow crea el release `v1.20.0` como **borrador** con los dos zips y sus SHA-256. Si el release ya existía
   (creado a mano antes del tag), solo le adjunta o reemplaza los zips.
4. En GitHub → Releases: completar los cambios, subir el IPA si hay uno nuevo (`fork/armar_ipa.py --generico`, sigue
   siendo a mano porque necesita el IPA oficial de Kodi) y publicar.

El repositorio de casa (`repo.py --subir`) sigue aparte: el workflow no toca el homelab.

## Mis canales (plugin 1.5.0, skin 1.4.0)

- Primera fila de la guía (control 5610). La arma el plugin con `?lista=guia&grupo=Mis canales` a partir de
  `mis_canales.json` en el perfil del plugin: cada equipo tiene su lista. Sin elegir nada, arranca con
  `guia.MIS_INICIALES` (11 canales de aire, noticias y deportes).
- El botón "Mis canales" (5691, al lado de "Abrir DGO") abre un diálogo del plugin (`?editar_mis_canales=1`) con
  todos los canales y sus logos, los elegidos arriba y marcados. Al aceptar, el plugin cambia la propiedad
  `Window(home).Property(Vidrio.MisCanales)`, que va en la dirección de la fila, y Kodi la recarga.
- Es un botón y no el menú contextual porque en una ventana propia de la skin (1154) Kodi no abre el menú
  contextual de los elementos de una lista.
- Probado en el TCL; llegó por el repositorio sin tocar nada.

## Solo los canales de DGO (plugin 1.6.0)

- `homelab/canales_dgo.json`: los canales del plan de DGO, sacados de la grilla de TV en vivo de directvgo.com con
  la sesión de la casa (119; HBO no está: en su página figura con "Quiero verlo", la oferta para contratarlo).
  Si cambia el plan, se vuelve a sacar y se copia a `/opt/kodi-artwork/` en el homelab.
- `homelab/guia.py` marca cada canal con `"dgo": true/false` (`clave_dgo` quita país o región del nombre;
  `EQUIVALENTES_DGO` para los que se llaman distinto: TN = "Todo Noticias.", C5N, Nat Geo...). 88 de 163.
- El plugin oculta los `"dgo": false` en todas las filas menos "Mis canales" (ajuste "Mostrar en la guía solo los
  canales de DGO", activado por defecto). Sin el archivo, la guía muestra todo.
- Al copiar `guia.py` al homelab hay que dejarlo ejecutable (`chmod 755`): el cron lo corre directo.

## Un canal por señal (plugin 1.6.1)

- Las dos fuentes de open-epg llaman distinto al mismo canal. `homelab/guia.py` (`unir_duplicados`) une los que dan
  la misma `clave_dgo` (con `EQUIVALENTES_DGO`): queda el de más programación, con el logo de cualquiera y el nombre
  de `NOMBRE_UNIDO`; los ids de los otros van en `otros_ids` para que "Mis canales" no pierda ninguno. 163 -> 157.
- Unidos: A24 / América 24, CNN Internacional / CNN, Fox Sports / Fox Sports Argentina, Disney Junior / Disney Jr,
  Discovery Home & Health / Home & Health, Discovery ID / ID - Investigation Discovery. DHE no es Discovery Home &
  Health (otra programación) y queda aparte, oculto por no estar en DGO.
- Para buscar duplicados nuevos sirve comparar la programación: mismo programa a la misma hora (ojo, una fuente agrega
  ": subtítulo" al título).

## Trakt y el 80 %

- Trakt da por vista una película que se corta pasado el 80 % y la saca de "Continuar viendo" (pasó con Men in Black:
  retomada en 79 %, cortada en 85 %). Para devolverla: quitar esa vista (`/sync/history/remove` con su id) y guardar
  el progreso con `/scrobble/pause`; Trakt rechaza (422) un progreso de pausa mayor al 80 %, así que va 79,9 %.
- Plugin 1.7.0: el servicio anota en cada equipo dónde se cortó lo que se mira del homelab
  (`resources/lib/posiciones.py`, `posiciones.json` en el perfil; no cuenta tráileres, menos de 2 minutos ni más del
  95 %). "Continuar viendo" suma lo anotado que Trakt ya no muestra y lo retoma desde ese punto, salvo que el
  historial de Trakt diga que se vio después (por ejemplo, terminado en el otro equipo). Kodi guarda su propio punto,
  pero bajo la dirección con la que arrancó, que incluye el porcentaje de Trakt, y desde la lista no se encuentra.

## Aviso si falla el homelab

- `homelab/salud.py` (en `/opt/kodi-artwork/`, cron `/etc/cron.d/vidrio-salud` a los :40 de cada hora, con
  `VIDRIO_HOMELAB` = IP real) revisa: catálogo actualizado en las últimas 30 h y con películas y series; guía de menos
  de 7 h y con programación al aire en al menos 20 canales; repositorio (nginx 8099) publicando el plugin; Samba (445)
  atendiendo.
- Avisa por correo cuando algo empieza a fallar, cuando se arregla y un recordatorio por día si sigue. Usa el puente de
  correo de atvloadly (`atvloadly-mail-bridge`, con la cuenta SMTP en su `mail.env`): le hace el POST desde adentro de
  su contenedor con `docker exec`. El asunto llega como "[atvloadly] Vidrio: …".
- `salud.py --mostrar` muestra el estado sin mandar nada; `--prueba` manda un correo de prueba. Estado en
  `/var/lib/vidrio-salud/estado.json`, registro en `/var/log/vidrio-salud.log`.

## Backup de la configuración (plugin 1.8.0)

- El servicio hace un backup por día de cada Kodi (con Kodi abierto hace 10 minutos y nada sonando; si falla, reintenta
  a las 6 h) en `smb://<homelab>/KodiBackups/<equipo>/` (Android, tvOS, macOS, o el nombre que se le ponga a Kodi en Ajustes > Servicios), con los últimos 14. Ajustes del plugin: "Hacer un
  backup diario…" y "Carpeta del backup" (vacío = KodiBackups del homelab). `?respaldar=1` lo hace en el momento.
- Lleva `guisettings.xml`, `sources.xml`, `favourites.xml`, `advancedsettings.xml`, `profiles.xml`, `keymaps/`,
  `playlists/`, el `settings.xml` de cada add-on y de Vidrio también `mis_canales.json` y `posiciones.json`.
- Sin claves: fuera `script.trakt` y `passwords.xml`; en `guisettings.xml` y los `settings.xml` se vacían los ajustes
  cuyo id tiene como palabra entera token, password, key, api_key, auth, login, user, cookie, session, pin...
- En el homelab: `/srv/kodi-backups` (dueño `apple`), compartida como `[KodiBackups]` sin contraseña pero con
  escritura solo para la red de casa (por ejemplo `192.168.1.0/24`) (`hosts allow`). Copia de la configuración anterior de Samba en
  `/etc/samba/smb.conf.bak-*`.
- Restaurar (plugin 1.10.0, en cualquier equipo): ajustes de Vidrio > "Restaurar un backup" > equipo > fecha.
  `resources/lib/restaurar.py` aplica `guisettings.xml` con JSON-RPC (Kodi lo tiene en memoria y pisaría el archivo
  al salir; las listas van separadas por coma) y los ajustes de la skin con `Skin.SetBool/SetString`; copia orígenes,
  favoritos, atajos, listas, ajustes de add-ons y datos de Vidrio. No toca los ajustes de hardware (pantalla,
  frecuencia, salida de audio, red). Los ajustes con nombre de clave que el backup trae vacíos se quedan con el valor
  que tenga el equipo. Al final pide cerrar Kodi para que guarde todo; después, volver a vincular Trakt.
  `?restaurar=1&archivo=<zip>&prueba=1` cuenta lo que cambiaría sin tocar nada.
- La limpieza de claves no vacía valores verdadero/falso (hay interruptores con "user" o "login" en el nombre).

## Más canales directos a DGO (plugin 1.9.0)

- 76 nombres de la guía con su id de DGO (`guia.CANALES_DGO`): casi todo el plan. Sin enlace (abren TV en vivo):
  Volver, Net TV, Sony Movies, Studio Universal, Quiero, Hola TV, Rai y Telemundo, que solo están en la lista completa
  de la grilla web y esa lista cuelga la página antes de llegar.
- Cómo se sacaron: en la grilla de directvgo.com, con `history.pushState` interceptado para anotar el
  `/player/live/<id>` en lugar de ir; el toque se calcula desde el logo del canal (alt) y se usan los filtros
  (Infantil, Series & Shows, Películas, Locales & Noticias) para que la lista sea corta. Muestras confirmadas en
  `/home/pdp/live/<id>`.
- Discovery, Animal Planet y Universal dejaron de abrir su página de marca: abren el canal.

## Aviso de versión nueva (plugin 1.11.0)

- En el Apple TV, después de horas dormido en segundo plano, Kodi puede quedarse con un índice viejo de
  repository.vidrio (pide versiones que ya no están, 404) y no volver a pedirlo hasta cerrarse. Pasó el 23/11.
- El servicio pregunta al homelab qué versión publica (`resources/lib/version.py`, el `addons.xml` del
  `repository.vidrio` instalado) al arrancar, al volver de segundo plano y cada 6 horas. Si hay una más nueva, pide
  `UpdateAddonRepos`; si a los 20 minutos sigue atrasado, muestra un aviso ("Cerrá Kodi desde Apagar > Salir y volvé
  a abrirlo"), con el inicio en pantalla, nada sonando y como mucho cada 2 horas.
- El aviso va por JSON-RPC (`GUI.ShowNotification`): `Dialog().notification` no se ve cuando el plugin corre sin ventana propia (1.11.1, probado en el TCL).
- `?probar_aviso=1` muestra instalada y publicada (y avisa si está atrasado); `?probar_aviso=forzar` muestra el aviso.

## Deportes en vivo (plugin 1.12.0, skin 1.5.0)

- Fila "Deportes en vivo" arriba de todo en el inicio, **solo mientras hay un partido al aire** y solo de estas
  competencias: Primera División (LPF), Copa Argentina, Copa Libertadores, Copa Sudamericana y NFL. Cada tarjeta
  muestra los escudos, el resultado, el minuto, la competencia y el logo del canal; elegirla abre ese canal en DGO
  (Android) o la página de DGO en la App Store (tvOS), como la guía.
- `homelab/partidos.py` (en `/opt/kodi-artwork/`, cron `/etc/cron.d/vidrio-partidos` cada 2 minutos) pregunta al
  marcador público de ESPN (`site.api.espn.com`, sin cuenta) qué partidos están en juego y busca en `guia.json` el
  canal: el programa al aire que nombra a los dos equipos o, si la guía solo dice "Liga Profesional 2026", el que
  nombra la competencia y empezó cerca del partido. Escribe `/srv/kodi-addons/vidrio/partidos.json`.
  `partidos.py --mostrar` imprime lo que encontró sin escribir.
- La guía repite los partidos muchas veces (repeticiones): por eso qué está en vivo sale de ESPN y no de la guía.
- El servicio de Vidrio baja `partidos.json` cada minuto con el inicio en pantalla (en un hilo, nada reproduciéndose)
  y, si cambió algo, cambia `Window(home).Property(Vidrio.EnVivo)`: la skin recarga la fila. Un archivo de más de
  10 minutos (el cron dejó de andar) no muestra nada. Los partidos sin canal en la guía no se muestran.
- Prueba: `plugin://plugin.video.vidrio/?probar_envivo=1` pone un partido de muestra (Boca 1 - 0 Ind. Rivadavia,
  ESPN Premium) por 10 minutos; `?probar_envivo=0` lo saca.
- La fila es la lista 5120 (fuera de 5101-5110, que el servicio usa para los tráileres); la 5098, fuera de pantalla,
  la carga aunque esté oculta (como 5099 con "Continuar viendo"). Las variables del encabezado salen de
  `herramientas/includes.py`.

## Próximos partidos (plugin 1.13.0, skin 1.6.0)

- Fila "Próximos partidos" debajo de "Continuar viendo": los partidos de las mismas cinco competencias que empiezan en
  los próximos 7 días (como mucho 20; de la NFL, 3 por día, para que no tape al fútbol). Cada tarjeta muestra el día
  ("MAÑANA", "JUEVES 26"), los escudos, la hora y el canal si la guía ya llega a ese día ("Canal a confirmar" si
  no: la guía cubre uno o dos días). Elegir uno muestra un aviso con día, hora y canal.
- `homelab/partidos.py` agrega `"proximos"` a `partidos.json`: el calendario de ESPN por día (`?dates=AAAAMMDD`, 35
  pedidos) se baja cada 30 minutos a `/var/lib/vidrio-partidos/proximos.json`; el canal es lo que la guía pasa 10
  minutos después del comienzo.
- "Deportes en vivo" no cambia: arriba de todo, solo con partidos en juego. Las dos filas usan la misma tarjeta
  (`VidrioTarjetaPartido`) y el mismo include (`VidrioFilaPartidos`), en `herramientas/includes.py`; 5121 y su
  cargador 5097 en `Home.xml`.

## Catálogo sin homelab (plugin 1.14.0)

- Ajuste **Origen del catálogo**: Homelab (`catalogo.json`, como siempre) o **Carpetas**. Con Carpetas,
  `resources/lib/carpetas.py` arma el catálogo leyendo la carpeta de películas y la de series (locales, `smb://`,
  `nfs://`) y lo guarda en el perfil (`catalogo_carpetas.json`), con el mismo formato que el del homelab.
- Nombres: `Título (Año)/` por película (o el video suelto), y por serie `Season N`, `Temporada N`, `S0N` o los
  episodios sueltos (`S01E02`, `1x02`, `E02`). El título del episodio sale de TMDb o, si no, del nombre del archivo
  (lo de después del número, hasta la calidad).
- Datos: TMDb si hay clave (ajuste "Clave de TMDb": la API Key de v3 va en la dirección, el token de lectura de v4
  en la cabecera), en es-MX con es-ES de respaldo; si no, el `.nfo` de Kodi; si no, el nombre de la carpeta. Lo de
  TMDb se guarda en el perfil (`tmdb.json`) y no se vuelve a pedir. Con 5 fallas seguidas (clave mala, sin internet)
  deja de preguntar en esa vuelta.
- Imágenes: `folder.jpg`/`poster.jpg` y `fanart.jpg` de la carpeta; si faltan, las de TMDb. `arte()` en `default.py`
  usa `poster` y `fanart` del catálogo si están.
- El servicio lo rearma cada 12 horas, ~90 s después de arrancar si no hay, y al cerrar los ajustes si cambió una
  carpeta o la clave. La primera vez recarga el inicio al terminar. El botón "Actualizar el catálogo ahora" lo hace
  al momento (`?escanear=1`), con barra de progreso.
- Probado en la Mac con las carpetas del homelab por `smb://`: sin TMDb, 253 películas y 91 series en unos 3
  minutos; con TMDb (plugin 1.16.1), unos 14 minutos la primera vez y 4 después (lo de TMDb queda guardado). El
  mismo título de TMDb que el catálogo del homelab en 250 de 253 películas y 89 de 91 series (el resto, con el
  mismo título), sinopsis en español en 251 y 89, géneros en todas y título en 1717 de 1826 episodios.
- Cómo elige en TMDb (`mejor()`): busca con títulos en inglés (los nombres de carpeta suelen estar en inglés o en
  el idioma original) y suma parecido del título, año, orden de TMDb, que el nombre esté entero en el título y
  popularidad. Con año en la carpeta, primero busca con ese año y, sin resultados, solo acepta uno casi igual. Si
  no encuentra nada, prueba sin lo que esté entre paréntesis ("The Pitt (Latino)"). Reintenta los cortes de
  conexión y los 429. Episodios: si TMDb no tiene el título en español ("Episodio 3"), el del archivo o el inglés.
- El backup diario vacía también los ajustes que se llaman `clave` (la de TMDb no sale del equipo).

## Recordatorio de partidos (plugin 1.15.0, skin 1.7.0)

- Elegir una tarjeta de "Próximos partidos" pone un aviso para 5 minutos antes (`?recordar=<id>`); elegirla de nuevo
  lo saca. La tarjeta muestra la pastilla celeste "AVISO" y "Te aviso · …" abajo; el botón del encabezado dice
  "Avisarme" o "No avisar". Cada equipo guarda los suyos en el perfil (`recordatorios.json`); se borran 3 horas
  después del comienzo.
- El servicio revisa cada ~15 segundos (`avisar_partidos`). En Android TV y Apple TV, sin nada reproduciéndose, un
  diálogo "<partido> empieza en N minutos" con **Abrir DGO** (Android: el canal directo; tvOS: la página de DGO en
  la App Store) que se cierra solo al minuto. Con un video en pantalla, o en la compu, solo un cartel. El canal se
  toma de `partidos.json` en ese momento (la guía puede haberlo sumado después de poner el aviso).
- Si Kodi estaba cerrado a la hora del aviso, sale al abrirlo si todavía no pasaron 15 minutos del comienzo.
- Probado en la Mac: poner y sacar el aviso, la tarjeta y el cartel. El diálogo con "Abrir DGO" falta probarlo en el TCL.

## Equipos favoritos (plugin 1.16.0, skin 1.8.0)

- Ajuste **Equipos favoritos**, separados por coma ("Racing Club, Packers"). Se reconocen por palabras enteras en el
  nombre corto o completo de ESPN ("Packers" en "Green Bay Packers"; "Unión" no toma "Unionistas").
- Sus partidos van primero en "Deportes en vivo" y en "Próximos partidos", con "★" en la pastilla ("★ EN VIVO",
  "★ AVISO" o el día en dorado) y "★ FAVORITO" arriba. Siempre aparecen: el tope (20 próximos, 3 de la NFL por día)
  ahora lo pone el plugin, y el homelab manda todos los próximos (hasta 80).
- Ajuste **Avisarme los partidos de mis equipos favoritos** (prendido): les pone el aviso de 5 minutos antes solos.
  Si se saca a mano, no vuelve a ponerse (queda en `_no` de `recordatorios.json`).
- Los de casa van en `local.json` (`"favoritos": "Racing Club, Packers"`): `herramientas/local.py` los pone como valor
  por defecto al armar los zips y el IPA de casa; el paquete genérico sale sin favoritos.
  En la Mac (que usa la carpeta del proyecto) se cargan en sus ajustes de Vidrio.
