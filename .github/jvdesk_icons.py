# Gera icones binarios do JVDesk a partir de res/logo.svg (roda no CI).
# Sem cairosvg: no Windows ele exige a DLL do Cairo e quebra o build.
# Desenha o monograma JV com Pillow puro (mesmas cores/coordenadas do SVG).
import glob, os, shutil
from PIL import Image, ImageDraw

NAVY = (11, 27, 43, 255)      # #0B1B2B
WHITE = (255, 255, 255, 255)
GREEN = (47, 214, 165, 255)   # #2FD6A5

# Coordenadas do res/logo.svg (viewBox 512, translate/scale do grupo JV).
TX, TY, SC = 112.64, 199.52484848484846, 2.1721212121212123
J_PATH = [(30,0),(44,0),(44,46),(40,60),(30,68),(0,68),(0,54),(22,54),(28,50),(30,46)]
V_PATH = [(54,0),(69,0),(89.5,49.8),(116.6,-16),(131.6,-16),(97,68),(82,68)]

def png(size):
    ss = 4  # supersampling
    s = size * ss
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    k = s / 512.0
    d.rounded_rectangle([0, 0, s - 1, s - 1], radius=112.64 * k, fill=NAVY)
    def pts(path):
        return [((TX + x * SC) * k, (TY + y * SC) * k) for x, y in path]
    d.polygon(pts(J_PATH), fill=WHITE)
    d.polygon(pts(V_PATH), fill=GREEN)
    return img.resize((size, size), Image.LANCZOS)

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
print("jvdesk icons ok")
