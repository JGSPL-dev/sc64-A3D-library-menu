# SC64 A3D Library Menu 1.6.1

A 3DOS-style menu for the SummerCart64, designed for the Analogue 3D. Unofficial fan project built with CLAUDE, not affiliated with Analogue, Nintendo or the SummerCart64 / N64FlashcartMenu developers.

## What's new since 1.5.1

**New: a 10-step quick start.** `QUICK-START.md`, and Part 1 of the README, take you from the stock menu to every hack, homebrew game and 64DD disk having its own label, Analogue 3D settings and Memories.

**Labels for any game, from pictures**

* **Label pictures:** save a game's *Cart - Front* picture or disk scan (for example from the LaunchBox Games Database) as a PNG in **`/menu/labels`** (cartridges) or **`/menu/dd-labels`** (disks). The menu works out whether it's a cart, a disk or just the label, and cuts the label out by itself, on a transparent or plain background.
* **No renaming needed:** every picture is listed in **Choose Label** under its file name. A picture named exactly like a game's file is used for that game automatically.
* **Choose Label A–Z:** **Settings → Menu Settings → Name Labels from My Games** names each label in labels.db after your games, so Choose Label lists them A–Z, with C◀ / C▶ jumping by letter and the selected label's name shown.
* **Export Chosen Labels** (Menu Settings): writes a labels.db for the Analogue 3D with every label you chose, at its full resolution, under each game's signature (disks letterboxed). Copy `/a3d/Library` across and the Analogue 3D's own Library shows them.
* **Disk labels:** a bigger disk with a label-shaped window; **Choose Label** and **Reset Label** for disks.

**Analogue 3D entries**

* **Fix: ROM hacks that need the Expansion Pak booted to a black screen once they had an Analogue 3D entry** (for example Mario Kart 64 Amped Up). Entries made by 1.5 and 1.5.1 turned the Analogue 3D's **Virtual Expansion Pak** off. New entries turn it on (for disks too). **For an entry you already copied:** on the Analogue 3D, open the game's settings → Hardware → turn **Virtual Expansion Pak** on, or change `"virtual_expansion_pak": false` to `true` in its `settings.json`.
* **Create Analogue 3D Entry** fills `library.json` with players, developers, publishers and release year from the new game info, for games and 64DD disks.
* A disk's signature is now the same for everyone, so labels and entries can be shared by signature.

**Game info as on 3DOS**

* Under the selected cart: **PLAYER COUNT, ACCESSORIES, REGION**, then **DEVELOPERS, PUBLISHERS, RELEASE**, in capitals. Unknown values show a dash; an unknown player count shows 1 PLAYER.
* From **`/menu/gameinfo.db`**, now included: about 850 game codes (cartridges in every region, and the released 64DD disks). Your own corrections go in `/menu/gameinfo-local.db`.

**64DD**

* **Game Pak found automatically:** an expansion disk (F-Zero X Expansion Kit, Dezaemon 3D…) finds its matching cartridge on your card and boots with it in one press. Use as 64DD Game Pak still wins when it matches.
* **Fixed: RESET after a 64DD game** now returns to the menu on the first press (it used to give a blank screen first).
* Info under the selected disk, and a **Signature** row in Disk Info.

**32-bit Colour (Experimental)**

* In **Settings → Menu Settings**, off by default (needs the Expansion Pak; the Analogue 3D has one built in). Smoother colour on labels and carts.
* Switches straight away, then asks **A Keep / B Undo** and undoes itself after 10 seconds.
* With it on, the menu starts on a black start-up screen (the **SC⁶⁴** mark, about 6 seconds) in 16-bit, then switches to 32-bit: the Analogue 3D's Force Progressive can't take on a 32-bit picture in the first seconds after a cartridge starts. **Hold L** there to start in 16-bit and turn it off.

**Faster and sharper**

* Labels load in about half the time, and each game's signature is saved so ROMs aren't re-read.
* Smoother scrolling (the background is drawn once per frame).
* Fonts snapped to the pixel grid; section headers drawn pixel by pixel, without blur.
* Pixel-art buttons for L, R, Z, C◀▶ and the D-pad, and every message box in the 3DOS style with button prompts.

**Other**

* **History:** C▲ Remove.
* **Menu Settings:** **General** and **Inputs** categories; Inputs lists every button.
* **Error screen:** C▲ Delete File for ROMs that won't load, unreadable text files and broken disk images (press twice).
* **Cart colours:** NFL Quarterback Club 2001 red in North America.

**Known issues**

* 32-bit Colour adds about 6 seconds to start-up.
* Label pictures must be PNG (save JPEGs as PNG first).
