"""Pagina de proyecto: la «copia en cache» de un resultado del buscador (estetica de 2004).

`page(c)` recibe el contexto que prepara build.project_page y devuelve el <body>.
Estilos en assets/proyecto.css; el boton «volver» usa assets/proyecto.js.
"""
import re
from html import escape as esc

T = {
    "es": {
        "cache_label": "Copia en caché", "back": "« Volver a los resultados", "back_short": "« Resultados", "home_crumb": "Cambeiro", "res_crumb": "Resultados",
        "of": "Resultado {i} de {n}", "prev": "« Anterior", "next": "Siguiente »", "next_long": "Siguiente resultado: {t} »",
        "demo_live": "Probar demo »", "demo_live_big": "Probar la demo en vivo »", "demo_video": "▶ Ver demo en vídeo", "try_h": "Pruébala en tu equipo", "try_btn": "Cómo instalarla »",
        "search": "Buscar", "search_label": "Buscar en el portfolio", "tabs": "Secciones del proyecto",
        "t_all": "Proyecto", "t_what": "Qué hace", "t_how": "Cómo funciona", "t_demo": "Demo", "t_video": "Vídeo", "t_install": "Instalación",
        "t_data": "Datos y fuentes", "t_details": "Detalles", "t_code": "Código",
        "cache": "Esta es la versión en <b>caché</b> de <span class=\"u\">{url}</span>. Actualizada el {date}.<br>Los términos de la búsqueda aparecen resaltados:",
        "figs": "Resultados en cifras", "limit": "Limitación conocida", "code": "Código en GitHub", "releases": "Descargar la versión (Releases)",
        "live_h": "Prueba la app real", "live_p": "No es una maqueta: es la app original en Streamlit, sin registro. Se abre en una pestaña nueva.",
        "live_note": "Si la demo estaba dormida, Streamlit mostrará un botón para despertarla; tarda unos 30 segundos.",
        "vid_h": "Míralo funcionar", "vid_title": "Demo en vídeo", "vid_soon": "Vídeo de la demo próximamente",
        "vid_why": "Es una app local para Spotify de escritorio: no se puede alojar en línea, por eso la demo es un vídeo.",
        "install_h": "Instalación en tres pasos", "install_link": "Instalarla (3 pasos)", "shot_h": "Dentro de Spotify",
        "rel_h": "Búsquedas relacionadas con", "legal_home": "Resultados", "about": "Sobre mí", "cv": "CV", "pager": "Cambeiro, resultado {i} de {n}",
        "foot": "©2026 {name}",
    },
    "en": {
        "cache_label": "Cached copy", "back": "« Back to results", "back_short": "« Results", "home_crumb": "Cambeiro", "res_crumb": "Results",
        "of": "Result {i} of {n}", "prev": "« Previous", "next": "Next »", "next_long": "Next result: {t} »",
        "demo_live": "Try the demo »", "demo_live_big": "Try the live demo »", "demo_video": "▶ Watch the video demo", "try_h": "Run it on your machine", "try_btn": "How to install »",
        "search": "Search", "search_label": "Search the portfolio", "tabs": "Project sections",
        "t_all": "Project", "t_what": "What it does", "t_how": "How it works", "t_demo": "Demo", "t_video": "Video", "t_install": "Install",
        "t_data": "Data and sources", "t_details": "Details", "t_code": "Code",
        "cache": "This is the <b>cached</b> version of <span class=\"u\">{url}</span>. Updated on {date}.<br>The search terms are highlighted:",
        "figs": "Results in numbers", "limit": "Known limitation", "code": "Code on GitHub", "releases": "Download the release (Releases)",
        "live_h": "Try the real app", "live_p": "It is not a mock-up: it is the original Streamlit app, no sign-up. It opens in a new tab.",
        "live_note": "If the demo was asleep, Streamlit will show a button to wake it up; it takes about 30 seconds.",
        "vid_h": "See it working", "vid_title": "Video demo", "vid_soon": "Demo video coming soon",
        "vid_why": "It is a local app for desktop Spotify and cannot be hosted online, so the demo is a video.",
        "install_h": "Install in three steps", "install_link": "Install it (3 steps)", "shot_h": "Inside Spotify",
        "rel_h": "Searches related to", "legal_home": "Results", "about": "About me", "cv": "CV", "pager": "Cambeiro, result {i} of {n}",
        "foot": "©2026 {name}",
    },
}


def lis(items):
    return "".join(f"<li>{esc(x)}</li>" for x in items)


