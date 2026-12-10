"""
Page QR code for the digital business card.

Creates, from one URL:
  qr-page.png       1000x1000 px, navy modules on white, for phone screens
  qr-page.svg       vector version, sharp at any print size
  qr-page-logo.png  1000x1000 px with the Collective Joy mark in the centre

Error correction is level H (about 30% recoverable), so the centre logo is safe.

Usage (run from this folder):
  python make_qr_page.py https://morabian7-ux.github.io/collective-joy-card/
"""
import sys
import qrcode
from qrcode.constants import ERROR_CORRECT_H
from PIL import Image, ImageDraw

NAVY = (29, 95, 181)      # #1d5fb5, same as the card name colour
WHITE = (255, 255, 255)
SIZE = 1000               # px for PNG outputs
BORDER = 4                # quiet zone, in modules (QR spec minimum)
LOGO_WIDTH = 190          # centre mark width, px (about 19% of the code)
LOGO_PAD = 12             # white backing around the mark, px


def build_matrix(url: str):
    qr = qrcode.QRCode(error_correction=ERROR_CORRECT_H, box_size=1, border=BORDER)
    qr.add_data(url)
    qr.make(fit=True)
    return qr.get_matrix()  # list of rows, True = dark, border already included


def save_png(matrix, path: str, logo_path: str | None = None) -> None:
    n = len(matrix)
    img = Image.new("RGB", (SIZE, SIZE), WHITE)
    draw = ImageDraw.Draw(img)
    for r, row in enumerate(matrix):
        y0 = round(r * SIZE / n)
        y1 = round((r + 1) * SIZE / n)
        for c, dark in enumerate(row):
            if dark:
                x0 = round(c * SIZE / n)
                x1 = round((c + 1) * SIZE / n)
                draw.rectangle([x0, y0, x1 - 1, y1 - 1], fill=NAVY)
    if logo_path:
        crest = Image.open(logo_path).convert("RGBA")
        h = round(crest.height * LOGO_WIDTH / crest.width)
        crest = crest.resize((LOGO_WIDTH, h), Image.LANCZOS)
        box_w, box_h = LOGO_WIDTH + 2 * LOGO_PAD, h + 2 * LOGO_PAD
        x = (SIZE - box_w) // 2
        y = (SIZE - box_h) // 2
        draw.rectangle([x, y, x + box_w - 1, y + box_h - 1], fill=WHITE)
        img.paste(crest, (x + LOGO_PAD, y + LOGO_PAD), crest)
    img.save(path, "PNG", optimize=True)


def save_svg(matrix, path: str) -> None:
    n = len(matrix)
    parts = []
    for r, row in enumerate(matrix):
        for c, dark in enumerate(row):
            if dark:
                parts.append(f"M{c} {r}h1v1h-1z")
    svg = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{SIZE}" height="{SIZE}" '
        f'viewBox="0 0 {n} {n}" shape-rendering="crispEdges">\n'
        f'  <rect width="{n}" height="{n}" fill="#ffffff"/>\n'
        f'  <path fill="#1d5fb5" d="{"".join(parts)}"/>\n'
        '</svg>\n'
    )
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(svg)


def main() -> None:
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    url = sys.argv[1]
    matrix = build_matrix(url)
    save_png(matrix, "qr-page.png")
    print("saved qr-page.png")
    save_svg(matrix, "qr-page.svg")
    print("saved qr-page.svg")
    save_png(matrix, "qr-page-logo.png", logo_path="cj-mark.png")
    print("saved qr-page-logo.png")
    print(f"modules per side (with border): {len(matrix)}; url: {url}")


if __name__ == "__main__":
    main()
