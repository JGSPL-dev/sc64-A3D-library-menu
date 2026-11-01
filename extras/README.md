# Extras

Not needed to use the menu.

- `dd-labels/`: templates for 64DD disk labels (a 1770 × 1000 drawing canvas and the 74 × 86 labels.db slot)
  and an invented worked example. See `DD-LABELS.md`.
- `tools/disk_labels.py`: turns a photo or scan of a 64DD disk (or its label) into a labels.db image,
  or adds it straight into a copy of your labels.db under the disk's signature. See "Labels for 64DD disks"
  in the README. Needs Python 3 and Pillow.
- `tools/snap_font.py` and `tools/pixel_glyphs.py`: the font tools used for the menu's text
  (snapping outlines to the pixel grid, and drawing the header capitals pixel by pixel).
- `tools/bake_sprites.py`: pre-renders the cartridge and 64DD art at exact on-screen sizes.
- `tools/A3D Pixel Test.z64`: test ROM showing 1-4px line patterns at 640 and 800 pixels wide (press A to switch).
  It showed that the Analogue 3D displays 640 across pixel-perfect and doesn't support wider framebuffers.
  `pixeltest-main.c` is its source.
- `screens/`: simulated layouts drawn during development. They are mockups, not screen captures.

All the tools are also in the source, under tools/.
