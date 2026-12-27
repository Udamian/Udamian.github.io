# Cambeiro · portfolio de Damián Cambeiro

Portfolio estático para GitHub Pages con forma de buscador clásico. Cada proyecto es un resultado; cada resultado lleva a su página de proyecto (una «copia en caché» con la demo real a un clic). Español en `/` e inglés en `/en/`.

## Estructura
- `data/projects.json`: los proyectos (textos en `es` y `en`). Es la única fuente de contenido.
- `data/profile.json`: perfil, trayectoria, enlaces, fecha de la copia en caché del CV (`cv_date`) y textos del panel. `data/cv.json` y `data/cv.en.json`: el texto real del CV (es/en). Dibuja el folio de «Sobre mí» y, con `tools/make_cv.py`, genera los PDF (`assets/cv/Damian_Cambeiro_CV.pdf` y `..._EN.pdf`).
- `tools/build.py`: genera todas las páginas HTML y las portadas provisionales (`assets/covers/*.svg`). Solo usa la biblioteca estándar de Python.
- `assets/buscador.css`, `assets/buscador.js`: la portada como una página de resultados del Google de 2004: pestañas Web/Imágenes/Código arriba, logo con botones de sistema, barra azul «Resultados 1 - 2 de 2 de …», «Quizás quisiste decir», resultados con título azul subrayado, fragmento con los términos buscados en negrita, URL verde con tamaño real de la página («16k»), «Repositorio - Páginas similares», enlaces de sección en dos columnas, columna de «Enlaces patrocinados» (tu contacto, CV y LinkedIn como anuncios), «Cambeiiiiiro» y pie centrado. Filtro en vivo, `?q=` y «Voy a tener suerte». Única concesión moderna: una miniatura pequeña por resultado.
- `assets/perfil.css`, `assets/perfil.js`: «Sobre mí» como escenario partido. A la izquierda la trayectoria; a la derecha el folio del CV (HTML con el texto real) sobre mesa azul noche, con resaltado de términos (python y sql de serie, editable) y sincronizado con la sección que se lee.
- `assets/eventos.js`: eventos de analítica (clics en CV, correo, LinkedIn, repos y buscador; solo se carga si hay código de GoatCounter).
- `assets/copiar.js`: botón «Copiar correo» (portada y «Sobre mí»); muchas personas no tienen cliente de correo configurado y el `mailto:` solo no basta.
- `assets/fonts/`: Fraunces, Arimo y Carlito (latin, woff2) alojadas en el repositorio, con sus licencias (OFL/Apache). Ninguna petición a terceros.
- `tools/proyecto.py`, `assets/proyecto.css`, `assets/proyecto.js`: la página de cada proyecto como «copia en caché» de un resultado (estética de 2004): barra fija con **«« Volver a los resultados»** (usa el historial para conservar la búsqueda), migas, aviso de caché con los términos resaltados, columna de demo, cifras, «Qué hace», «Cómo funciona», instalación (si la hay) y datos/limitación. Pie con el mismo botón de volver y paginación.
- Demos (campo `demo` de `projects.json`): `{"kind":"live","url":…,"host":…}` abre la app real en una pestaña nueva (RelocationDevs, en Streamlit Community Cloud, gratuita; si estaba dormida, Streamlit muestra su botón para despertarla); `{"kind":"video"}` muestra el bloque de vídeo (YTM Sync, que es una app local y no se puede alojar). Cuando exista el vídeo, hay que añadirlo en `proyecto.py` (hoy muestra «Vídeo de la demo próximamente»).
- `tests/smoke.py` (portada, páginas de proyecto y «volver» al buscador): pruebas con Playwright en escritorio y móvil, ES y EN. `tests/hygiene.py` (solo stdlib) comprueba `hreflang`/canonical absolutos, `og:image`, `h1`/`main`, `robots.txt`, `sitemap.xml` y que no haya enlaces internos rotos.
- `tools/make_og.py`: regenera `assets/og.png` (imagen al compartir el enlace; necesita Playwright). `build.py` también genera `robots.txt` y `sitemap.xml` a partir de `site_host` y `base_path` de `profile.json`.
- `tests/analytics.py`: comprueba la analítica (sin cookies, eventos, no registra lo que se escribe). Las pruebas de navegador simulan GoatCounter, así que no necesitan red ni cuentan visitas.
- `.github/workflows/ci.yml`: en cada subida regenera el sitio (falla si hay cambios sin subir), pasa la higiene y lanza las pruebas de navegador (portada/proyectos y analítica).

## Uso
```
python tools/build.py          # regenera el sitio en esta carpeta
python tests/smoke.py          # portada y páginas de proyecto (necesita playwright)
python tests/hygiene.py        # higiene: hreflang, sitemap, robots, enlaces, PDF
python tests/analytics.py      # analítica y eventos
python tools/make_cv.py        # regenera los dos PDF del CV (necesita playwright y pypdf)
```
Para publicar: subir la carpeta a un repositorio `Udamian.github.io` (o activar Pages en otro) y comprobar `base_path` en `data/profile.json`.

## Añadir un proyecto
1. Añadir una entrada en `data/projects.json` (slug, `updated`, textos es/en, stack, enlace al repositorio, `demo`, `how`, y si hay, `shot` con la captura real e `install`).
2. Ejecutar `python tools/build.py` y las pruebas. La miniatura de la portada es `shot.thumb` (captura de la app, 400×300). `keywords` añade términos al buscador.

