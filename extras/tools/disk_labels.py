#!/usr/bin/env python3
"""Make labels.db images for 64DD disks from photos or scans.

The SC64 A3D Library Menu shows a 64DD disk's label from labels.db, stored under the disk's
signature (the 8-character code next to Configure > Analogue 3D > Create Analogue 3D Entry, and
under Disk Info). labels.db holds portrait cartridge labels (74x86), so a disk's landscape label
is stored letterboxed: full width, 74x42, centred, with disk-grey bars above and below. The menu
cuts the middle band back out for the disk's label window; the Analogue 3D's own Library shows the
label across the middle of its cartridge picture.

Usage:
    disk_labels.py OUTPUT_FOLDER IMAGE[:SIGNATURE] [IMAGE[:SIGNATURE] ...]
    disk_labels.py --db labels.db NEW_labels.db IMAGE[:SIGNATURE] [...]

With --db, the labels are added straight into a copy of your labels.db (a label already there
under the same signature is replaced) and written to NEW_labels.db; your original isn't changed.

Each IMAGE is either a whole-disk photo or scan (the label is found and cut out) or the label on
its own. The signature comes after a colon, or from an 8-character hex code in the file name
(for example "Paint Studio 1A2B3C4D.png"). Each result is saved as OUTPUT_FOLDER/<SIGNATURE>.png.

Without --db, add each PNG to your labels.db under its signature with the community labels.db editor
(https://enoznal.com/3d/labels.html), and copy the updated labels.db to the Analogue 3D's card
(/Library/N64/Images/labels.db) and to the SummerCart64's card (/menu/labels.db).

Keep the label art to yourself: it belongs to its publishers. Needs Pillow (pip install pillow).
"""
import os
import re
import sys
from PIL import Image

SLOT_W, SLOT_H = 74, 86
BAND_H = (SLOT_W * 100 + 88) // 177          # 42: the label's 1.77:1 shape across the slot
BAND_Y = (SLOT_H - BAND_H) // 2              # 22, as the menu reads it back
BAR = (0xC8, 0xC8, 0xCC)                     # disk grey for the bars


def is_disk_body(p):
    r, g, b = p[:3]
    return max(r, g, b) - min(r, g, b) < 22 and 120 <= max(r, g, b) <= 222


def cut_label(im):
    """Find the label on a whole-disk image: the area in the middle that isn't the grey shell."""
    im = im.convert('RGBA')
    box = im.getbbox()
    if box:
        im = im.crop(box)
    rgb = im.convert('RGB')
    w, h = rgb.size
    if w / h > 1.4:              # already a label on its own
        return rgb
    px = rgb.load()
    xs = range(int(w * 0.2), int(w * 0.8), 3)
    ys = range(int(h * 0.3), int(h * 0.72), 3)
    rows = [y for y in range(int(h * 0.25), int(h * 0.78))
            if sum(0 if is_disk_body(px[x, y]) else 1 for x in xs) / len(xs) > 0.6]
    cols = [x for x in range(int(w * 0.12), int(w * 0.88))
            if sum(0 if is_disk_body(px[x, y]) else 1 for y in ys) / len(ys) > 0.6]
    if rows and cols:
        x0, x1, y0, y1 = min(cols), max(cols), min(rows), max(rows)
        if 1.5 < (x1 - x0) / max(1, y1 - y0) < 2.1:
            return rgb.crop((x0, y0, x1 + 1, y1 + 1))
    # Fall back to where the label sits on a real 64DD disk.
    return rgb.crop((round(w * 0.23), round(h * 0.375), round(w * 0.777), round(h * 0.683)))


def slot_image(label):
    out = Image.new('RGB', (SLOT_W, SLOT_H), BAR)
    out.paste(label.resize((SLOT_W, BAND_H), Image.BOX), (0, BAND_Y))
    return out


# labels.db layout (as the Analogue 3D writes it): a 0x100-byte header, then up to 4096 keys
# (little-endian, sorted, the rest 0xFFFFFFFF) at 0x100, then one 25600-byte slot per key from
# 0x4100: 74x86 pixels as B, G, R, A, padded with 0xFF.
KEYS_AT, KEYS_SIZE, DATA_AT, SLOT = 0x100, 0x4000, 0x4100, 25600


def read_db(path):
    import struct
    d = open(path, 'rb').read()
    if d[1:12] != b'Analogue-Co':
        sys.exit(f'{path}: not a labels.db')
    keys = []
    for i in range(KEYS_SIZE // 4):
        k = struct.unpack_from('<I', d, KEYS_AT + i * 4)[0]
        if k == 0xFFFFFFFF or (keys and k <= keys[-1]):
            break
        keys.append(k)
    slots = {k: d[DATA_AT + i * SLOT: DATA_AT + (i + 1) * SLOT] for i, k in enumerate(keys)}
    return d[:KEYS_AT], slots


def write_db(path, header, slots):
    import struct
    keys = sorted(slots)
    if len(keys) > KEYS_SIZE // 4:
        sys.exit('labels.db is full (4096 labels)')
    table = b''.join(struct.pack('<I', k) for k in keys).ljust(KEYS_SIZE, b'\xff')
    with open(path, 'wb') as f:
        f.write(header)
        f.write(table)
        for k in keys:
            f.write(slots[k])


def slot_bytes(img):
    raw = img.convert('RGBA').tobytes('raw', 'BGRA')
    return raw.ljust(SLOT, b'\xff')


def parse_arg(arg):
    path, _, sig = arg.rpartition(':') if re.search(r':[0-9A-Fa-f]{8}$', arg) else (arg, '', '')
    if not sig:
        m = re.search(r'\b([0-9A-Fa-f]{8})\b', os.path.basename(path))
        sig = m.group(1) if m else ''
    return path, sig.upper()


def main():
    if len(sys.argv) >= 5 and sys.argv[1] == '--db':
        header, slots = read_db(sys.argv[2])
        added = 0
        for arg in sys.argv[4:]:
            path, sig = parse_arg(arg)
            if not sig:
                print(f'{path}: no signature (add :SIGNATURE, as shown in the menu)')
                continue
            slots[int(sig, 16)] = slot_bytes(slot_image(cut_label(Image.open(path))))
            added += 1
            print(f'{path} -> {sig}')
        write_db(sys.argv[3], header, slots)
        print(f'{sys.argv[3]}: {len(slots)} labels ({added} disk labels added or replaced)')
        return
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    out_dir = sys.argv[1]
    os.makedirs(out_dir, exist_ok=True)
    for arg in sys.argv[2:]:
        path, _, sig = arg.rpartition(':') if re.search(r':[0-9A-Fa-f]{8}$', arg) else (arg, '', '')
        if not sig:
            m = re.search(r'\b([0-9A-Fa-f]{8})\b', os.path.basename(path))
            sig = m.group(1) if m else ''
        if not sig:
            print(f'{path}: no signature (add :SIGNATURE, as shown in the menu)')
            continue
        img = slot_image(cut_label(Image.open(path)))
        dest = os.path.join(out_dir, sig.upper() + '.png')
        img.save(dest)
        print(f'{path} -> {dest}')


if __name__ == '__main__':
    main()
