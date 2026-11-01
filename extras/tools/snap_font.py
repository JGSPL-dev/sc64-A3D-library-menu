#!/usr/bin/env python3
"""Snap a TrueType font's straight edges to the pixel grid at one pixel size.

libdragon's mkfont rasterises outlines without hinting, so a stem or bar that falls
between two pixels is drawn as two half-bright lines. This moves every horizontal
and vertical edge (and the advance width) onto whole pixels for the size the menu
uses, keeps stems at least 1 px, and moves curves along smoothly with their edges.

    snap_font.py in.ttf out.ttf --ppem 18
"""
import argparse
import math
from fontTools.ttLib import TTFont
from fontTools.varLib.iup import iup_contour

def snap_axis(coords, ends, flags, axis, unit, min_len):
    pts = list(coords)
    out = []
    start = 0
    for end in ends:
        c = pts[start:end + 1]
        n = len(c)
        deltas = [None] * n
        # Edge points: on-curve points whose neighbour along the contour is on the same line.
        for i in range(n):
            if not (flags[start + i] & 1):
                continue
            for j in ((i - 1) % n, (i + 1) % n):
                if (flags[start + j] & 1) and c[j][axis] == c[i][axis] and abs(c[j][1 - axis] - c[i][1 - axis]) >= min_len * unit:
                    v = c[i][axis]
                    deltas[i] = round(v / unit) * unit - v
                    break
        # Keep every stem at least one pixel: an edge pair that collapsed gets pushed apart.
        edges = sorted(set(round((c[i][axis] + deltas[i]) / unit) for i in range(n) if deltas[i] is not None))
        if all(d is None for d in deltas):
            out.extend(c)
        else:
            orig = sorted(set(c[i][axis] for i in range(n) if deltas[i] is not None))
            for a, b in zip(orig, orig[1:]):
                if round(a / unit) == round(b / unit) and (b - a) > unit * 0.4:
                    # Pixel ranges of the pair collapse: move the upper/right edge out by one pixel.
                    for i in range(n):
                        if deltas[i] is not None and c[i][axis] == b:
                            deltas[i] = (round(a / unit) + 1) * unit - b
            full = [(0, d) if axis else (d, 0) for d in deltas]
            full = [None if d is None else f for d, f in zip(deltas, full)]
            moved = iup_contour(full, c)
            out.extend((p[0] + m[0], p[1] + m[1]) for p, m in zip(c, moved))
        start = end + 1
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('src'); ap.add_argument('dst')
    ap.add_argument('--ppem', type=float, required=True, help='pixels per em (mkfont --size)')
    ap.add_argument('--min-stem', type=float, default=3.0, help='only snap vertical edges at least this many pixels long')
    ap.add_argument('--min-bar', type=float, default=2.0, help='only snap horizontal edges at least this many pixels long')
    ap.add_argument('--flatten-overshoot', type=float, default=0, help='pull round letters back to the cap height / x-height / baseline when they overshoot by up to this many pixels')
    ap.add_argument('--pixel-font', action='store_true', help='round every point to the grid (for pixel-art fonts such as VT323)')
    a = ap.parse_args()
    f = TTFont(a.src)
    unit = f['head'].unitsPerEm / a.ppem
    glyf = f['glyf']; hmtx = f['hmtx']
    os2 = f['OS/2']
    keys = [0, getattr(os2, 'sCapHeight', 0) or 0, getattr(os2, 'sxHeight', 0) or 0]
    keys = [k for k in keys if k is not None]
    for name in f.getGlyphOrder():
        g = glyf[name]
        if g.isComposite() or g.numberOfContours <= 0:
            if name in hmtx.metrics:
                adv, lsb = hmtx.metrics[name]
                hmtx.metrics[name] = (int(round(round(adv / unit) * unit)), lsb)
            continue
        coords, ends, flags = g.getCoordinates(glyf)
        if a.flatten_overshoot:
            # Round letters (O, C, S, G...) reach a little above the cap height and below the
            # baseline. At small sizes that shows as letters of different heights: pull them in.
            tol = unit * a.flatten_overshoot
            cs = [(x, y) for x, y in coords]
            for i, (x, y) in enumerate(cs):
                for k in keys:
                    if y != k and abs(y - k) <= tol and ((k == 0 and y < 0) or (k > 0 and y > k)):
                        cs[i] = (x, k)
                        break
            coords = type(coords)(cs)
        if a.pixel_font:
            # Pixel-art font: put every corner on the screen grid, so each font pixel
            # becomes whole screen pixels (some 1, some 2 wide) instead of a blur.
            pts = [(round(x / unit) * unit, round(y / unit) * unit) for x, y in coords]
            g.coordinates = type(coords)([(int(round(x)), int(round(y))) for x, y in pts])
            g.recalcBounds(glyf)
            adv, _ = hmtx.metrics[name]
            hmtx.metrics[name] = (int(round(round(adv / unit) * unit)), g.xMin)
            continue
        pts = snap_axis(list(coords), ends, flags, 1, unit, a.min_bar)   # horizontal edges (y)
        pts = snap_axis(pts, ends, flags, 0, unit, a.min_stem)          # vertical edges (x)
        g.coordinates = type(coords)([(int(round(x)), int(round(y))) for x, y in pts])
        g.recalcBounds(glyf)
        adv, _ = hmtx.metrics[name]
        hmtx.metrics[name] = (int(round(round(adv / unit) * unit)), g.xMin)
    for t in ('fpgm', 'prep', 'cvt '):
        if t in f: del f[t]
    f.save(a.dst)

if __name__ == '__main__':
    main()
