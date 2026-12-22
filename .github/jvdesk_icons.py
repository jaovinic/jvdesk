# Gera icones binarios do JVDesk a partir de res/logo.svg (roda no CI).
import glob, io, os, shutil
import cairosvg
from PIL import Image
svg = open("res/logo.svg","rb").read()
def png(size):
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg, output_width=size, output_height=size))).convert("RGBA")
targets = ["res/icon.png","res/32x32.png","res/64x64.png","res/128x128.png","res/128x128@2x.png"]
targets += glob.glob("flutter/android/app/src/main/res/mipmap-*/ic_launcher*.png")
targets += [p for p in glob.glob("flutter/assets/logo*.png")]
for path in targets:
    if not os.path.exists(path): continue
    with Image.open(path) as old: size = max(old.size)
    png(size).save(path); print("icon", path, size)
ico = "flutter/windows/runner/resources/app_icon.ico"
if os.path.isdir(os.path.dirname(ico)):
    png(256).save(ico, sizes=[(16,16),(32,32),(48,48),(64,64),(128,128),(256,256)]); print("icon", ico)
if os.path.exists("res/icon.ico"):
    png(256).save("res/icon.ico", sizes=[(16,16),(32,32),(48,48),(64,64),(128,128),(256,256)])
shutil.copyfile("res/logo.svg","res/scalable.svg")
