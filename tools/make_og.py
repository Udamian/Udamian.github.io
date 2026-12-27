#!/usr/bin/env python3
"""Genera assets/og.png (1200x630, imagen al compartir el enlace). Dev-only: necesita Playwright.
Usa la misma tipografía, colores y cajas que el buscador.
Uso: python tools/make_og.py"""
import base64
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

prof = json.load(open(os.path.join(build.ROOT, "data", "profile.json"), encoding="utf-8"))


def face(family, weight, name):
    with open(os.path.join(build.ROOT, "assets", "fonts", name), "rb") as f:
        data = base64.b64encode(f.read()).decode()
    return f"@font-face{{font-family:{family};font-weight:{weight};src:url(data:font/woff2;base64,{data}) format('woff2')}}"


fonts = (face("Fraunces", 800, "fraunces-latin-800-normal.woff2") + face("Arimo", 400, "arimo-latin-400-normal.woff2")
         + face("Arimo", 700, "arimo-latin-700-normal.woff2"))
html = f"""<!doctype html><meta charset="utf-8"><style>{fonts}
*{{box-sizing:border-box}}body{{margin:0;width:1200px;height:630px;background:#fff;color:#000;font-family:Arimo,Arial,sans-serif;
display:flex;flex-direction:column;align-items:center;justify-content:center}}
.logo{{font:800 168px/1 Fraunces,Georgia,serif;letter-spacing:-.02em}}
.box{{width:760px;height:66px;margin-top:30px;border:2px solid #7f9db9;display:flex;align-items:center;padding:0 20px;font-size:30px}}
.btns{{display:flex;gap:18px;margin-top:22px}}
.btns span{{font-size:25px;padding:11px 26px;background:#e9e9e9;border:2px solid;border-color:#f8f8f8 #767676 #767676 #f8f8f8}}
.name{{margin-top:46px;font-size:36px;font-weight:700}}.role{{margin-top:10px;font-size:27px;color:#4d5156}}
</style><div class="logo">{build.logo()}</div><div class="box">proyectos de {prof['first_name']}</div>
<div class="btns"><span>Buscar</span><span>Voy a tener suerte</span></div>
<div class="name">{prof['name']}</div><div class="role">{prof['role_short']['es']}</div>"""
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.set_content(html)
    pg.evaluate("document.fonts.ready")
    pg.screenshot(path=os.path.join(build.ROOT, "assets", "og.png"))
    b.close()
print("assets/og.png generado")
