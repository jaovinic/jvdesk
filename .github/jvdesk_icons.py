# Gera icones binarios do JVDesk a partir da nova identidade (res/logo.svg).
# Sem cairosvg: no Windows ele exige a DLL do Cairo e quebra o build.
# Desenha as duas telas sobrepostas com Pillow puro (mesma geometria do SVG).
import glob, os, shutil
from PIL import Image, ImageDraw, ImageChops

NAVY = (11, 30, 48, 255)      # #0B1E30
WHITE = (255, 255, 255, 255)
GREEN = (46, 211, 163, 255)   # #2ED3A3

# Geometria do res/logo.svg (viewBox 512): retangulos 310x200 rx46 rotacionados 45 graus.
RECTS = [(35, 125, 190, 225), (165, 195, 320, 295)]  # x, y, cx, cy
W, H, RX, STROKE = 310, 200, 46, 14

def _layer(s, k, rect, fill=None, outline=None):
    x, y, cx, cy = rect
    layer = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.rounded_rectangle([x * k, y * k, (x + W) * k, (y + H) * k], radius=RX * k,
                        fill=fill, outline=outline, width=max(1, round(STROKE * k)))
    return layer.rotate(45, center=(cx * k, cy * k), resample=Image.BICUBIC)

def png(size):
    ss = 4  # supersampling
    s = size * ss
    k = s / 512.0
    img = Image.new("RGBA", (s, s), NAVY)
    # contorno verde (tela de tras)
    img.alpha_composite(_layer(s, k, RECTS[1], outline=GREEN))
    # intersecao preenchida de verde: mascara da tela da frente x preenchimento da de tras
    mask_a = _layer(s, k, RECTS[0], fill=(255, 255, 255, 255)).split()[3]
    fill_b = _layer(s, k, RECTS[1], fill=GREEN)
    fill_b.putalpha(ImageChops.multiply(fill_b.split()[3], mask_a))
    img.alpha_composite(fill_b)
    # contorno branco (tela da frente) por cima
    img.alpha_composite(_layer(s, k, RECTS[0], outline=WHITE))
    return img.resize((size, size), Image.LANCZOS)

if __name__ == "__main__":
    targets = ["res/icon.png", "res/32x32.png", "res/64x64.png", "res/128x128.png", "res/128x128@2x.png"]
    targets += glob.glob("flutter/android/app/src/main/res/mipmap-*/ic_launcher*.png")
    targets += [p for p in glob.glob("flutter/assets/logo*.png")]
    for path in targets:
        if not os.path.exists(path):
            continue
        with Image.open(path) as old:
            size = max(old.size)
        png(size).save(path)
        print("icon", path, size)
    ico = "flutter/windows/runner/resources/app_icon.ico"
    if os.path.isdir(os.path.dirname(ico)):
        png(256).save(ico, sizes=[(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
        print("icon", ico)
    if os.path.exists("res/icon.ico"):
        png(256).save("res/icon.ico", sizes=[(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
    shutil.copyfile("res/logo.svg", "res/scalable.svg")
    print("jvdesk icons ok")
