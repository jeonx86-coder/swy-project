# 로고 교체: logo.png(정사각형, 512px 이상)만 바꾸고 이 스크립트를 실행하면 아이콘이 자동 생성됩니다.
from PIL import Image
im=Image.open("logo.png").convert("RGB")
for s in (192,512): im.resize((s,s),Image.LANCZOS).save(f"icon-{s}.png")
