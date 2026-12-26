#!/usr/bin/env python3
"""Kit Facebook Meu Menu Air Fryer — perfil, capa e 5 posts premium."""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

BASE = os.path.expanduser("~/workspace/LowTicket - IA/ofertas/cardapio-no-cesto")
IMG = f"{BASE}/01-produto/prototipo/img"
PRINTS = f"{BASE}/01-produto/app/prints"
OUT = f"{BASE}/05-criativos/facebook"
os.makedirs(OUT, exist_ok=True)

CREME = (251, 246, 236); OLIVA = (91, 107, 63); OLIVA_ESC = (66, 80, 44)
TERRA = (196, 85, 45); TINTA = (43, 36, 26); BRANCO = (255, 255, 255)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def font(p, s): return ImageFont.truetype(p, s)

def cover_crop(path, w, h):
    im = Image.open(path).convert("RGB")
    scale = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * scale) + 1, int(im.height * scale) + 1), Image.LANCZOS)
    x = (im.width - w) // 2; y = (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))

def rounded(im, radius):
    mask = Image.new("L", im.size, 0)
    d = ImageDraw.Draw(mask)
    d.rounded_rectangle([0, 0, im.width, im.height], radius, fill=255)
    out = Image.new("RGBA", im.size, (0, 0, 0, 0))
    out.paste(im, (0, 0)); out.putalpha(mask)
    return out

def paste_shadow(canvas, im, xy, radius=36, blur=24, alpha=90):
    sh = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(sh)
    d.rounded_rectangle([xy[0], xy[1] + 14, xy[0] + im.width, xy[1] + im.height + 14],
                        radius, fill=(43, 36, 26, alpha))
    canvas.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))
    canvas.alpha_composite(rounded(im.convert("RGBA"), radius), xy)

def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = f"{cur} {w}".strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def text_block(d, xy, text, f, fill, maxw, leading=1.12, align="left"):
    y = xy[1]
    for line in wrap(d, text, f, maxw):
        x = xy[0]
        if align == "center": x = xy[0] + (maxw - d.textlength(line, font=f)) / 2
        d.text((x, y), line, font=f, fill=fill)
        y += int(f.size * leading)
    return y

