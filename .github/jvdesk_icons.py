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

def _layer(s, k, rect, fill=None, outline=None, stroke=STROKE):
    x, y, cx, cy = rect
    layer = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.rounded_rectangle([x * k, y * k, (x + W) * k, (y + H) * k], radius=RX * k,
                        fill=fill, outline=outline, width=max(1, round(stroke * k)))
    return layer.rotate(45, center=(cx * k, cy * k), resample=Image.BICUBIC)

def png(size, stroke=STROKE):
    ss = 4  # supersampling
    s = size * ss
    k = s / 512.0
    img = Image.new("RGBA", (s, s), NAVY)
    # contorno verde (tela de tras)
    img.alpha_composite(_layer(s, k, RECTS[1], outline=GREEN, stroke=stroke))
    # intersecao preenchida de verde: mascara da tela da frente x preenchimento da de tras
    mask_a = _layer(s, k, RECTS[0], fill=(255, 255, 255, 255)).split()[3]
    fill_b = _layer(s, k, RECTS[1], fill=GREEN)
    fill_b.putalpha(ImageChops.multiply(fill_b.split()[3], mask_a))
    img.alpha_composite(fill_b)
    # contorno branco (tela da frente) por cima
    img.alpha_composite(_layer(s, k, RECTS[0], outline=WHITE, stroke=stroke))
    return img.resize((size, size), Image.LANCZOS)

def silhouette(size, stroke=44):
    # Icone de notificacao do Android: so o canal alfa importa (branco sobre transparente).
    ss = 4
    s = size * ss
    k = s / 512.0
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    img.alpha_composite(_layer(s, k, RECTS[1], outline=WHITE, stroke=stroke))
    img.alpha_composite(_layer(s, k, RECTS[0], outline=WHITE, stroke=stroke))
    mask_a = _layer(s, k, RECTS[0], fill=WHITE).split()[3]
    fill_b = _layer(s, k, RECTS[1], fill=WHITE)
    fill_b.putalpha(ImageChops.multiply(fill_b.split()[3], mask_a))
    img.alpha_composite(fill_b)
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
    # Bandeja do sistema (Windows e Linux): res/tray-icon.ico e embutido no binario em tempo de
    # compilacao (src/tray.rs). Traco mais grosso porque a bandeja usa 16 a 32 px.
    tray = "res/tray-icon.ico"
    if os.path.exists(tray):
        png(64, stroke=30).save(tray, sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64)])
        print("icon", tray)
    for path in glob.glob("flutter/android/app/src/main/res/mipmap-*/ic_stat_logo.png"):
        with Image.open(path) as old:
            size = max(old.size)
        silhouette(size).save(path)
        print("icon", path, size)
    for svg in ("res/scalable.svg", "flutter/assets/icon.svg"):
        if os.path.exists(os.path.dirname(svg)):
            shutil.copyfile("res/logo.svg", svg)
            print("icon", svg)
    print("jvdesk icons ok")
