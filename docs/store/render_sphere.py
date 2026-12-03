"""MazeSpire の球を透明背景で撮る(itch.io カバー用の素材)。
使い方: python render_sphere.py <index.html> <出力png> <stage> <skin> <leg> [rx ry rz ang]
"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

src, out, stage, skin, leg = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4], int(sys.argv[5])
rot = [float(v) for v in sys.argv[6:10]] if len(sys.argv) >= 10 else None
url = Path(src).resolve().as_uri()

with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
    pg = b.new_page(viewport={"width": 1000, "height": 1000}, device_scale_factor=2, color_scheme="dark")
    pg.add_init_script(f"""localStorage.setItem('mazeball.save.v1', JSON.stringify({{skin:'{skin}',pure:{{}}}}));
localStorage.setItem('mazeball.theme','dark');""")
    pg.goto(url)
    pg.wait_for_function("window.__mb && typeof THREE!=='undefined'")
    pg.evaluate(f"__mb.load({stage})")
    pg.add_style_tag(content="""
      header,#hud,#foot,#menu,#howto,#skins,#result,nav{display:none!important}
      html,body{background:transparent!important;margin:0}
      #stage{position:fixed!important;inset:0!important}
    """)
    pg.wait_for_timeout(500)
    pg.evaluate(f"__mb.place({leg},1)")
    if rot:
        pg.evaluate(f"__mb.rotate({rot[0]},{rot[1]},{rot[2]},{rot[3]})")
    pg.evaluate("__mb.step(240)")
    pg.evaluate("__mb.freeze(true)")
    pg.wait_for_timeout(1500)
    pg.locator("#cv").screenshot(path=out, omit_background=True)
    print(pg.evaluate("JSON.stringify(__mb.state())"))
    b.close()
