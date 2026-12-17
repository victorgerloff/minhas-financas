# Gera os ícones do app (web, Android e computador) a partir do mesmo desenho.
# Uso: python3 scripts/icons.py
from PIL import Image, ImageDraw
import os, glob

def art(S, glyph=0.46, bg=True):
    im = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    if bg:
        px = im.load(); a = (139, 123, 255); b = (56, 189, 248)
        for y in range(S):
            for x in range(S):
                t = (x + y) / (2 * S)
                px[x, y] = tuple(int(a[i] * (1 - t) + b[i] * t) for i in range(3)) + (255,)
    d = ImageDraw.Draw(im); k = glyph / 0.46
    w = S * glyph; h = S * 0.34 * k; cx = S / 2; cy = S / 2 + S * 0.02 * k
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    d.rounded_rectangle([x0, y0 - S * .07 * k, x1 - S * .06 * k, y0 + S * .05 * k], radius=S * .03 * k, fill='white')
    d.rounded_rectangle([x0, y0, x1, y1], radius=S * .05 * k, fill='white')
    d.rounded_rectangle([x1 - S * .14 * k, cy - S * .055 * k, x1 + S * .01 * k, cy + S * .055 * k], radius=S * .03 * k, fill=(109, 93, 252))
    d.ellipse([x1 - S * .095 * k, cy - S * .018 * k, x1 - S * .059 * k, cy + S * .018 * k], fill='white')
    return im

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
