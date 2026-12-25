#!/usr/bin/env python3
"""Higiene del sitio generado (solo stdlib): hreflang/canonical absolutos, robots, sitemap, og:image y enlaces internos.
Uso: primero python tools/build.py y luego python tests/hygiene.py"""
import glob
import os
import re
import sys
from urllib.parse import urldefrag, urlparse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import build  # noqa: E402

N = len(build.published(build.load("projects.json")))  # proyectos a la vista
DEMOS = os.path.join(ROOT, "demos") + os.sep  # apps compiladas: no las genera build.py
fails = []


def check(ok, msg):
    print(("ok   " if ok else "FAIL ") + msg)
    if not ok:
        fails.append(msg)


pages = [p for p in glob.glob(ROOT + "/**/index.html", recursive=True)
         if "/tests/" not in p and "/node_modules/" not in p and not p.startswith(DEMOS)]
check(len(pages) == 4 + 2 * N, f"{4 + 2 * N} paginas generadas (hay {len(pages)})")
for p in sorted(pages):
    h = open(p, encoding="utf-8").read()
    rel = os.path.relpath(p, ROOT)
    alts = re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)"', h)
    check({a for a, _ in alts} == {"es", "en", "x-default"} and all(u.startswith("https://") for _, u in alts), f"{rel}: hreflang es/en/x-default absolutos")
    check(len(re.findall(r'<link rel="canonical" href="https://', h)) == 1, f"{rel}: canonical absoluto")
    check('og:image" content="https://' in h, f"{rel}: og:image absoluto")
    check(len(re.findall(r"<h1[ >]", h)) >= 1 and "<main" in h, f"{rel}: h1 y main")
    # enlaces internos relativos: el destino debe existir
    for u in re.findall(r'(?:href|src)="([^"#:?][^"]*)"', h):
        if u.startswith(("http", "mailto", "data:", "javascript")):
            continue
        t = urldefrag(urlparse(u).path)[0]
        dest = os.path.normpath(os.path.join(os.path.dirname(p), t))
        if os.path.isdir(dest):
            dest = os.path.join(dest, "index.html")
        if not os.path.exists(dest):
            check(False, f"{rel}: enlace roto -> {u}")
check(os.path.exists(ROOT + "/assets/og.png"), "assets/og.png existe")
# privacidad: ningun telefono ni ruta local en lo que se publica (HTML, JSON, JS, CSS) ni en el texto del CV
PHONE = re.compile(r"(?<![\d.])(?:\+34[ .-]?)?[6-9]\d{2}[ .-]?\d{3}[ .-]?\d{3}(?![\d.])")
for ext in ("html", "json", "js", "css", "md", "txt", "xml"):
    for f in glob.glob(ROOT + f"/**/*.{ext}", recursive=True):
        if "/tests/" in f or "/node_modules/" in f:
            continue
        t = open(f, encoding="utf-8", errors="ignore").read()
        # En las demos hay series de precios y codigo minificado: sus cifras no son telefonos.
        check(f.startswith(DEMOS) or not PHONE.search(t), f"sin telefono en {os.path.relpath(f, ROOT)}")
        check("/home/claude" not in t and "/tmp/claude" not in t, f"sin rutas locales en {os.path.relpath(f, ROOT)}")
import subprocess, shutil
if shutil.which("pdftotext"):
    for f, kw in (("Damian_Cambeiro_CV.pdf", "Job Tracker"), ("Damian_Cambeiro_CV_EN.pdf", "Job Tracker")):
        cvt = subprocess.run(["pdftotext", ROOT + "/assets/cv/" + f, "-"], capture_output=True, text=True).stdout
        check(len(cvt) > 500 and not PHONE.search(cvt) and kw in cvt and "MySQL" in cvt, f"{f}: texto, sin telefono, con Job Tracker y MySQL")
    pages = subprocess.run(["pdfinfo", ROOT + "/assets/cv/Damian_Cambeiro_CV_EN.pdf"], capture_output=True, text=True).stdout
    check("Pages:           1" in pages, "CV en inglés: una pagina")
    check("Damian_Cambeiro_CV_EN.pdf" in open(ROOT + "/en/index.html", encoding="utf-8").read() and "Damian_Cambeiro_CV_EN.pdf" not in open(ROOT + "/index.html", encoding="utf-8").read(), "cada idioma enlaza su CV")
for rel in ("index.html", "en/index.html"):
    h = open(os.path.join(ROOT, rel), encoding="utf-8").read()
    check("linkedin.com/in/" in h and "mailto:" in h and ".pdf" in h, f"{rel}: LinkedIn, correo y CV visibles")
cv = glob.glob(ROOT + "/assets/cv/*.pdf")
check(len(cv) == 2 and all(open(c, "rb").read(5) == b"%PDF-" for c in cv), "CV en PDF (es y en) presentes y validos")
robots = open(ROOT + "/robots.txt").read()
check("Sitemap: https://" in robots, "robots.txt apunta al sitemap")
sm = open(ROOT + "/sitemap.xml", encoding="utf-8").read()
check(len(re.findall(r"<url><loc>", sm)) == 4 + 2 * N, f"sitemap con {4 + 2 * N} URLs")
print("\nFALLOS:", fails or "ninguno")
sys.exit(1 if fails else 0)