def pill(d, xy, text, bg=TERRA, fg=BRANCO, size=30):
    f = font(SANSB, size); w = int(d.textlength(text, font=f)) + 52; h = size + 34
    d.rounded_rectangle([xy[0], xy[1], xy[0] + w, xy[1] + h], h // 2, fill=bg)
    d.text((xy[0] + w / 2, xy[1] + h / 2), text, font=f, fill=fg, anchor="mm")
    return w, h

def deco(d, w, h):
    for (x, y, r, c) in [(w-40, 30, 110, (91,107,63,30)), (60, h-70, 190, (196,85,45,30)),
                         (w-240, h-40, 90, (196,85,45,26))]:
        d.ellipse([x-r, y-r, x+r, y+r], fill=c)

def save(im, name, q=88):
    im.convert("RGB").save(f"{OUT}/{name}.jpg", quality=q)
    print(name, im.size)

# ---------- 1. PERFIL 1080x1080 ----------
c = Image.new("RGBA", (1080, 1080), CREME + (255,))
d = ImageDraw.Draw(c, "RGBA"); deco(d, 1080, 1080)
d.ellipse([90, 90, 990, 990], fill=OLIVA_ESC + (255,))
d.ellipse([90, 90, 990, 990], outline=TERRA + (255,), width=10)
d.arc([150, 150, 930, 930], start=200, end=340, fill=TERRA + (255,), width=14)
d.text((540, 400), "M", font=font(SERIF, 330), fill=CREME, anchor="mm")
d.line([390, 585, 690, 585], fill=TERRA, width=8)
d.text((540, 665), "MEU MENU", font=font(SANSB, 92), fill=BRANCO, anchor="mm")
d.text((540, 765), "A I R   F R Y E R", font=font(SANSB, 58), fill=(232, 222, 199), anchor="mm")
save(c, "perfil-1080")

# ---------- 2. CAPA 1640x924 (zona segura central) ----------
c = Image.new("RGBA", (1640, 924), CREME + (255,))
d = ImageDraw.Draw(c, "RGBA"); deco(d, 1640, 924)
# fotos à direita dentro da zona segura
paste_shadow(c, cover_crop(f"{IMG}/frango.jpg", 380, 520), (960, 230), 40)
paste_shadow(c, cover_crop(f"{PRINTS}/app-catalogo.png", 330, 620), (1150, 152), 36)
d = ImageDraw.Draw(c, "RGBA")
pill(d, (240, 210), "APP + LIVRO DIGITAL", size=28)
y = text_block(d, (240, 310), "180 receitas equilibradas.", font(SERIF, 76), TINTA, 700)
y = text_block(d, (240, y + 6), "Semana montada. Lista pronta.", font(SERIF, 64), OLIVA_ESC, 700)
d.line([244, y + 26, 420, y + 26], fill=TERRA, width=9)
text_block(d, (240, y + 52), "Meu Menu Air Fryer · meumenuairfryer.online",
           font(SANSB, 34), TERRA, 720)
save(c, "capa-1640x924")

# ---------- POSTS 1080x1350 ----------
def post_base(eyebrow):
    c = Image.new("RGBA", (1080, 1350), CREME + (255,))
    d = ImageDraw.Draw(c, "RGBA"); deco(d, 1080, 1350)
    pill(d, (72, 64), eyebrow, size=27)
    d.text((1008, 96), "M", font=font(SERIF, 54), fill=OLIVA_ESC, anchor="mm")
    return c

def footer(c, cta="Conheça em meumenuairfryer.online"):
    d = ImageDraw.Draw(c, "RGBA")
    d.rounded_rectangle([0, 1246, 1080, 1350], 0, fill=OLIVA_ESC + (255,))
    d.text((540, 1298), cta, font=font(SANSB, 36), fill=CREME, anchor="mm")

def headline(c, text, y=150, size=72, maxw=850):
    d = ImageDraw.Draw(c, "RGBA")
    return text_block(d, (72, y), text, font(SERIF, size), TINTA, maxw)

# Post 1 — circuito do app
c = post_base("CONHEÇA O APP")
y = headline(c, "Tenho frango e 20 minutos. E agora?")
paste_shadow(c, cover_crop(f"{PRINTS}/app-catalogo.png", 470, 700), (72, 430), 40)
steps = [("1", "Escolha pelo tempo e pelo ingrediente"),
         ("2", "Monte a semana em poucos toques"),
         ("3", "Saia com a lista de compras pronta")]
d = ImageDraw.Draw(c, "RGBA"); sy = 500
for n, t in steps:
    d.ellipse([592, sy, 672, sy + 80], fill=TERRA)
    d.text((632, sy + 40), n, font=font(SANSB, 42), fill=BRANCO, anchor="mm")
    sy = text_block(d, (700, sy + 2), t, font(SANSB, 38), TINTA, 310) + 58
footer(c); save(c, "post-1-circuito-app")

# Post 2 — sair do básico (grade de fotos)
c = post_base("SAIA DO BÁSICO")
y = headline(c, "Sua air fryer faz muito mais que batata frita.")
photos = ["asinha.jpg", "peixe.jpg", "bolo-cenoura.jpg", "legumes.jpg"]
pos = [(72, 420), (556, 420), (72, 816), (556, 816)]
for p, xy in zip(photos, pos):
    paste_shadow(c, cover_crop(f"{IMG}/{p}", 452, 364), xy, 34)
footer(c); save(c, "post-2-sair-do-basico")

# Post 3 — monte a semana
c = post_base("PLANEJE A SEMANA")
y = headline(c, "A semana inteira decidida antes do mercado.")
paste_shadow(c, cover_crop(f"{PRINTS}/app-semana.png", 520, 730), (72, 450), 40)
d = ImageDraw.Draw(c, "RGBA")
text_block(d, (650, 560), "Segunda a domingo, com modelos de 7 e 30 dias que você edita do seu jeito.",
           font(SANS, 40), TINTA, 360, leading=1.25)
pill(d, (650, 950), "7 + 30 DIAS", bg=OLIVA, size=30)
footer(c); save(c, "post-3-monte-a-semana")

# Post 4 — lista de compras
c = post_base("LISTA PRONTA")
y = headline(c, "A lista se monta sozinha, por seção do mercado.")
paste_shadow(c, cover_crop(f"{PRINTS}/app-lista.png", 520, 730), (488, 450), 40)
d = ImageDraw.Draw(c, "RGBA")
text_block(d, (72, 560), "Quantidades somadas para 2 ou 4 pessoas. É só riscar o que já tem em casa.",
           font(SANS, 40), TINTA, 360, leading=1.25)
pill(d, (72, 950), "2 OU 4 PESSOAS", bg=OLIVA, size=28)
footer(c); save(c, "post-4-lista-de-compras")

# Post 5 — heroína frango crocante
c = post_base("RECEITA DO APP")
y = headline(c, "Frango crocante com páprica defumada", size=66)
paste_shadow(c, cover_crop(f"{IMG}/frango.jpg", 936, 560), (72, 380), 40)
d = ImageDraw.Draw(c, "RGBA")
d.rounded_rectangle([72, 980, 1008, 1196], 34, fill=BRANCO + (255,))
infos = [("PREPARO", "10 min"), ("AIR FRYER", "14–16 min"), ("TEMPERATURA", "200 °C"), ("RENDE", "2 porções")]
x = 116
for label, val in infos:
    d.text((x, 1036), label, font=font(SANSB, 25), fill=TERRA)
    d.text((x, 1086), val, font=font(SERIF, 38), fill=TINTA)
    x += 228
footer(c, "Essa e outras 179 no Meu Menu Air Fryer"); save(c, "post-5-frango-crocante")

print("OK", sorted(os.listdir(OUT)))
