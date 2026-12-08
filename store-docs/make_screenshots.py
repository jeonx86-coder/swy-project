# 그림·로고 교체 후 스토어 스크린샷(1290x2796) 재생성: pip install playwright && python -m playwright install chromium
# 사용: python make_screenshots.py https://jeonx86-coder.github.io/swy-project/
import sys,os
from playwright.sync_api import sync_playwright
base=sys.argv[1] if len(sys.argv)>1 else "https://jeonx86-coder.github.io/swy-project/"
os.makedirs("screenshots",exist_ok=True)
pages=[("1-home","#/"),("2-products","#/products"),("3-detail","#/p/s1"),("4-fav","#/fav"),("5-about","#/about")]
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_context(viewport={'width':430,'height':932},device_scale_factor=3,locale='ko-KR').new_page()
    pg.goto(base+'?s=1');pg.wait_for_timeout(1500)
    pg.evaluate("localStorage.setItem('swy-fav',JSON.stringify(['s1','p1','s3']))")
    for n,h in pages:
        pg.goto(base+'?s=1'+h);pg.reload();pg.wait_for_timeout(2200);pg.screenshot(path=f"screenshots/{n}.png")
    b.close()
