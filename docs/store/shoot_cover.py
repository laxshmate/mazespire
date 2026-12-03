"""cover.html(itch.io のカバー)と ogp.html(og:image)を撮る。sphere.png は透明余白を切ってから置く。
使い方: このファイル・cover.html・ogp.html を作業フォルダに写し、python shoot_cover.py raw.png
"""
import sys
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

d = Path(__file__).parent
src = Image.open(d / sys.argv[1])
l, t, r, _ = src.getbbox()
src.crop((l, t, r, t + (r - l) + 40)).save(d / "sphere.png")  # 球の幅で正方形に(下の影は少しだけ残す)
# (ページ, 幅, 高さ, 倍率, 出力)
SHOTS = [
    ("cover.html", 630, 500, 1, "cover_630x500.png"),
    ("cover.html", 630, 500, 2, "cover_1260x1000.png"),
    ("ogp.html", 1200, 630, 1, "ogp_1200x630.png"),
]
with sync_playwright() as p:
    b = p.chromium.launch()
    for page, w, h, scale, name in SHOTS:
        pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=scale)
        pg.goto((d / page).as_uri())
        pg.wait_for_timeout(300)
        pg.locator("#cover").screenshot(path=str(d / name))
        pg.close()
    b.close()
for *_, n in SHOTS:
    print(n, Image.open(d / n).size)
