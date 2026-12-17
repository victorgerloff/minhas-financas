# Gera os ícones do app (web, Android e computador) a partir da foto scripts/logo-foto.jpg.
# Uso: python3 scripts/icons.py
import os, glob
from PIL import Image, ImageDraw

FOTO = Image.open(os.path.join(os.path.dirname(__file__), 'logo-foto.jpg')).convert('RGBA')
CX, CY, LADO = 830, 1100, 940  # centro e tamanho do recorte (rostos e o Snoopy ampliados)

def art(S, glyph=None, bg=True):
    # glyph=.30 -> ícone adaptativo do Android: recorte mais aberto, o sistema corta as bordas
    lado = LADO * (1.5 if glyph else 1)
    x0 = min(max(CX - lado / 2, 0), FOTO.width - lado); y0 = min(max(CY - lado / 2, 0), FOTO.height - lado)
    return FOTO.crop((int(x0), int(y0), int(x0 + lado), int(y0 + lado))).resize((S, S), Image.LANCZOS)

def save(im, n, path, round_=False, radius=None):
    im = im.resize((n, n), Image.LANCZOS)
    if round_ or radius:
        m = Image.new('L', (n, n), 0); md = ImageDraw.Draw(m)
        if round_: md.ellipse([0, 0, n - 1, n - 1], fill=255)
        else: md.rounded_rectangle([0, 0, n - 1, n - 1], radius=radius * n, fill=255)
        out = Image.new('RGBA', (n, n), (0, 0, 0, 0)); out.paste(im, (0, 0), m); im = out
    os.makedirs(os.path.dirname(path), exist_ok=True); im.save(path)

big = art(1024)
for n in (180, 192, 512): save(big.convert('RGB'), n, f'docs/icons/icon-{n}.png')
save(big, 1024, 'build/icon.png', radius=.22)

res = 'android/app/src/main/res'
if os.path.isdir(res):
    fg = art(1024, glyph=.30)  # adaptive icon: desenho dentro da área segura
    for dpi, n in dict(mdpi=48, hdpi=72, xhdpi=96, xxhdpi=144, xxxhdpi=192).items():
        save(big, n, f'{res}/mipmap-{dpi}/ic_launcher.png', radius=.2)
        save(big, n, f'{res}/mipmap-{dpi}/ic_launcher_round.png', round_=True)
        save(fg, int(n * 2.25), f'{res}/mipmap-{dpi}/ic_launcher_foreground.png')
    # tela de abertura: fundo escuro com o ícone no centro
    for f in glob.glob(f'{res}/drawable*/splash.png'):
        w, h = Image.open(f).size
        sp = Image.new('RGB', (w, h), (10, 12, 17)); s = int(min(w, h) * .28)
        ic = big.resize((s, s), Image.LANCZOS)
        m = Image.new('L', (s, s), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, s - 1, s - 1], radius=s * .22, fill=255)
        sp.paste(ic.convert('RGB'), ((w - s) // 2, (h - s) // 2), m); sp.save(f)
