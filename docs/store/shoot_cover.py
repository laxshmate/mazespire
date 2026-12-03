"""cover.html を 630x500 と 1260x1000 で撮る。sphere.png は透明余白を切ってから置く。"""
import sys
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

d = Path(__file__).parent
src = Image.open(d / sys.argv[1])
l, t, r, _ = src.getbbox()
src.crop((l, t, r, t + (r - l) + 40)).save(d / "sphere.png")  # 球の幅で正方形に(下の影は少しだけ残す)
with sync_playwright() as p:
    b = p.chromium.launch()
    for scale, name in ((1, "cover_630x500.png"), (2, "cover_1260x1000.png")):
        pg = b.new_page(viewport={"width": 630, "height": 500}, device_scale_factor=scale)
        pg.goto((d / "cover.html").as_uri())
        pg.wait_for_timeout(300)
        pg.locator("#cover").screenshot(path=str(d / name))
        pg.close()
    b.close()
for n in ("cover_630x500.png", "cover_1260x1000.png"):
    print(n, Image.open(d / n).size)
