"""Compose la couverture de *Sport & Yoga* : photo en haut, bandeau titre en bas.

Usage : python tools/make_cover.py [--font-bold CHEMIN.ttf] [--font-italic CHEMIN.ttf]

Entrée  : images/cover-photo-yesudian.png (photo agrandie, sans bandeau)
Sorties :
- images/cover-print-a5.png : 1re de couverture A5 + 3 mm de fond perdu,
  1819 × 2551 px à 300 dpi (14,8 × 21 cm rogné)
- images/cover-print-a5.pdf : même image en PDF, pour l'imprimeur
- images/cover-epub.jpg     : version EPUB, zone rognée (sans fond perdu),
  1600 px de large

Par défaut, la police est Georgia (installée avec Windows). Pour une autre police,
passer les fichiers .ttf en paramètre (ex. Libre Baskerville, Cormorant Garamond).
"""
import argparse
import os

from PIL import Image, ImageDraw, ImageFont

DPI = 300
MM = DPI / 25.4
BLEED = round(3 * MM)                       # 35 px
TRIM_W, TRIM_H = round(148 * MM), round(210 * MM)   # 1748 × 2480
W, H = TRIM_W + 2 * BLEED, TRIM_H + 2 * BLEED       # 1819 × 2551 (≈)
SAFE = BLEED + round(5 * MM)                # marge de sécurité du texte

BAND_COLOR = (38, 36, 34)       # anthracite chaud
TEXT_COLOR = (240, 234, 222)    # ivoire
RULE_COLOR = (150, 142, 128)    # filet entre photo et bandeau

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = "C:/Windows/Fonts"


def compose(font_bold, font_italic):
    photo = Image.open(os.path.join(ROOT, "images", "cover-photo-yesudian.png")).convert("L")
    photo_h = round(photo.height * W / photo.width)
    photo = photo.resize((W, photo_h), Image.LANCZOS).convert("RGB")

    cover = Image.new("RGB", (W, H), BAND_COLOR)
    cover.paste(photo, (0, 0))
    draw = ImageDraw.Draw(cover)

    # Filet fin à la jonction photo / bandeau.
    draw.rectangle((0, photo_h, W, photo_h + 6), fill=RULE_COLOR)

    # Titre : « Sport » et « Yoga » en gras, « & » en italique, plus petit,
    # à la manière du « and » de la couverture originale.
    band_top = photo_h + 6
    band_bottom = H - BLEED
    size = 210
    big = ImageFont.truetype(font_bold, size)
    amp = ImageFont.truetype(font_italic, round(size * 0.8))
    parts = [("Sport", big), ("&", amp), ("Yoga", big)]
    gap = round(size * 0.18)    # espace autour de \u00ab & \u00bb (pas d'espace fine dans Georgia)

    widths = [draw.textlength(t, font=f) for t, f in parts]
    total = sum(widths) + 2 * gap
    max_w = W - 2 * SAFE
    if total > max_w:
        raise SystemExit(f"Titre trop large ({total:.0f} px > {max_w} px) : réduire size.")

    # Ligne de base commune, centrée verticalement dans la partie visible du bandeau.
    cap_h = big.getbbox("S")[3] - big.getbbox("S")[1]
    baseline = round((band_top + band_bottom) / 2 + cap_h / 2)
    x = (W - total) / 2
    for (text, font), w in zip(parts, widths):
        draw.text((x, baseline), text, font=font, fill=TEXT_COLOR, anchor="ls")
        x += w + gap

    return cover


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--font-bold", default=f"{FONTS}/georgiab.ttf")
    ap.add_argument("--font-italic", default=f"{FONTS}/georgiai.ttf")
    args = ap.parse_args()

    cover = compose(args.font_bold, args.font_italic)
    out = os.path.join(ROOT, "images")
    cover.save(os.path.join(out, "cover-print-a5.png"), dpi=(DPI, DPI))
    cover.save(os.path.join(out, "cover-print-a5.pdf"), resolution=DPI)

    trimmed = cover.crop((BLEED, BLEED, W - BLEED, H - BLEED))
    epub_h = round(trimmed.height * 1600 / trimmed.width)
    trimmed.resize((1600, epub_h), Image.LANCZOS).save(
        os.path.join(out, "cover-epub.jpg"), quality=92, dpi=(DPI, DPI))
    print(f"Couverture : {W}×{H} px ; EPUB : 1600×{epub_h} px")


if __name__ == "__main__":
    main()
