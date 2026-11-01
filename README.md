# SC64 A3D Library Menu

A 3DOS-style menu for the **SummerCart64**, designed for the **Analogue 3D**.

![Library screen on an Analogue 3D](examples/02-library-games.png)

The menu replaces the stock SummerCart64 file list with a 3DOS-style screen. Your SD card's folders become a row of cartridges, each game shows its own label art, and its details (players, accessories, region, developers, publishers, release) sit under the cart. The familiar Library, History, Favorites and Settings tabs run along the top. Games the Analogue 3D doesn't know, such as ROM hacks, homebrew and 64DD disks, can get their own labels, their own Analogue 3D display and hardware settings, and their own Memories.

It is built on [N64FlashcartMenu](https://github.com/Polprzewodnikowy/N64FlashcartMenu) v0.3.5 and keeps all of its features: per-game settings, cheats, 64DD, Controller Pak tools, saves and fast reboot.

> Unofficial fan project built with CLAUDE. It is not affiliated with or endorsed by Analogue, Nintendo or the SummerCart64 / N64FlashcartMenu developers.

## Screenshots

Taken on an Analogue 3D with version 1.6.1, in `examples/`:

| File | Screen |
|---|---|
| `01-library-folders.png` | Library folder row |
| `02-library-games.png` | A folder's games, with the game info under the selected cart |
| `03-64dd-disks.png` | 64DD disks with their labels, and disk info |
| `04-favorites.png` | Favorites, with ROM hacks and a disk showing labels from pictures |
| `05-configure-customization.png`, `06-configure-cheats.png` | Configure (C▶ on a game) |
| `07-choose-label-a-z.png`, `08-choose-label-pictures.png` | Choose Label, A–Z by name, with label pictures among them |
| `09-menu-settings-general.png`, `10-menu-settings-export.png`, `11-menu-settings-inputs.png` | Menu Settings: Name Labels from My Games, Export Chosen Labels, Inputs |
| `12-controller-pak.png` | Controller Pak manager |

> The Analogue 3D's own screenshots save the menu at 1280×480, which looks squashed. These have been scaled to 2560×1440 (each pixel exactly 2 wide by 3 tall) so they match what you see on screen.

## Contents

**Part 1: Quick start**
- [Ten steps to set up](#part-1-quick-start)

**Part 2: Using the menu**
- [Controls](#controls)
- [Screens](#screens)
- [Labels](#labels): labels.db, Choose Label, label pictures, Export Chosen Labels
- [Analogue 3D entries](#analogue-3d-entries): own settings and Memories for hacks, homebrew and disks
- [64DD disks](#64dd-disks)
- [Game info](#game-info)

**Part 3: Advanced**
- [32-bit colour](#32-bit-colour)
- [Settings files](#settings-files)
- [Your own game info and label names](#your-own-game-info-and-label-names)
- [Editing labels.db yourself](#editing-labelsdb-yourself)
- [Updating and going back to the stock menu](#updating-and-going-back-to-the-stock-menu)
- [Troubleshooting](#troubleshooting)
- [Known limitations](#known-limitations)
- [What's in this folder](#whats-in-this-folder)
- [Building from source](#building-from-source)
- [Credits and licences](#credits-and-licences)

---

# Part 1: Quick start

**This guide presumes your SummerCart64 is already set up, with your N64 and 64DD games on its SD card.** If it isn't, follow the instructions on the [SummerCart64 project page](https://github.com/Polprzewodnikowy/SummerCart64) first, then come back here to change the stock menu.

**You need:** a SummerCart64 (firmware **2.17 or newer**; check under Settings → Flashcart Information), an Analogue 3D with its latest firmware, both SD cards, and a PC or Mac to copy files. The same ten steps are in `QUICK-START.md` on their own.

### 1. Back up the stock menu

Copy `sc64menu.n64` from the root of the SummerCart64's SD card to your PC, and rename the copy `sc64menu-stock.n64`. Keep it on your PC, not on the card.

### 2. Copy the menu onto the SummerCart64's card

From this zip's `install` folder:

* `sc64menu.n64` → the **root** of the card (replace the old one)
* `menu/library.ini` and `menu/gameinfo.db` → the card's **`menu`** folder (create it if it isn't there)

Upgrading? Keep your own `library.ini`, and replace `gameinfo.db`.

Your games, folders, saves and 64DD IPL files stay exactly where they are: the menu uses the card as you already have it.

### 3. Bring over the Analogue 3D's label art

On the **Analogue 3D's** card, copy `/Library/N64/Images/labels.db` to the SummerCart64's card as **`/menu/labels.db`**. Every game the Analogue 3D knows now shows its label.

### 4. Optional: choose the settings new entries start with

Step 9 gives games their own Analogue 3D settings. By default each one starts in Clean mode at 4:3, and you change it once on the Analogue 3D. To start them all with your own preferred settings instead, copy a `settings.json` from any game folder on the Analogue 3D's card (`/Library/N64/Games/<game>/`, one set up the way you like) into **`/a3d/template/`** on the SummerCart64's card.

### 5. Set the Analogue 3D's display for the SummerCart64

Put both cards back and start the SummerCart64 on the Analogue 3D. In the Analogue 3D's settings for the **SummerCart64**, set Display mode **Clean**, Image size **Fill**, Image fit **Stretch**. This only changes the menu, not your games.

### 6. First start

* **Settings → About** should show `0.3.5-library-…`.
* **Settings → Menu Settings → General → Name Labels from My Games** (A). It reads your games once, so Choose Label can list labels A–Z by name. It takes a while on a big card the first time.

### 7. Add pictures for the games labels.db doesn't have

ROM hacks, homebrew and 64DD disks have no label of their own. For each one:

1. Find the game on the [LaunchBox Games Database](https://gamesdb.launchbox-app.com) (search its name; 64DD disks are all listed under [Nintendo 64DD](https://gamesdb.launchbox-app.com/platforms/games/194-nintendo-64dd)) and download its **Cart - Front** picture (for disks, the disk scan). For example, [Smash Remix](https://gamesdb.launchbox-app.com/games/details/168995-smash-remix) has one under *Fanart - Cart - Front*.
2. Save it as a **PNG** on the SummerCart64's card: cartridges in **`/menu/labels`**, disks in **`/menu/dd-labels`**. The file name doesn't matter, but naming it after the game (for example `Smash Remix.png`) sorts it alphabetically among the other labels in Choose Label, so it's easy to find. If the download is a JPEG, save it as PNG in any photo app first.

A picture of the whole cart or disk is fine: the menu cuts the label out by itself. So is a picture of the label alone, on a transparent or plain background.

Restart the menu so it sees the new pictures.

### 8. Give each game its label

* **Picture named exactly like the game's file** (for example `Smash Remix 2.0.png` for `Smash Remix 2.0.z64`): it's used straight away, nothing to do.
* **Otherwise**, on the game press **C▶ → Customization → Choose Label** (on a disk: **C▶ → Options → Choose Label**). Your pictures are listed by file name among the other labels: C◀ / C▶ jumps by letter, A picks.

The first time a page of new pictures shows, each takes a second or two to prepare. After that it's instant.

### 9. Create an Analogue 3D entry for each of these games

This step is what gives a hack, homebrew game or disk its own display and hardware settings and its own Memories on the Analogue 3D. Without it, the game borrows the SummerCart64's settings.

On the game press **C▶ → Analogue 3D → Create Analogue 3D Entry** (A). The menu writes the entry to `/a3d/Library` on the SummerCart64's card, with the title, players, developers, publishers, release year and cart colour filled in.

Games the Analogue 3D already recognises (anything that had a label in step 3) don't need this.

**64DD disks:** this works through **Signature Boot**, which is on for every disk by default. Just before a disk boots on its own, the menu gives it a small cartridge header carrying its signature, so the Analogue 3D sees it as a game of its own instead of as the SummerCart64. Leave it on, in **C▶ → Analogue 3D → Signature Boot**, for any disk you make an entry for. Expansion disks played with their cartridge (such as F-Zero X Expansion Kit) use the cartridge's own entry instead.

### 10. Send everything to the Analogue 3D

1. **Settings → Menu Settings → General → Export Chosen Labels** (A). This writes a `labels.db` with your chosen labels into `/a3d/Library`.
2. Back up the Analogue 3D's own `/Library/N64/Images/labels.db` to your PC.
3. Copy the **`Library`** folder from `/a3d` on the SummerCart64's card to the root of the **Analogue 3D's** card, merging folders and replacing `labels.db` when asked.

Now boot any of these games from the SummerCart64 menu as normal. Each one shows up in the Analogue 3D's own Library with its label, and keeps its own display and hardware settings and Memories. Change them on the Analogue 3D like any other game, and they're remembered.

**Adding more later:** add pictures (step 7), choose labels (step 8), create entries for new games (step 9), then export and copy again (step 10). Merging is safe: games you've already set up keep their settings.

**Something not right?** See [Troubleshooting](#troubleshooting). A game showing a black screen after its entry was copied usually means the entry came from 1.5 or 1.5.1: turn on **Virtual Expansion Pak** in that game's Hardware settings on the Analogue 3D.
---

# Part 2: Using the menu

## Controls

### Library, History and Favorites

| Button | Action |
|---|---|
| **L / R** | Switch tab: Library, History, Favorites, Settings |
| **D-pad / stick left and right** | Move along the cartridge row |
| **A** | Open a folder, or **play** the selected game straight away with its saved settings |
| **B** | Back up one folder |
| **C▶** | **Configure** the selected game (see below) |
| **D-pad up** | Open the **A–Z jump bar** inside a folder. Left and right pick a letter, A jumps, B or down closes it. Names starting with a number or symbol are under **#**. |
| **Start** | Settings |
| **C▲** (History, Favorites) | Remove the selected entry (the game stays) |
| **C▲** (Library, while a 64DD Game Pak is set) | Clear the Game Pak |

History shows the 8 games played most recently. Favorites shows up to 8 games.

### Configure (C▶ on a game)

| Button | Action |
|---|---|
| **Up / down** | Move between categories, then between rows |
| **A / right** | Enter a category, or change, toggle or open a row |
| **Left / right** | Cycle a choice (CIC, save type, TV type) |
| **B** | Back |

Configure has these categories:
- **Hardware:** CIC, save type, TV type, Clear RAM, and **Use as 64DD Game Pak** on expandable cartridges
- **Cheats:** Use Cheats, the Datel code editor, and Show Cheat Files (applies to all games)
- **Customization:** Choose Label, **Cart Colour** (Original or any colour), Favorite, Reset Label, and **Delete Game** (press A twice to confirm; removes the game file and its History/Favorites entries; saves are kept)
- **Analogue 3D:** the game's **Signature** and **Create Analogue 3D Entry**
- **ROM Info:** details from the ROM header

Settings are saved per game and used every time you press A to play.

### Choose Label

![Choose Label, A–Z by name](examples/07-choose-label-a-z.png)

| Button | Action |
|---|---|
| D-pad | Move label by label |
| **L / R** | Previous / next page (14 labels) |
| **C◀ / C▶** | Previous / next letter (among named labels), or 10 pages among the unnamed ones |
| **A** | Use the selected label |
| **Z** | Clear your choice and go back to the game's own label |
| **B** | Back |

---

## Screens

![Menu Settings](examples/09-menu-settings-general.png)

| Tab / screen | What's there |
|---|---|
| **Library** | Folder row, then that folder's cartridge row. The selected cart shows its title, then PLAYER COUNT, ACCESSORIES, REGION, DEVELOPERS, PUBLISHERS and RELEASE, as on 3DOS (see [Game info](#game-info)). |
| **History** | The 8 games played most recently, as a cartridge row. C▲ removes one. |
| **Favorites** | Up to 8 favourite games. Add one with C▶ → Customization → Favorite. |
| **Settings** | Menu Settings, Date & Time, Controller Pak, Flashcart Information, N64 Information, About |
| **Menu Settings** | Two categories. **General:** Folder Order, Start In, Show Hidden Folders, Name Labels from My Games, Show System Files, Show Saves, Show Text Files, Use Saves Folder, Fast Reboot ROM, PAL60, 32-bit Colour, Export Chosen Labels, Sound Effects, Background Music, Reset. **Inputs:** every button and what it does. |

Long titles and values scroll sideways automatically.

**Folders:** folders at the root of the card make up the folder row. Folders in Folder Order come first, then the rest A to Z; ROMs at the root of the card come last. Each folder cart shows the first two letters of its name (US, EU, JP…), and `US`/`EU`/`JP` and their variants show as United States, Europe and Japan. A folder with **DD**, **64DD** or **N64DD** as a separate word in its name gets the 64DD disk shape. On the folder row, **C▶** can hide or unhide a folder, or open it at start-up.

**Other files in the Library:**
- **Show Saves** shows the saves folder on the folder row and save files beside games, with the game's label; A shows their details.
- **Show Cheat Files** (in a game's C▶ → Cheats, but it applies to every folder) shows cheat files (`.datel`, `.cht`, `.cheats`, `.gameshark`) in the folder they're stored in, at the **end of that folder's cart row**, after the games. The Datel code editor saves a game's codes next to its ROM with the same name, so `US/Super Mario 64.z64` gets `US/Super Mario 64.datel` (plus a `.datel.txt` copy to read on a PC). On a cheat file, A shows its details and C▶ offers Delete. **To see or edit the codes themselves**, go to the game: **C▶ → Cheats → Datel code editor** (Use Cheats is there too). Off by default, so the cart row shows only games.
- **Show Text Files** shows `.txt`, `.ini` and `.yml` files; A opens them in the text viewer.

**Deleting:** C▶ on a file inside a folder offers **Delete selected entry…**, which asks you to confirm first. Folders on the folder row can't be deleted from the menu.

**Controller Pak:** up/down (or left/right) pick the controller. With a Pak in, A backs up the whole Pak, Z backs up one note and R opens options (delete a note, format, restore info). Backups go to `cpak_saves` (`.mpk`) and `cpak_saves/notes` (`.mpkn`); turn on Show Hidden Folders to open that folder, then A on a backup to restore it.

**Pop-ups and the error screen:** option lists and messages appear as a dark rounded panel with button prompts along the bottom. When a ROM won't load, a text file is unreadable, or a 64DD disk image is broken, **C▲ Delete File** (press twice) removes the file.

**Loading screens:** when a game loads, the screen shows its cartridge and label, the title, and a thin progress bar. Everything else that takes time uses the same bar with a short message.

Along the bottom of every Library-style screen, as on 3DOS: **controller dots** (white when a controller is plugged into that port), **button hints**, and a **clock** from the SummerCart64's real-time clock (set it in Settings → Date & Time).

---

## Labels

### Where labels come from

For each game the menu shows, in this order:

1. the label you picked with **Choose Label**;
2. a **label picture** in `/menu/labels` or `/menu/dd-labels` named like the game's file (below);
3. the game's label in **`labels.db`**, the Analogue 3D's own label database, matched by the game's signature (a checksum of its first 8 KB, the same method the Analogue 3D uses);
4. otherwise a blank grey cartridge, or a plain grey window on a disk.

Copy `labels.db` from the Analogue 3D's card (`/Library/N64/Images/labels.db`) to the SummerCart64's card as `/menu/labels.db`. It is **not included** in this release, because the label artwork belongs to its publishers.

**Cart colours:** each game's cart starts in its original release colour (for example gold Majora's Mask, yellow Donkey Kong 64). Change it with C▶ → Customization → **Cart Colour**.

### Choose Label and the A–Z list

labels.db has no game names, only a signature and a picture per label. **Settings → Menu Settings → General → Name Labels from My Games** reads the games on your card once and names each label after its game, in `/menu/label_names.txt`. Choose Label then lists named labels A–Z (a leading "The" ignored), with the selected label's name under the heading. Unnamed labels follow at the end. Run it again after adding games; names you added to the file by hand are kept.

A game that already has a label opens Choose Label on it. Same game, other region (for example a US label for a PAL copy): it sits next to its name in the A–Z list.

### Label pictures

![Label pictures among the labels in Choose Label](examples/08-choose-label-pictures.png)

Games labels.db doesn't have (ROM hacks, homebrew, 64DD disks) can take their label from a picture:

- Save a **PNG** on the SummerCart64's card: cartridges in **`/menu/labels`**, disks in **`/menu/dd-labels`**. A [LaunchBox Games Database](https://gamesdb.launchbox-app.com) *Cart - Front* picture or [64DD disk scan](https://gamesdb.launchbox-app.com/platforms/games/194-nintendo-64dd) is ideal. JPEGs aren't read: save them as PNG in any photo app.
- The picture can be the whole cart, the whole disk, or the label on its own, on a transparent or plain background. The menu works out which from its shape and cuts the label out itself.
- **Any file name works:** every picture is listed in Choose Label under its file name. Naming it after the game (for example `Smash Remix.png`) sorts it among the other labels.
- A picture named **exactly like the game's file** (`Smash Remix 2.0.png` for `Smash Remix 2.0.z64`), or after its signature (`18F47B7F.png`), is used for that game automatically.
- Each picture is prepared once (a second or two) and kept in a `.slots` folder beside it; after that it's instant. Pictures added while the menu is running are seen after a restart.

### Export Chosen Labels (labels for the Analogue 3D's own Library)

**Settings → Menu Settings → General → Export Chosen Labels** writes `/a3d/Library/N64/Images/labels.db`: a full copy of your labels.db, plus each label you chose (or a picture matched by name) stored under its game's signature at the Analogue 3D's own resolution. Disks get their label letterboxed, as the menu shows it. Your `/menu/labels.db` isn't changed.

Copy `/a3d/Library` to the Analogue 3D's card (replace `labels.db` when asked). The export is built from the SummerCart64's copy, so **back up the Analogue 3D's own labels.db first** if you've ever edited it separately.

---

## Analogue 3D entries

The Analogue 3D keeps each game's settings and Memories in a folder on its SD card, `/Library/N64/Games/<title> <signature>/`. It makes these itself for games it recognises, but not for ROM hacks, homebrew or 64DD disks, which would otherwise borrow the SummerCart64's settings (Stretch, Fill, Clean).

**C▶ → Analogue 3D → Create Analogue 3D Entry** makes that folder for you, in `/a3d/Library` on the SummerCart64's card:

- `library.json`: title, players, accessories, region, cart colour, and developers, publishers and release year from gameinfo.db.
- `settings.json`: display and hardware settings, with the **Virtual Expansion Pak** on (hacks such as Mario Kart 64 Amped Up need it). Your own template in `/a3d/template/settings.json` is used if it's there.

Copy `/a3d/Library` to the root of the Analogue 3D's card, merging folders. Boot the game from the SummerCart64 menu: it appears in the Analogue 3D's Library, with its own settings (change them on the Analogue 3D and they're remembered) and Memories.

An entry is made once per game. A new version of a hack has a new signature, so it needs its own entry (Smash Remix 2.0 and 3.0 each need one). Without a template, each game first boots in Clean mode at 4:3.

**64DD disks** need **Signature Boot**, which is on for every disk by default (C▶ → Analogue 3D → Signature Boot). Just before a disk boots on its own, the menu puts a small cartridge header carrying the disk's signature into the cartridge space, so the Analogue 3D sees it as a game of its own. A disk's signature is the same for everyone. Expansion disks played with their cartridge use the cartridge's own entry.

---

## 64DD disks

![64DD disks with their labels](examples/03-64dd-disks.png)

| Button | Action |
|---|---|
| **A** on a disk | Boot it in one press. The disk decides how (below). |
| **C▶** on a disk | **Disk Options**. **Options**: Play Disk, Play with Game Pak, Favorite, **Choose Label**, **Reset Label**, **Delete Disk** (A twice; keeps the save and the Game Pak). **Analogue 3D**: Signature Boot and Create Analogue 3D Entry. **Disk Info**: disk details including its **Signature**, Game Pak and swap disks. |

- **Stand-alone disks** (Mario Artist, SimCity 64, Doshin the Giant…) boot on their own.
- **Expansion disks** (F-Zero X Expansion Kit, Dezaemon 3D…) boot with their cartridge, the **Game Pak**. The menu **finds the matching cartridge on your card** (same game and region) and boots the pair in one press; found Game Paks are remembered in `/menu/gamepaks.txt`. To use a particular cartridge, set it with **C▶ → Hardware → Use as 64DD Game Pak** on it (C▲ in the Library clears it). With no matching cartridge on the card, the menu says what's needed, for example *Needs F-Zero X (CFZJ), Japan region, as Game Pak*.
- ROM + disk pairs in History or Favorites boot together in one press.
- 64DD games need the 64DD IPL files in `/menu/64ddipl` (see N64FlashcartMenu's 64DD guide).
- RESET after a 64DD game goes straight back to the menu.

Disk labels: see [Label pictures](#label-pictures), and `DD-LABELS.md` for the full guide with templates. Signatures of the released disks:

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

---

## Game info

The info under the selected cart, and the details in Analogue 3D entries, come from **`/menu/gameinfo.db`** (included in `install/menu/`): about 850 game codes, for cartridges in every region and the released 64DD disks. Unknown values show a dash; an unknown player count shows 1 PLAYER. To correct or add games, see [Your own game info and label names](#your-own-game-info-and-label-names).

---

# Part 3: Advanced

## 32-bit colour

**Settings → Menu Settings → 32-bit Colour (Experimental)** draws the menu with full colour depth: smoother colour on labels and carts, no banding. It's off by default and needs an Expansion Pak (the Analogue 3D has one built in).

- Turning it on switches straight away. The note under the switch asks **A to keep, B to undo**, and it undoes itself after 10 seconds if you do nothing.
- With it on, the menu starts on a black screen with the **SC⁶⁴** mark for about 6 seconds, in 16-bit, then switches to 32-bit. The Analogue 3D's Force Progressive can't take on a 32-bit picture in the first seconds after a cartridge starts, so the menu waits.
- **Hold L** on that screen to start in 16-bit and turn the setting off. Use this if the picture ever doesn't come back.
- Games are not affected: they set their own colour depth.

## Settings files

All are on the SummerCart64's SD card. The text ones are safe to edit on a PC.

| File | Purpose |
|---|---|
| `/menu/library.ini` | Folder order and hidden folders (below) |
| `/menu/labels.db` | Label art, copied from your Analogue 3D |
| `/menu/labels/`, `/menu/dd-labels/` | Your label pictures (PNG), and their prepared copies in `.slots` (safe to delete) |
| `/menu/label_overrides.ini` | Labels you picked, cart colours you chose, and disks with Signature Boot turned off |
| `/menu/a3d_labels.txt` | Each game's chosen label, for Export Chosen Labels |
| `/menu/label_names.txt` | Label names for Choose Label's A–Z list |
| `/menu/gameinfo.db`, `/menu/gameinfo-local.db` | Game info, and your own corrections |
| `/menu/gamepaks.txt` | 64DD Game Paks found on the card (safe to delete) |
| `/menu/label_ids.bin` | Saved signatures of your ROMs, for faster labels (safe to delete) |
| `/a3d/` | Analogue 3D entries and the exported labels.db, to copy to the Analogue 3D's card; `/a3d/template/settings.json` is your optional template |
| `/menu/config.ini` and the per-game `.ini` files | Stock N64FlashcartMenu settings, unchanged |

`library.ini`:

```ini
[library]
; Folder order on the Library screen (folders not listed follow A to Z)
order = US, EU, JP, N64 DD, Hacks

; Folders to hide from the Library (comma-separated)
hide = cpak_saves
```

## Your own game info and label names

- **`/menu/gameinfo-local.db`**: your own lines for game info, in the same format as `gameinfo.db`: a tab-separated line per game code (or signature) with developers, publishers, release date (`YYYY-MM-DD` or `YYYY`), players and genre. Several names are separated by `;`. It's read after `gameinfo.db` and wins, and an update never overwrites it. A line under a ROM hack's signature gives that hack its own details. Lookup order: the game's signature, then its game code, then the same game in another region (without that region's release date).
- **`/menu/label_names.txt`**: one `SIGNATURE<tab>Title` line per label. Lines you add by hand name a label for the A–Z list and are kept when Name Labels from My Games runs again.

## Editing labels.db yourself

If you'd rather put labels straight into labels.db (for example to share them), the community [labels.db editor](https://enoznal.com/3d/labels.html) adds or replaces labels under a signature, and `extras/tools/disk_labels.py` (Python 3 with Pillow) turns a disk scan into a letterboxed labels.db image or writes it straight into a copy of labels.db. See `DD-LABELS.md`. Copy the result to `/menu/labels.db` and to the Analogue 3D's card.

## Updating and going back to the stock menu

- **Update:** replace `sc64menu.n64` on the card with the newer one, and `gameinfo.db` in `/menu`. Your settings, pictures and choices stay.
- **Go back to the stock menu:** copy your `sc64menu-stock.n64` backup back to the card root and rename it to `sc64menu.n64`. If you have no backup, use the official `sc64menu.n64` from the [N64FlashcartMenu releases](https://github.com/Polprzewodnikowy/N64FlashcartMenu/releases). The stock menu ignores this menu's files, so you can leave them.

## Troubleshooting

| Problem | Fix |
|---|---|
| Blue **CPU Assertion** screen | Take a photo and note the game and screen you were on. Report it with the version from Settings → About. |
| Every cart is blank grey | `labels.db` is missing or in the wrong place. It must be at `/menu/labels.db`. |
| Some carts are blank grey | That ROM dump isn't in `labels.db` (often PAL, Japanese or revised versions). Use Choose Label, or add a [label picture](#label-pictures). |
| A label picture doesn't show | It must be a PNG in `/menu/labels` or `/menu/dd-labels`. Restart the menu after adding pictures. To use it without renaming, pick it in Choose Label. |
| A ROM hack boots to a black screen once its Analogue 3D entry is copied | The entry was made by 1.5 or 1.5.1, which turned the Virtual Expansion Pak off. On the Analogue 3D, open the game's settings → Hardware → turn **Virtual Expansion Pak** on (or set `"virtual_expansion_pak": true` in its `settings.json`). |
| A disk shows as SummerCart64 on the Analogue 3D | Create its Analogue 3D entry and copy `/a3d/Library` over; check Signature Boot is on (C▶ → Analogue 3D). |
| Black screen after turning on 32-bit Colour, or at start-up | Power off and on, and hold **L** on the start-up screen: the menu starts in 16-bit and the setting is turned off. |
| Info under a cart shows dashes | `gameinfo.db` is missing from `/menu`, or the game isn't in it: add a line to `/menu/gameinfo-local.db`. |
| Menu looks squashed, narrow or has borders | Set the SummerCart64 to Stretch, Fill and Clean on the Analogue 3D. |
| A folder is missing | It may be hidden: turn on Menu Settings → Show Hidden Folders, then C▶ → Unhide this folder. |
| "Directory is too large" | Use an Expansion Pak, or split the folder. |

## Known limitations

- The N64 outputs at most 640 pixels across. The Analogue 3D stretches this to 16:9, so text uses fonts narrowed to compensate and snapped to the pixel grid; body text is still slightly soft. Labels and carts are pre-shaped.
- Labels are drawn at 56×86 pixels, so fine label detail is limited by the N64's resolution.
- Label pictures must be PNG. A photo taken at an angle won't cut out as cleanly as a straight-on scan.
- 32-bit Colour adds about 6 seconds to start-up.
- Text uses basic Latin characters only. Accented and Japanese characters show as spaces.
- Cart colours have no Japanese data, so Japanese carts are grey.
- The image viewer, music player and emulator loading screens still use the stock layout.
- The menu also runs on a regular N64, but it's drawn for a 16:9 screen, so it looks squashed on a 4:3 TV. Without an Expansion Pak, large label pictures can't be prepared.

## What's in this folder

| Folder / file | Contents |
|---|---|
| `QUICK-START.md` | The ten setup steps on their own |
| `CHANGES-1.6.1.md` | What's new since 1.5.1 |
| `DD-LABELS.md` | Guide: 64DD disk labels, with templates in `extras/dd-labels/` |
| `CHANGES-1.5.1.md`, `CHANGES-1.5.md`, `CHANGES-1.4.md` | Earlier changes |
| `install/` | `sc64menu.n64`, `menu/library.ini` and `menu/gameinfo.db`: everything that goes on the SD card |
| `source/` | Complete source (patch and git bundle) and how to use it |
| `licences/` | AGPL-3.0 (menu), and OFL 1.1 for the Analogue OS and VT323 fonts |
| `examples/` | Screenshots of the menu on an Analogue 3D (1.6.1) |
| `extras/` | Disk label script and templates, font and sprite tools, pixel test ROM and development mockups |

## Building from source

The menu is an N64FlashcartMenu v0.3.5 fork. Source is provided as a patch against the `V0.3.5` tag (`source/sc64-library-source.patch`, with the full history in `source/sc64-library.bundle`) or from the project page, [JGSPL-dev/sc64-A3D-library-menu](https://github.com/JGSPL-dev/sc64-A3D-library-menu).

```bash
git clone --recurse-submodules https://github.com/Polprzewodnikowy/N64FlashcartMenu.git
cd N64FlashcartMenu
git checkout V0.3.5
git submodule update --init --recursive
git apply --binary /path/to/source/sc64-library-source.patch

# Toolchain: libdragon preview (see N64FlashcartMenu's README, or use its devcontainer/Docker image)
export N64_INST=/path/to/libdragon-toolchain
make MENU_VERSION='"0.3.5-library-1.6.1"'
# Output: output/sc64menu.n64
```

Useful files:
- `src/menu/ui_components/library_ui.c`: all 3DOS-style drawing
- `src/menu/views/browser.c`: the Library
- `src/menu/views/library_*.c` and `label_picker.c`: Configure, Settings and Choose Label
- `src/menu/labels_db.c`, `label_names.c`, `dd_labels.c`: labels.db, label names and label pictures
- `src/menu/gameinfo.c`, `dd_signature.c`, `dd_gamepak.c`: game info, 64DD signatures and Game Pak finding
- `tools/`: sprite baking, font snapping and the disk label script

## Credits and licences

- **N64FlashcartMenu** by Robin Jones (NetworkFusion), Mateusz Faderewski (Polprzewodnikowy) and contributors, licensed under **AGPL-3.0**. This menu is a modified version and is also **AGPL-3.0**. Anyone you give `sc64menu.n64` to is entitled to its source code (see `source/SOURCE.md`).
- **libdragon**: Unlicense / public domain. **libspng**: BSD 2-Clause.
- **Analogue OS font** by AbFarid, a community recreation: SIL Open Font License 1.1 (`AnalogueOS-OFL.md`). The menu also ships narrowed and pixel-edited versions made from it.
- **VT323** by Peter Hull: SIL Open Font License 1.1 (`VT323-OFL.txt`). The menu also ships a 75%-width version.
- **Game info** in `gameinfo.db`: compiled from [Nintendo64EVER](https://www.nintendo64ever.com) and community N64 release lists; game codes checked against the No-Intro list in [libretro-database](https://github.com/libretro/libretro-database).
- **Label pictures:** suggested source, the [LaunchBox Games Database](https://gamesdb.launchbox-app.com). No pictures are included.
- **3DOS layout:** inspired by the Analogue 3D's menu. Analogue and Analogue 3D are trademarks of Analogue Inc.; Nintendo 64 is a trademark of Nintendo. No Analogue or Nintendo artwork is included.
