"""Prueba: renderiza solo la lámina de una lista en formato fichas.
Uso: python3 prueba_fichas.py <torneo.json> <indice_lista> <salida.png>
"""
import sys, json, pathlib
SRC = pathlib.Path(__file__).with_name("render_torneo.py").read_text(encoding="utf-8")
__file__ = str(pathlib.Path(__file__).with_name("render_torneo.py").resolve())
exec(SRC.split("def main(tj, cj, out):")[0])

t = json.load(open(sys.argv[1], encoding="utf-8"))
top = [l for l in t["listas"] if l["top8"]]
i = int(sys.argv[2]); out = pathlib.Path(sys.argv[3])
html = deck_fichas(top[i], i + 1, {"handle": "@vruno_"}, len(top))
h = out.with_suffix(".html"); h.write_text(html, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
    pg.goto(h.as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(800)
    pg.screenshot(path=str(out))
    info = pg.evaluate("""(()=>{const P=document.querySelector('.pnl').getBoundingClientRect();
      const cut=[...document.querySelectorAll('.fn span')].filter(e=>e.scrollHeight>e.clientHeight+2||e.scrollWidth>e.clientWidth+1).map(e=>e.textContent);
      const s=getComputedStyle(document.querySelector('.pnl'));
      return {panel_top:Math.round(P.top), panel_bottom:Math.round(P.bottom), right:Math.round(P.right),
              cols:s.getPropertyValue('--cols'), tile:s.getPropertyValue('--tw')+'x'+s.getPropertyValue('--th'), cortados:cut,
              fichas:document.querySelectorAll('.fi').length}})()""")
    print(info)
    b.close()
