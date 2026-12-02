# -*- coding: utf-8 -*-
"""Inserta los agregados en Guia_Final_IAI.html sin borrar contenido existente.

Uso: python3 -I inyectar.py <original.html> <salida.html>
Es idempotente respecto del original: siempre parte del archivo base.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from contenido_dev import DEV, src  # noqa: E402
from contenido_taa import TAAT, TAAP, COBERTURA  # noqa: E402

CSS = """
/* ===== Agregados revisión Drive (dic. 2026) ===== */
.fi.dev header{background:color-mix(in srgb,var(--c) 14%,var(--card))}
.dev-bd{padding:14px 18px 18px;line-height:1.6}
.dev-bd h4{font:800 1.05rem/1.3 "Bricolage Grotesque",Inter,sans-serif;margin:18px 0 6px;color:var(--c)}
.dev-bd h4:first-child{margin-top:4px}
.dev-bd ul,.dev-bd ol{margin:4px 0 10px;padding-left:22px}
.dev-bd li{margin:3px 0}
table.dt{width:100%;border-collapse:collapse;margin:8px 0 14px;font-size:.92rem;display:block;overflow-x:auto}
table.dt th,table.dt td{border:1px solid var(--line);padding:6px 8px;vertical-align:top;text-align:left}
table.dt th{background:color-mix(in srgb,var(--c,#2f6fb0) 10%,var(--card))}
dl.dd{margin:6px 0 12px}
dl.dd dt{font-weight:700;margin-top:8px}
dl.dd dd{margin:2px 0 0 14px}
.fbox{background:var(--s-yellow,#fff6cc);border:1px solid var(--line);border-radius:8px;padding:8px 12px;margin:8px 0}
.contra{background:var(--s-red,#fde8e8);border-left:4px solid #e03131;border-radius:6px;padding:8px 12px;margin:12px 0}
.dsrc{font-size:.78rem;color:var(--mut);margin-top:12px;border-top:1px dashed var(--line);padding-top:6px}
.dev-bd .small,.small{font-size:.85rem;color:var(--mut)}
.elab{display:inline-block;font:700 .7rem Inter,sans-serif;text-transform:uppercase;letter-spacing:.04em;color:#8a5a00;background:#fff1c2;border:1px solid #e6c463;border-radius:999px;padding:0 8px;margin-right:4px}
table.cov td.ok{color:#1f7a3a;font-weight:600}
table.cov td.warn{color:#9a6400;font-weight:600}
table.cov td.no{color:#c92a2a;font-weight:600}
:root[data-theme=dark] .elab{background:#4a3a10;color:#ffd97a;border-color:#7a6220}
"""


def dev_article(n):
    titulo, fuentes, cuerpo = DEV[n]
    return (
        f'<article class="fi dev" id="u{n}-dev" data-u="{n}"><header><span class="tag">Desarrollo</span>'
        f'<h3>{titulo}</h3><p class="es">Es: <b>contenido completo de las fuentes, sin resumir</b></p></header>'
        f'<div class="bd nofig"><div class="dev-bd">{cuerpo}{src(*fuentes)}</div></div></article>'
    )


def insert_before(s, marker, payload, start=0):
    i = s.find(marker, start)
    if i < 0:
        raise SystemExit(f"No se encontró el marcador: {marker[:60]}")
    return s[:i] + payload + s[i:]


def section_end(s, start):
    """Índice del </section> que cierra la <section> abierta en start."""
    depth = 0
    i = start
    while True:
        o = s.find("<section", i)
        c = s.find("</section>", i)
        if c < 0:
            raise SystemExit("section sin cierre")
        if 0 <= o < c:
            depth += 1
            i = o + 8
        else:
            depth -= 1
            if depth == 0:
                return c
            i = c + 10


def main(src_path, out_path):
    s = open(src_path, encoding="utf-8").read()
    n0 = len(s)

    # CSS
    s = insert_before(s, "</style>", CSS)

    # Unidades: artículo de desarrollo antes de «Preguntas que salen» y enlace en el mapa
    for n in range(1, 13):
        sec = s.find(f'<section class="un" id="u{n}"')
        assert sec >= 0, n
        end = section_end(s, sec)
        qs = s.find('<section class="qs">', sec, end)
        pos = qs if qs >= 0 else s.rfind('<button type="button" class="done-btn"', sec, end)
        s = s[:pos] + dev_article(n) + s[pos:]
        um = s.find('<div class="um-it">', sec)
        if 0 <= um < section_end(s, sec):
            um += len('<div class="um-it">')
            link = f'<a class="um-i" href="#u{n}-dev"><span class="ini">+</span><span>Desarrollo completo</span></a>'
            close = s.find("</div>", um)
            s = s[:close] + link + s[close:]

    # TAA Teoría: al final de la pestaña
    s = insert_before(s, '<button type="button" class="done-btn" data-done="taat"', TAAT)
    s = s.replace(
        '<a class="um-i" href="#taa-u12"><span class="ini">12</span><span>PLC</span></a>',
        '<a class="um-i" href="#taa-u12"><span class="ini">12</span><span>PLC</span></a>'
        '<a class="um-i" href="#taa-add"><span class="ini">+</span><span>Agregadas</span></a>',
        1,
    )

    # TAA Práctica: antes del bloque de electroneumática
    s = insert_before(s, '<h2 class="tu">Electroneumática y PLC (2P)</h2>', TAAP)

    # Repaso: al final de la pestaña
    rp = s.find('<section class="un" id="repaso"')
    assert rp >= 0
    end = section_end(s, rp)
    s = s[:end] + COBERTURA + s[end:]

    open(out_path, "w", encoding="utf-8").write(s)
    print(f"{n0} → {len(s)} bytes (+{len(s) - n0})")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
