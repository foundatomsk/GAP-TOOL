#!/usr/bin/env python3
"""Generate the Gap Tool cursor PNGs (32x32 RGBA, hotspot at the centre).

    python3 make_cursors.py

19111.png  over a gap: double-headed arrow between two bars
19112.png  not over a gap: crosshair
Uses only the standard library so it runs anywhere.
"""
import struct
import zlib
import os

SIZE = 32
HERE = os.path.dirname(os.path.abspath(__file__))


def png(pixels, path):
    raw = b''.join(b'\x00' + bytes(sum(row, ())) for row in pixels)

    def chunk(tag, data):
        c = struct.pack('>I', len(data)) + tag + data
        return c + struct.pack('>I', zlib.crc32(tag + data) & 0xffffffff)

    out = b'\x89PNG\r\n\x1a\n'
    out += chunk(b'IHDR', struct.pack('>IIBBBBB', SIZE, SIZE, 8, 6, 0, 0, 0))
    out += chunk(b'IDAT', zlib.compress(raw, 9))
    out += chunk(b'IEND', b'')
    with open(path, 'wb') as f:
        f.write(out)


def blank():
    return [[(0, 0, 0, 0) for _ in range(SIZE)] for _ in range(SIZE)]


def put(px, x, y, color):
    if 0 <= x < SIZE and 0 <= y < SIZE:
        px[y][x] = color


def outlined(px, points, ink=(0, 0, 0, 255), halo=(255, 255, 255, 255)):
    # white halo first so the cursor reads on any background, then black ink
    for (x, y) in points:
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                put(px, x + dx, y + dy, halo)
    for (x, y) in points:
        put(px, x, y, ink)


def gap_cursor():
    px = blank()
    c = SIZE // 2
    pts = []
    # two vertical bars (the neighbouring objects' edges)
    for y in range(c - 9, c + 10):
        pts += [(c - 10, y), (c + 10, y)]
    # double-headed arrow between them
    for x in range(c - 7, c + 8):
        pts.append((x, c))
    for i in range(1, 5):
        pts += [(c - 7 + i, c - i), (c - 7 + i, c + i), (c + 7 - i, c - i), (c + 7 - i, c + i)]
    outlined(px, pts)
    return px


def nogap_cursor():
    px = blank()
    c = SIZE // 2
    pts = []
    for d in range(3, 11):
        pts += [(c - d, c), (c + d, c), (c, c - d), (c, c + d)]
    pts.append((c, c))
    outlined(px, pts)
    return px


if __name__ == '__main__':
    png(gap_cursor(), os.path.join(HERE, '19111.png'))
    png(nogap_cursor(), os.path.join(HERE, '19112.png'))
    print('wrote 19111.png and 19112.png')
