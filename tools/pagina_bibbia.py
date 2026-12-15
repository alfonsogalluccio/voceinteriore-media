#!/usr/bin/env python3
"""Format "PAGINA EVIDENZIATA": foto ravvicinata di una pagina di Bibbia con il versetto evidenziato a pennarello.
Uso: python3 tools/pagina_bibbia.py '{"ref":"GEREMIA 29,11","prima":"testo prima","evidenzia":"versetto chiave","dopo":"testo dopo","out":"post.jpg","seed":1,"colore":"arancio"}'
- "evidenzia" deve essere SOLO testo biblico vero (CEI 2008 verificato): le parole nostre vanno nella didascalia.
- colori: arancio, giallo, verde, rosa. Formato 1080x1350 (4:5), immagine statica per Instagram (type "post").
"""
import json, sys, random, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

D = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(D, "fonts", "CrimsonText-Regular.ttf")
FONT_REF = os.path.join(D, "fonts", "CrimsonText-SemiBold.ttf")
COL = {"arancio": (252, 178, 95), "giallo": (250, 214, 70), "verde": (170, 220, 110), "rosa": (245, 150, 170)}

def wrap(draw, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= width: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def main(S):
    rnd = random.Random(S.get("seed", 1))
    W, H = 1500, 1750                      # tela più grande: poi ruoto e ritaglio (bordi tagliati = foto vera)
    paper = (232 + rnd.randint(-6, 4), 216 + rnd.randint(-6, 4), 186 + rnd.randint(-8, 4))
    img = Image.new("RGB", (W, H), paper)
    # grana della carta
    noise = Image.effect_noise((W, H), 22).convert("L")
    img = Image.blend(img, Image.merge("RGB", [noise] * 3), 0.07)
    d = ImageDraw.Draw(img)
    size = S.get("size", 84)
    f = ImageFont.truetype(FONT, size); fr = ImageFont.truetype(FONT_REF, int(size * 0.95))
    x0, colw, lh = 150, 1260, int(size * 1.18)   # colonna più larga della foto finale: le righe escono dal bordo
    blocks = []
    if S.get("prima"): blocks += [("t", l) for l in wrap(d, S["prima"], f, colw)] + [("gap", "")]
    blocks += [("ref", S["ref"]), ("gap", "")]
    blocks += [("h", l) for l in wrap(d, S["evidenzia"], f, colw - 180)]
    if S.get("dopo"): blocks += [("t", l) for l in wrap(d, S["dopo"], f, colw)]
    total = sum(lh if k != "gap" else lh // 2 for k, _ in blocks)
    y = (H - total) // 2 + S.get("sposta_y", 0)
    hl = Image.new("RGB", (W, H), (255, 255, 255)); dh = ImageDraw.Draw(hl)
    col = COL.get(S.get("colore", "arancio"), COL["arancio"])
    ink = (38, 32, 28)
    for k, l in blocks:
        if k == "gap": y += lh // 2; continue
        if k == "ref":
            sp = " ".join(l.upper())            # maiuscole spaziate
            tw = d.textlength(sp, font=fr); d.text(((W - tw) / 2, y), sp, font=fr, fill=ink)
        elif k == "h":
            tw = d.textlength(l, font=f); tx = (W - tw) / 2
            # pennarello: rettangolo irregolare con bordi un po' storti
            pad = 18
            pts = [(tx - pad + rnd.randint(-8, 6), y + size * 0.22 + rnd.randint(-4, 4)),
                   (tx + tw + pad + rnd.randint(-6, 10), y + size * 0.18 + rnd.randint(-4, 4)),
                   (tx + tw + pad + rnd.randint(-6, 10), y + size * 1.22 + rnd.randint(-4, 4)),
                   (tx - pad + rnd.randint(-8, 6), y + size * 1.25 + rnd.randint(-4, 4))]
            dh.polygon(pts, fill=col)
            d.text((tx, y), l, font=f, fill=ink)
        else:
            d.text((x0 - 120, y), l, font=f, fill=ink)
        y += lh
    hl = hl.filter(ImageFilter.GaussianBlur(3))
    img = ImageChops.multiply(img, hl)          # il colore "beve" nella carta come un pennarello vero
    img = img.rotate(S.get("ruota", rnd.uniform(-1.6, 1.6)), resample=Image.BICUBIC, fillcolor=paper)
    # vignettatura morbida e leggera sfocatura da fotografia
    vig = Image.new("L", (W, H), 0); dv = ImageDraw.Draw(vig)
    dv.ellipse((-W * 0.15, -H * 0.1, W * 1.15, H * 1.1), fill=255)
    vig = vig.filter(ImageFilter.GaussianBlur(220))
    img = Image.composite(img, ImageChops.multiply(img, Image.new("RGB", (W, H), (205, 190, 170))), vig)
    img = img.filter(ImageFilter.GaussianBlur(0.7))
    l, t = (W - 1080) // 2, (H - 1350) // 2
    img = img.crop((l, t, l + 1080, t + 1350))
    img.save(S.get("out", "post.jpg"), quality=93)
    print("ok", S.get("out", "post.jpg"))

if __name__ == "__main__":
    main(json.loads(sys.argv[1]))
