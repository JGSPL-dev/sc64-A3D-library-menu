# Making 64DD disk labels

`labels.db` (the Analogue 3D's label database) has no art for 64DD disks. You can add your own. Each disk's label is stored under the disk's **signature**, so the same label shows:

* in this menu, in the disk's label window (Library, History, Favorites and the loading screen), and
* in the Analogue 3D's own Library, once the disk has an Analogue 3D entry.

Keep the labels you make to yourself: label artwork belongs to its publishers. This release contains none.

Everything you need is in `extras/dd-labels/` and `extras/tools/disk_labels.py`.

---

## The easy way (1.6.1): a folder of pictures

1. Make a folder **`/menu/dd-labels`** on the SummerCart64's SD card.
2. Download each disk's scan from the [LaunchBox Games Database: Nintendo 64DD](https://gamesdb.launchbox-app.com/platforms/games/194-nintendo-64dd) and save it in that folder as a **PNG**. Any file name works; naming it after the game (for example `Mario Artist Paint Studio.png`) sorts it A–Z in Choose Label. JPEGs aren't read: save them as PNG in any photo app first.
3. Restart the menu. A picture named exactly like a disk's file (or after its signature, below) is used for that disk straight away. For any other, press **C▶ → Options → Choose Label** on the disk and pick the picture by its file name.
4. For the Analogue 3D's own Library: **Settings → Menu Settings → Export Chosen Labels**, then copy `/a3d/Library` to the Analogue 3D's card (replace `labels.db` when asked; back up the 3D's own copy first). The disk also needs an Analogue 3D entry (C▶ → Analogue 3D → Create Analogue 3D Entry) and Signature Boot on.

The picture can be the whole disk (the label is found in the middle) or the label on its own, on a transparent or a plain background. Each picture is prepared once (a second or two) and kept in `.slots` inside the folder. No Python, command line or image editing needed.

**Cartridges work the same way:** put pictures of ROM hacks' or homebrew games' carts (for example their LaunchBox *Cart - Front*) in **`/menu/labels`**. The menu cuts the label out of the cart picture.

---

The rest of this guide is the manual way, putting labels straight into labels.db with the script, for anyone who prefers it (for example to share a labels.db).

---

## 1. Find the disk's signature

Each disk has an 8-character signature. It's the same for everyone, so a label made for a signature works on any card.

* **In the menu:** C▶ on the disk → **Disk Info** → **Signature**. It's also shown next to **Create Analogue 3D Entry** in the Analogue 3D category.
* **Released disks:**

  | Disk | Signature |
  |---|---|
  | Mario Artist: Paint Studio | `18F47B7F` |
  | Mario Artist: Talent Studio | `F0E168E0` |
  | Mario Artist: Communication Kit | `97F0336E` |
  | Mario Artist: Polygon Studio | `DE84A6A6` |
  | SimCity 64 | `FC473DC9` |
  | Kyojin no Doshin (Doshin the Giant) | `B623FC3B` |
  | Kyojin no Doshin: Kaihou Sensen Chibikko Chikko Daishuugou | `6DBE4263` |
  | Japan Pro Golf Tour 64 | `D1D0C664` |
  | Randnet Disk | `D92F073F` |
  | F-Zero X Expansion Kit | `7E0FC3B6` |
  | Dezaemon DD | `AA036D5D` |

  Other disks (development disks, fan translations, prototypes) get their own signature: read it in the menu.

---

## 2. Get the label art

**Get each game's disk scan from the [LaunchBox Games Database: Nintendo 64DD](https://gamesdb.launchbox-app.com/platforms/games/194-nintendo-64dd).** Open the game, go to its images, and download the cart (disk) scan. That's the picture to use in step 3.

Any of these works as the source picture:

* **The LaunchBox cart scan, or your own photo or scan of the whole disk.** The script finds the label in the middle of the grey shell and cuts it out. A straight-on photo works best: flat, square to the camera, evenly lit, nothing covering the label.
* **The label on its own,** for example one you draw yourself. Start from **`extras/dd-labels/dd-label-template-1770x1000.png`**:
  * 1770 × 1000 pixels: the real 64DD label's shape (1.77 : 1). Fill the whole canvas, edge to edge.
  * Keep titles and logos inside the **blue** line.
  * **Think big.** The menu shows the whole label at 42 × 31 pixels, and the Analogue 3D at 74 × 42. Small text turns to mush; a big title and bold colours read well.
  * Delete the guide text and lines before you save. Save as PNG.

---

## 3. Make the labels.db image

### Option A: with the script (recommended)

You need Python 3 and Pillow (`pip install pillow`). Back up your `labels.db` first.

Add one or more labels straight into a copy of your labels.db:

```
python3 disk_labels.py --db labels.db new-labels.db "Paint Studio.png:18F47B7F" "SimCity 64.jpg:FC473DC9"
```

* Put the signature after a colon. Alternatively, put it in the file name (`Paint Studio 18F47B7F.png`) and leave the colon out.
* A label already stored under the same signature is replaced.
* Your original `labels.db` isn't changed. The result is `new-labels.db`.

Or make the images only, to add with the labels.db editor:

```
python3 disk_labels.py out-folder "Paint Studio.png:18F47B7F"
```

This writes `out-folder/18F47B7F.png`, ready for the community [labels.db editor](https://enoznal.com/3d/labels.html): add it under that signature.

### Option B: by hand, in an image editor

A labels.db slot is a portrait cartridge label, **74 × 86 pixels**. A disk's landscape label goes across the middle of it:

* Start from **`extras/dd-labels/dd-label-slot-template-74x86.png`**. `dd-label-slot-template-74x86-x6-guide.png` is the same template six times larger, with the areas marked.
* Scale your label to exactly **74 × 42** and paste it over the magenta band (rows 22 to 63).
* Leave the bars above and below in disk grey (`#C8C8CC`). The menu reads only the band; the Analogue 3D shows the bars as part of the cartridge picture.
* Save as PNG, 74 × 86, with no transparency, and add it in the labels.db editor under the disk's signature.

---

## 4. Copy it to both cards

1. On the **SummerCart64's** card: `/menu/labels.db` (rename `new-labels.db` to `labels.db`).
2. On the **Analogue 3D's** card: `/Library/N64/Images/labels.db`.

Start the menu. The label shows in the disk's window. Disks without a label show a plain grey window.

* **Choose Label** (C▶ → Options) picks any other label for a disk, and **Reset Label** goes back to the disk's own.
* For the Analogue 3D's Library to show the disk at all, it needs an entry: C▶ → Analogue 3D → **Create Analogue 3D Entry**, then copy `/a3d/Library` to the Analogue 3D's card (see the README).

---

## Worked example

`extras/dd-labels/` also has an invented example:

| File | What it is |
|---|---|
| `example-label.png` | A label drawn on the 1770 × 1000 template |
| `example-slot-12345678.png` | What `disk_labels.py` made from it: the 74 × 86 slot, label across the middle, grey bars |
| `example-preview.png` | The slot enlarged (left), and how the menu shows it in the disk's window on the TV (right) |

Made with:

```
python3 disk_labels.py out example-label.png:12345678
```

---

## Troubleshooting

| Problem | Fix |
|---|---|
| "no signature" | Add `:SIGNATURE` after the file name, or put the 8-character code in the file name. |
| The cut-out includes part of the grey shell, or misses the label edge | Crop the photo to the label yourself (anything wider than about 1.4 : 1 is used whole), or photograph it straighter. |
| The label doesn't show in the menu | Check the signature in Disk Info matches the one you used, and that the new file is at `/menu/labels.db`. |
| It shows in the menu but not on the Analogue 3D | Copy the same labels.db to the Analogue 3D's card, and make sure the disk has an Analogue 3D entry. |
| No scan of your disk | Download its cart scan from the [LaunchBox Games Database: Nintendo 64DD](https://gamesdb.launchbox-app.com/platforms/games/194-nintendo-64dd), or draw one on the template. |
| Text on the label is unreadable | It's shown at 42 × 31 pixels: make the title bigger and bolder, and drop small print. |