def stat_cells(text):
    """«**578** ciudades · **18.112** respuestas» -> celdas de tabla (cifra grande + etiqueta)."""
    cells = []
    for part in text.split(" · "):
        m = re.match(r"\*\*(.+?)\*\*\s*(.*)", part.strip())
        if m:
            cells.append(f'<td><b class="n">{esc(m.group(1))}</b>{esc(m.group(2))}</td>')
    return "".join(cells)


def window(title, inner):
    return (f'<div class="win"><div class="wt"><span>{esc(title)}</span><span aria-hidden="true">▢ ✕</span></div>{inner}</div>')


def page(c):
    t = T[c["lang"]]
    d = c["demo"]
    live = d["kind"] == "live"
    video = None if live else d.get("video")  # sin fichero de video no se anuncia ninguno
    pending = not live and not video
    title = c["title"]
    terms = " ".join(f'<b class="hl">{esc(w)}</b>' for w in title.lower().split())
    demo_href = d["url"] if live else "#video" if video else "#instalar"
    demo_attr = ' target="_blank" rel="noopener"' if live else ""
    demo_small = t["demo_live"] if live else t["demo_video"] if video else t["try_btn"]
    sh = c.get("shot")

    # --- navegacion: volver atras, siempre a la vista
    back = f'<a class="rb back" href="{c["home"]}" data-back>{esc(t["back"])}</a>'
    prev_next = ""
    if c.get("prev"):
        prev_next += f'<a href="{c["prev"][1]}">{esc(t["prev"])}</a> '
    prev_next += f'<span>{esc(t["of"].format(i=c["i"], n=c["n"]))}</span>'
    if c.get("next"):
        prev_next += f' <a href="{c["next"][1]}">{esc(t["next"])}</a>'

    tabs = [("#top", t["t_all"], True), ("#que", t["t_what"], False)]
    if c.get("how"):
        tabs.append(("#como", t["t_how"], False))
    if not pending:
        tabs.append(("#demo" if live else "#video", t["t_demo"] if live else t["t_video"], False))
    if c.get("install"):
        tabs.append(("#instalar", t["t_install"], False))
    tabs.append(("#datos", t["t_data"] if live else t["t_details"], False))
    tabs_html = " ".join(f'<b>{esc(l)}</b>' if cur else f'<a href="{h}">{esc(l)}</a>' for h, l, cur in tabs)
    if c.get("repo"):
        tabs_html += f' <a href="{esc(c["repo"])}" rel="noopener">{esc(t["t_code"])}</a>'

    # --- cuerpo
    media = ""
    if live and sh:
        media = (window(f'{title} — {d["host"]}', f'<img src="{esc(sh["src"])}" alt="{esc(sh["alt"])}" width="{sh["w"]}" height="{sh["h"]}">')
                 + f'<p class="cap">{esc(sh["cap"])}</p>')
    elif video:
        media = (f'<h2 class="sec" id="video">{esc(t["vid_title"])}</h2>'
                 + window(f'{title} — demo.mp4', f'<video class="vid" controls preload="metadata" src="{esc(video)}"></video>')
                 + f'<p class="cap">{esc(t["vid_why"])}</p>')
    elif sh:
        tall = " tall" if sh["h"] > sh["w"] else ""  # una captura vertical no se estira a lo ancho
        media = (window(t["shot_h"], f'<img src="{esc(sh["src"])}" alt="{esc(sh["alt"])}" width="{sh["w"]}" height="{sh["h"]}">')
                 .replace('class="win"', f'class="win{tall}"', 1) + f'<p class="cap">{esc(sh["cap"])}</p>')
    figs = ""
    if c.get("stats"):
        figs = f'<h2 class="sec">{esc(t["figs"])}</h2><div class="tw"><table><tbody><tr>{stat_cells(c["stats"])}</tr></tbody></table></div>'
    how = ""
    if c.get("how"):
        how = (f'<h2 class="sec" id="como">{esc(t["t_how"])}</h2><ol class="how">'
               + "".join(f"<li><b>{esc(a)}.</b> {esc(b)}</li>" for a, b in c["how"]) + "</ol>")
    install = ""
    if c.get("install"):
        i = c["install"]
        install = (f'<h2 class="sec" id="instalar">{esc(t["install_h"])}</h2><p class="need">{esc(i["need"])}</p>'
                   f'<ol class="how">{lis(i["steps"])}</ol>')
    feats = "".join(f"<li>{esc(x)}</li>" for x in c["feats"])
    facts = lis(c["facts"])

    # --- columna lateral
    if live:
        box = (f'<div class="dm"><div class="h">{esc(d.get("heading") or t["live_h"])}</div><div class="u">{esc(d["host"])}</div>'
               f'<p>{esc(d.get("text") or t["live_p"])}</p><a class="rp" href="{esc(d["url"])}"{demo_attr} data-demo>{esc(t["demo_live_big"])}</a>'
               f'<p class="note">{esc(d.get("note") or t["live_note"])}</p></div>')
        extra = ""
    else:
        links = f'<a href="#instalar">{esc(t["install_link"])}</a><br>' if c.get("install") else ""
        rel = f'<a href="{esc(c["releases"])}" rel="noopener">{esc(t["releases"])}</a><br>' if c.get("releases") else ""
        if pending:
            links = ""
        box = (f'<div class="dm"><div class="h">{esc(t["vid_h"] if video else t["try_h"])}</div>'
               f'<a class="rp" href="{demo_href}" data-demo>{esc(t["demo_video"] if video else t["try_btn"])}</a>'
               f'<p class="lk">{links}{rel}</p></div>')
        extra = (window(t["shot_h"], f'<img src="{esc(sh["src"])}" alt="{esc(sh["alt"])}" width="{sh["w"]}" height="{sh["h"]}" loading="lazy">')
                 + f'<p class="cap">{esc(sh["cap"])}</p>') if sh and video else ""
    nxt = ""
    if c.get("next"):
        nxt = f'<a href="{c["next"][1]}">{esc(t["next_long"].format(t=c["next"][0]))}</a><br>'

    code_link = f'<a href="{esc(c["repo"])}" rel="noopener">{esc(t["code"])}</a><br>' if c.get("repo") else ""
    rel_links = "".join(f'<span><a href="{h}">{esc(x)}</a></span>' for x, h in c["related"])

    return f"""<body class="pj"><div class="pjw">
<header id="top" class="top"><a class="logo" href="{c['home']}" aria-label="Cambeiro">{c['logo']}</a>
<form role="search" action="{c['home']}" method="get"><label class="vh" for="q">{esc(t['search_label'])}</label>
<input id="q" name="q" type="search" value="{esc(c['slugq'])}" spellcheck="false" autocomplete="off"><button type="submit" class="rb">{esc(t['search'])}</button></form>
<span class="lg"><a href="{c['other_h']}" hreflang="{c['other']}" lang="{c['other']}">{esc(c['other_name'])}</a></span></header>
<nav class="tabs" aria-label="{esc(t['tabs'])}">{tabs_html}</nav>
<div class="bar" role="navigation" aria-label="{esc(t['res_crumb'])}">{back}<span class="cr"><a href="{c['home']}">{esc(t['home_crumb'])}</a> › <a href="{c['home']}">{esc(t['res_crumb'])}</a> › <b>{esc(title)}</b></span><span class="pn">{prev_next}</span>
<a class="rp sm" href="{esc(demo_href)}"{demo_attr} data-demo>{esc(demo_small)}</a></div>
<section class="cache" aria-label="{esc(t['cache_label'])}">{t['cache'].format(url=esc(c['display_url']), date=esc(c['date']))} {terms}</section>
<div class="cols">
<main>
<p class="kind">{esc(c['kind'])}</p>
<h1><span class="hl">{esc(title)}</span></h1>
<p class="lead">{esc(c['summary'])}</p>
{media}
{figs}
<h2 class="sec" id="que">{esc(t['t_what'])}</h2><ul class="list">{feats}</ul>
{how}
{install}
<h2 class="sec" id="datos">{esc(t['t_data'] if live else t['t_details'])}</h2><ul class="list">{facts}</ul>
<div class="warn"><b>{esc(t['limit'])}.</b> {esc(c['note'])}</div>
</main>
<aside aria-label="{esc(t['t_demo'])}">{box}
<p class="lk">{code_link}{nxt}</p>{extra}</aside>
</div>
<section class="relq" aria-label="{esc(t['rel_h'])}"><div>{esc(t['rel_h'])} <b>{esc(title.lower())}</b></div><div class="rl">{rel_links}</div></section>
<footer class="pf"><div class="pg">{back}</div>
<div class="wm">{c['logo_pager']}</div>
<p><a href="{c['home']}">{esc(t['legal_home'])}</a> - <a href="{c['about']}">{esc(t['about'])}</a> - <a href="{esc(c['cv'])}">{esc(t['cv'])}</a></p>
<p class="cp">{esc(t['foot'].format(name=c['name']))}</p></footer>
</div></body></html>"""
