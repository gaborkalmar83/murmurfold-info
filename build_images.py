"""Rebuilds img/ and og-image.jpg from the app's art and real screenshots (run: python -I build_images.py).

Sources: C:/dev/murmurfold/art/raw (AI-generated art, see the app's art/spend.json),
C:/dev/murmurfold/store/play/og-image.jpg (made by the app's store/build_store.py),
C:/dev/murmurfold-shots (real emulator captures). Every output stays under 200 KB.
"""
from pathlib import Path
import shutil
from PIL import Image

HERE = Path(__file__).resolve().parent
APP = Path("C:/dev/murmurfold")
SHOTS = Path("C:/dev/murmurfold-shots")
IMG = HERE / "img"
IMG.mkdir(exist_ok=True)

icon = Image.open(APP / "store/icon-2027/icon-1024.png").convert("RGB")
icon.resize((192, 192), Image.LANCZOS).save(IMG / "icon-192.png", optimize=True)
icon.resize((512, 512), Image.LANCZOS).save(IMG / "icon-512.webp", quality=85)
Image.open(APP / "art/raw/feature_bg.png").convert("RGB").resize((1200, 800), Image.LANCZOS).save(IMG / "hero.webp", quality=78, method=6)
shutil.copy2(APP / "store/play/og-image.jpg", HERE / "og-image.jpg")
for i, (name, w) in enumerate([
    ("real_fold_daylight_chat-stopped.png", 880),
    ("real_fold_daylight_chat-tool-calc.png", 880),
    ("real_tab_daylight_voice-listening.png", 880),
    ("real_tab_daylight_models-inuse.png", 880),
    ("real_tab_midnight_chat.png", 880),
], 1):
    im = Image.open(SHOTS / name).convert("RGB")
    im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(IMG / f"shot-{i}.webp", quality=80, method=6)
for p in sorted(list(IMG.iterdir()) + [HERE / "og-image.jpg"]):
    kb = p.stat().st_size / 1024
    print(f"{p.name:28} {kb:6.0f} KB {'OVER 200 KB' if kb > 200 else ''}")