## Vista previa para Artifact
`python tools/build.py --preview <carpeta>` genera el sitio con enlaces explícitos a `index.html` y la portada como fragmento, para publicarlo como Artifact.

## Honestidad de las demos
RelocationDevs enlaza a la app real (Streamlit Community Cloud, plan gratuito: se duerme tras 12 h sin visitas y tarda unos 30 s en despertar; hay que mantener el repositorio público y la app sin claves de API caducables). YTM Sync no se puede alojar (es una app local para Spotify de escritorio), por eso su demo será un vídeo. Mientras no exista (`demo.video` en `projects.json`), la web no lo anuncia: enseña la captura y los pasos de instalación. Las cifras de cada página salen de `projects.json` y de los repositorios; el «(0,00 segundos)» de la portada es una broma del Google clásico.

## Publicar en GitHub Pages (paso a paso)
1. En GitHub, crea un repositorio **público** llamado `Udamian.github.io` (sin README ni licencia iniciales).
2. En esta carpeta: `git init -b main`, `git add .`, `git commit -m "Portfolio"`, `git remote add origin https://github.com/Udamian/Udamian.github.io.git` y `git push -u origin main`. El `.gitignore` ya excluye `__pycache__`, `.env` y copias `.bak`.
3. En el repositorio: **Settings → Pages → Build and deployment → Source: Deploy from a branch → Branch: `main` / `(root)` → Save**. En uno o dos minutos estará en `https://udamian.github.io/`.
4. Comprueba la pestaña **Actions** (el CI debe salir en verde) y abre `/`, `/en/`, `/about/` y las dos páginas de proyecto.
5. Antes de anunciarlo, abre en una ventana de incógnito los repositorios enlazados (RelocationDevs, YTM Sync) y comprueba que son públicos y que no contienen `.env`, volcados de base de datos ni candidaturas reales.

Si algún día usas otra ruta (por ejemplo `usuario.github.io/portfolio/`), cambia `site_host` y `base_path` en `data/profile.json` y ejecuta `python tools/build.py`.

## CV (web y PDF)
El texto del CV vive en `data/cv.json` (es) y `data/cv.en.json` (en). Alimenta el folio de «Sobre mí» y, con `python tools/make_cv.py`, genera los PDF de una página (`assets/cv/Damian_Cambeiro_CV.pdf` y `..._EN.pdf`). Tras cambiar el CV: editar el JSON, ejecutar `make_cv.py` y `build.py`.

## Analítica de visitas (opcional)
GitHub Pages no ofrece estadísticas ni logs, así que se usa un contador externo sin cookies: [GoatCounter](https://www.goatcounter.com/) (gratuito para uso personal, no necesita aviso de cookies).
1. Crea una cuenta en goatcounter.com y elige un código (por ejemplo `cambeiro`; tu panel será `https://cambeiro.goatcounter.com`).
2. En `data/profile.json` pon `"analytics": {"goatcounter": "tu-codigo"}` y ejecuta `python tools/build.py`. Este sitio usa el código `udamian` (panel en `https://udamian.goatcounter.com`).
3. Haz commit y push. Sin código no se carga nada; la vista previa nunca lo carga; localhost no cuenta visitas. No pegues a mano el `<script>` de GoatCounter: el generador lo inserta y lo contarías dos veces.
Qué mide: visitas por página e idioma, país, referrer, dispositivo y eventos (`assets/eventos.js`): descarga del CV, clic en correo, LinkedIn, GitHub/repositorios, búsquedas y pestañas del buscador. No guarda lo que se escribe en el buscador. Cuando está activa, las páginas muestran una línea de privacidad. Test: `python tests/analytics.py`.

## Datos y licencias
- RelocationDevs: Stack Overflow Developer Survey 2023 (ODbL 1.0, https://opendatacommons.org/licenses/odbl/1-0/), Kaggle «Cost of Living Index» 2022, OECD Tax Database, Kaggle «World Cities Database» y Natural Earth 110m (dominio público). Confirma la licencia de cada dataset de Kaggle/OECD antes de publicar. Los agregados que se publican (medianas por país y rol, índices por ciudad) derivan de esos datos; la atribución está en «Datos clave» de la página del proyecto.
- Fuentes tipográficas: ver `assets/fonts/*.LICENSE`.
- Analítica: GoatCounter (opcional, sin cookies; ver arriba).
- Aviso de parodia: todas las páginas indican que Cambeiro es un buscador ficticio, no afiliado a ninguno real.

## Lista de comprobación
**Antes de publicar:** repos enlazados (RelocationDevs, YTM Sync) públicos y sin `.env`, volcados ni candidaturas reales; licencias de Kaggle y OECD confirmadas; README de RelocationDevs con el enlace a la demo nueva (https://relocationdevs.streamlit.app/); CV al día (`python tools/make_cv.py`); `python tools/build.py` sin cambios pendientes y las pruebas en verde.

**Después de publicar:** abrir `/`, `/en/`, `/about/` y las 2 páginas de proyecto; pulsar «Probar demo» y «Volver a los resultados»; descargar el CV (es/en); probar el correo y «Copiar correo»; comprobar que el CI sale en verde en la pestaña Actions; visitar el sitio y ver la visita en el panel de GoatCounter; pegar el enlace en LinkedIn para ver la vista previa (imagen Open Graph).
