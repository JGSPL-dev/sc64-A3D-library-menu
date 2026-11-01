#!/usr/bin/env python3
"""Replace chosen glyphs of a font with hand-drawn pixel shapes, for a font drawn
without anti-aliasing (mkfont --monochrome) at one size.

At 12 px the header font's capitals are 8 pixels tall, too few for outline rendering:
diagonals step unevenly and some rows come out doubled. The capitals, digits and & are drawn
here pixel by pixel instead, as squares on the font's pixel grid, so mkfont reproduces them
exactly. Each keeps its original left edge. Every glyph gets at least one clear pixel before
the next, and the space is 3 pixels.

Usage: pixel_glyphs.py IN.ttf OUT.ttf --ppem 12
"""
import argparse
from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.boundsPen import BoundsPen

G = {
 'A': ["..#..", ".#.#.", ".#.#.", "#...#", "#...#", "#####", "#...#", "#...#"],
 'B': ["####.", "#...#", "#...#", "####.", "#...#", "#...#", "#...#", "####."],
 'C': [".###.", "#...#", "#....", "#....", "#....", "#....", "#...#", ".###."],
 'D': ["####.", "#...#", "#...#", "#...#", "#...#", "#...#", "#...#", "####."],
 'E': ["#####", "#....", "#....", "####.", "#....", "#....", "#....", "#####"],
 'F': ["#####", "#....", "#....", "####.", "#....", "#....", "#....", "#...."],
 'G': [".###.", "#...#", "#....", "#....", "#.###", "#...#", "#...#", ".###."],
 'H': ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#", "#...#"],
 'J': ["...#", "...#", "...#", "...#", "...#", "#..#", "#..#", ".##."],
 'K': ["#...#", "#..#.", "#.#..", "##...", "##...", "#.#..", "#..#.", "#...#"],
 'L': ["#...", "#...", "#...", "#...", "#...", "#...", "#...", "####"],
 'M': ["#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#", "#...#"],
 'N': ["#...#", "##..#", "##..#", "#.#.#", "#.#.#", "#..##", "#..##", "#...#"],
 'O': [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
 'P': ["####.", "#...#", "#...#", "####.", "#....", "#....", "#....", "#...."],
 'Q': [".###.", "#...#", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"],
 'R': ["####.", "#...#", "#...#", "####.", "#..#.", "#...#", "#...#", "#...#"],
 'S': [".###.", "#...#", "#....", ".###.", "....#", "....#", "#...#", ".###."],
 'T': ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
 'U': ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
 'V': ["#...#", "#...#", "#...#", ".#.#.", ".#.#.", ".#.#.", "..#..", "..#.."],
 'W': ["#...#", "#...#", "#...#", "#.#.#", "#.#.#", "#.#.#", "##.##", "#...#"],
 'X': ["#...#", "#...#", ".#.#.", "..#..", "..#..", ".#.#.", "#...#", "#...#"],
 'Y': ["#...#", "#...#", ".#.#.", ".#.#.", "..#..", "..#..", "..#..", "..#.."],
 'Z': ["#####", "....#", "...#.", "..#..", "..#..", ".#...", "#....", "#####"],
 '0': [".##.", "#..#", "#..#", "#..#", "#..#", "#..#", "#..#", ".##."],
 '1': [".#.", "##.", ".#.", ".#.", ".#.", ".#.", ".#.", "###"],
 '2': [".##.", "#..#", "...#", "...#", "..#.", ".#..", "#...", "####"],
 '3': ["###.", "...#", "...#", ".##.", "...#", "...#", "...#", "###."],
 '4': ["..#.", ".##.", "#.#.", "#.#.", "####", "..#.", "..#.", "..#."],
 '5': ["####", "#...", "#...", "###.", "...#", "...#", "#..#", ".##."],
 '6': [".##.", "#...", "#...", "###.", "#..#", "#..#", "#..#", ".##."],
 '7': ["####", "...#", "...#", "..#.", "..#.", ".#..", ".#..", ".#.."],
 '8': [".##.", "#..#", "#..#", ".##.", "#..#", "#..#", "#..#", ".##."],
 '9': [".##.", "#..#", "#..#", "#..#", ".###", "...#", "...#", ".##."],
 '&': [".##..", "#..#.", "#..#.", ".##..", "#.#.#", "#..#.", "#..#.", ".##.#"],
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('src'); ap.add_argument('dst')
    ap.add_argument('--ppem', type=float, required=True)
    a = ap.parse_args()
    f = TTFont(a.src)
    unit = f['head'].unitsPerEm / a.ppem
    cmap = f.getBestCmap(); gs = f.getGlyphSet(); glyf = f['glyf']; hmtx = f['hmtx']
    for ch, rows in G.items():
        name = cmap.get(ord(ch))
        if not name:
            continue
        bp = BoundsPen(gs); gs[name].draw(bp)
        left = round(bp.bounds[0] / unit) if bp.bounds else 0
        pen = TTGlyphPen(None)
        h = len(rows)
        for r, row in enumerate(rows):
            y0, y1 = (h - 1 - r) * unit, (h - r) * unit
            x = 0
            while x < len(row):
                if row[x] != '#':
                    x += 1
                    continue
                e = x
                while e < len(row) and row[e] == '#':
                    e += 1
                x0, x1 = (left + x) * unit, (left + e) * unit
                for px, py in ((x0, y0), (x0, y1), (x1, y1), (x1, y0)):   # clockwise
                    (pen.moveTo if (px, py) == (x0, y0) else pen.lineTo)((round(px), round(py)))
                pen.closePath()
                x = e
        glyf[name] = pen.glyph()
        adv, _ = hmtx[name]
        w = max(len(r) for r in rows)
        adv = max(adv, round((left + w + 1) * unit))   # at least one clear pixel to the next letter
        hmtx[name] = (adv, round(left * unit))
    # Every other glyph: at least one clear pixel before the next letter, and a 3-pixel space
    # (hinted, the outline advances came out at 1 pixel for I and the space, so letters touched).
    import math
    for code, name in cmap.items():
        if chr(code) in G or not (32 <= code < 127):
            continue
        adv, lsb = hmtx[name]
        if code == 32:
            hmtx[name] = (max(adv, round(3 * unit)), lsb)
            continue
        bp = BoundsPen(gs); gs[name].draw(bp)
        if bp.bounds:
            right = math.ceil(bp.bounds[2] / unit - 0.05)
            hmtx[name] = (max(adv, round((right + 1) * unit)), lsb)
    f.save(a.dst)


if __name__ == '__main__':
    main()
