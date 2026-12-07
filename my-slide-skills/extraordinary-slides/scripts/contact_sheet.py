#!/usr/bin/env python3
"""Build contact sheets from a folder of slide images, for reviewing deck rhythm.

Usage: python3 -I contact_sheet.py IMAGES_DIR OUT_PREFIX [--cols 3] [--per-sheet 9] [--width 640]

Reads *.png and *.jpg in IMAGES_DIR in name order and writes OUT_PREFIX1.jpg, OUT_PREFIX2.jpg, ...
Requires Pillow.
"""
import argparse
import glob
import os

from PIL import Image, ImageDraw


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("images_dir")
    ap.add_argument("out_prefix")
    ap.add_argument("--cols", type=int, default=3)
    ap.add_argument("--per-sheet", type=int, default=9)
    ap.add_argument("--width", type=int, default=640, help="thumbnail width in px")
    args = ap.parse_args()

    files = sorted(
        glob.glob(os.path.join(args.images_dir, "*.png"))
        + glob.glob(os.path.join(args.images_dir, "*.jpg"))
    )
    if not files:
        raise SystemExit("no images found")

    pad = 16
    for sheet_no, start in enumerate(range(0, len(files), args.per_sheet), 1):
        group = files[start : start + args.per_sheet]
        thumbs = []
        for f in group:
            im = Image.open(f).convert("RGB")
            h = round(args.width * im.height / im.width)
            thumbs.append(im.resize((args.width, h)))
        th = max(t.height for t in thumbs)
        rows = (len(thumbs) + args.cols - 1) // args.cols
        sheet = Image.new(
            "RGB",
            (args.cols * (args.width + pad) + pad, rows * (th + pad) + pad),
            "#808080",
        )
        draw = ImageDraw.Draw(sheet)
        for i, t in enumerate(thumbs):
            x = pad + (i % args.cols) * (args.width + pad)
            y = pad + (i // args.cols) * (th + pad)
            sheet.paste(t, (x, y))
            draw.text((x + 8, y + 8), str(start + i + 1), fill="#ffffff")
        out = f"{args.out_prefix}{sheet_no}.jpg"
        sheet.save(out, quality=88)
        print(out)


if __name__ == "__main__":
    main()
