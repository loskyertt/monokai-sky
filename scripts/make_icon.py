# -*- coding: utf-8 -*-
"""Generate the Monokai Sky extension icon (night-sky crescent moon).

Pure standard library — renders 1024x1024 with 4x supersampling, downsamples
to 256x256 and encodes a PNG without any third-party dependency.

Usage: python scripts/make_icon.py
"""
import math
import os
import struct
import zlib

S = 1024   # render size (supersampled)
OUT = 256  # final icon size
SS = S // OUT

# Palette straight from the theme
BG_TOP = (35, 36, 30)      # deep sky, top
BG_BOT = (46, 47, 38)      # deep sky, bottom
MOON = (230, 219, 116)     # #E6DB74 string yellow
GLOW = (233, 219, 107)     # warm halo

MOON_C = (430.0, 430.0)
MOON_R = 330.0
CUT_C = (580.0, 370.0)     # subtracted circle -> crescent opening upper-right
CUT_R = 300.0

SPARKLES = [  # (x, y, size, color) — four-point sparkles in theme accents
    (810, 250, 42, (166, 226, 46)),    # green  #A6E22E
    (250, 810, 36, (102, 217, 239)),   # cyan   #66D9EF
    (840, 640, 30, (249, 38, 114)),    # pink   #F92672
]
DOTS = [  # (x, y, radius, color) — small distant stars
    (150, 180, 8, (231, 219, 116)),
    (700, 120, 9, (231, 219, 116)),
    (900, 420, 7, (231, 219, 116)),
    (120, 880, 8, (231, 219, 116)),
    (560, 920, 9, (231, 219, 116)),
    (930, 830, 6, (231, 219, 116)),
    (610, 330, 7, (205, 195, 105)),    # tiny star inside the crescent's hole
]


def sample(x, y):
    """Color at supersampled point (x, y) in [0, S)."""
    t = y / S
    base = [BG_TOP[i] + (BG_BOT[i] - BG_TOP[i]) * t for i in range(3)]

    # warm halo hugging the moon
    dx = x - MOON_C[0]
    dy = y - MOON_C[1]
    d = math.sqrt(dx * dx + dy * dy)
    g = 0.32 * math.exp(-((max(0.0, d - MOON_R) / (0.45 * MOON_R)) ** 2))
    col = [base[i] + (GLOW[i] - base[i]) * g for i in range(3)]

    # crescent = moon disc minus offset cut circle
    if d <= MOON_R:
        cdx = x - CUT_C[0]
        cdy = y - CUT_C[1]
        if math.sqrt(cdx * cdx + cdy * cdy) > CUT_R:
            return MOON

    for sx, sy, a, c in SPARKLES:
        ndx = abs(x - sx) / a
        ndy = abs(y - sy) / a
        if math.sqrt(ndx) + math.sqrt(ndy) <= 1.0:
            return c
    for sx, sy, r, c in DOTS:
        ddx = x - sx
        ddy = y - sy
        if ddx * ddx + ddy * ddy <= r * r:
            return c
    return col


def render():
    rows = []
    for oy in range(OUT):
        row = bytearray()
        for ox in range(OUT):
            r = g = b = 0
            for j in range(SS):
                y = oy * SS + j
                for i in range(SS):
                    c = sample(ox * SS + i, y)
                    r += c[0]
                    g += c[1]
                    b += c[2]
            n = SS * SS
            row += bytes((round(r / n), round(g / n), round(b / n)))
        rows.append(bytes(row))
    return rows


def chunk(tag, data):
    return (struct.pack(">I", len(data)) + tag + data
            + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))


def encode_png(rows):
    raw = b"".join(b"\x00" + row for row in rows)
    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", OUT, OUT, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw, 9))
            + chunk(b"IEND", b""))


if __name__ == "__main__":
    out_dir = os.path.join(os.path.dirname(__file__), "..", "images")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.normpath(os.path.join(out_dir, "icon.png"))
    with open(out_path, "wb") as f:
        f.write(encode_png(render()))
    print("wrote", out_path)
