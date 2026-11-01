# SC64 A3D Library Menu: Quick Start

Ten steps to swap your SummerCart64's stock menu for a 3DOS-style menu. ROM hacks, homebrew and 64DD disks get their own labels, their own Analogue 3D display and hardware settings, and their own Memories.

**This guide presumes your SummerCart64 is already set up, with your N64 and 64DD games on its SD card.** If it isn't, follow the instructions on the [SummerCart64 project page](https://github.com/Polprzewodnikowy/SummerCart64) first, then come back here to change the stock menu.

**You need:** a SummerCart64 (firmware 2.17 or newer), an Analogue 3D, both SD cards, and a PC or Mac to copy files. The full instructions are in `README.md`.

---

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

---

**Adding more later:** add pictures (step 7), choose labels (step 8), create entries for new games (step 9), then export and copy again (step 10). Merging is safe: games you've already set up keep their settings.

**Something not right?** See *Troubleshooting* in `README.md`. A game showing a black screen after its entry was copied usually means the entry came from 1.5 or 1.5.1: turn on **Virtual Expansion Pak** in that game's Hardware settings on the Analogue 3D.
