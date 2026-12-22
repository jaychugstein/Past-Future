# Past Future

![Past Future](images/banner.png)

A birthday reader for one or two. Tell the Oracle your birthday and he reads your life back to you. Or bring a friend,
a date or your other half, enter both birthdays and find out how compatible you really are.

Made to be passed around: at the bar, on a date, at a party. No Arduboy know-how needed, the Oracle tells you what to press.

By **Jay Chugstein** (jaychugstein) · MIT License · Made for the **Arduboy FX and FX-C** (it uses the FX flash chip).

## Get it

- **In your browser:** [play it now](https://jaychugstein.github.io/Past-Future/) (works on phones too)
- **On your Arduboy, the easy way:** [open this page and click once](https://jaychugstein.github.io/Arduboy-Collection/). It puts all 15 of my games on an FX or FX-C, this one included, and replaces what's on there now
- **Just this game, on an Arduboy FX-C** (USB-C socket): [download PastFuture-FX-C.arduboy](https://github.com/jaychugstein/Past-Future/raw/main/release/PastFuture-FX-C.arduboy)
- **Just this game, on an Arduboy FX** (micro USB socket): get PastFuture.arduboy from [Releases](https://github.com/jaychugstein/Past-Future/releases/latest)
- To put a download on, open the [Arduboy Web Flasher](https://bateske.github.io/ArduboyWebFlasher/) in Chrome or Edge and pick the file
- **On your POOM:** [install it from this page](https://jaychugstein.github.io/POOM-Apps/#arduboy)
- **All 15 of my games together:** [The Jay Chugstein Collection](https://github.com/jaychugstein/Arduboy-Collection)

![](images/screenshot1.png) ![](images/screenshot2.png)
![](images/screenshot3.png) ![](images/screenshot4.png)
![](images/screenshot5.png) ![](images/screenshot6.png)
![](images/screenshot7.png) ![](images/screenshot8.png)

## ME: your reading

Enter today's date (once: it's remembered) and the day you were born (1946 to 2026). The Oracle reveals:

- the day of the week you were born, and its line from the old "Monday's child" rhyme
- how many years and days you've been alive, about how many times your heart has beaten, and how many full moons you've seen
- how long until your next birthday
- how rare your birthday is (out of 366 days, from U.S. birth records) and what else falls on it: a world day,
  a national holiday somewhere in the world, or someone famous who shares it
- your star sign, its constellation, element and ruling planet, the signs you get along with and the one to watch out for
- your Chinese zodiac animal and element, and the animals that are your truest friends
- your birthstone, birth flower and where your month got its name
- your life path number and what it says about you
- your lucky number and lucky day
- your generation, and a few things that happened the year you were born (picked at random, so it changes)

It ends on a card with all of it on one screen.

## US: your compatibility

Enter two birthdays. The Oracle compares the two of you four ways and explains each one: your **star signs**, your **Chinese zodiac**
animals, your **elements** and your **life paths**. Each gets a verdict: **GREAT**, **GOOD**, **OK** or **POOR**.
They're based on real beliefs: trines and squares in astrology, the allies, harmonies, clashes and harms of the Chinese zodiac,
the creation and control cycles of the five elements, and the life path groups of numerology. Bad matches are told straight.

Then he tells you who's older and who has the rarer birthday, and builds up to the big reveal: your compatibility out of 100,
filling up a thermometer. He gives his verdict on the two of you, then a card with everything on it.

## Controls

B (the outer button) is the main button.

| Button | What it does |
|---|---|
| Left / Right | Pick ME or US (title screen) · pick the day, month or year |
| Up / Down | Change the day, month or year · sound on or off (the Oracle's first page) |
| B | Start · next page · done |
| A | Go back and fix a birthday |

## Install

Load `release/PastFuture.arduboy` (FX) or `release/PastFuture-FX-C.arduboy` (FX-C) with any FX-aware uploader or cart builder (for example the Arduboy Cart Builder,
the Arduboy Web Flasher or the Arduboy-Python-Utilities). Or use the separate files, which are for the FX: `release/PastFuture.hex`,
`release/PastFuture-fxdata.bin` (the FX data) and `release/PastFuture-fxsave.bin` (the save area, for today's date).

## Building from source

The sketch is in `PastFuture/` and needs the **Arduboy2**, **ArduboyFX** and **ArduboyTones** libraries.

* **Arduino IDE:** open `PastFuture/PastFuture.ino`, pick an Arduboy FX board, compile, then upload
  `PastFuture/fxdata/fxdata.bin` as the FX development data.
* **Command line:** `./build.sh` (set the library paths at the top) → `build/PastFuture.hex`.

Everything the Oracle says and every picture comes from Python scripts in `art/`:

```
cd art
python3 pages.py      # every page he can say, wrapped to fit, and all the pictures -> PastFuture/fxdata/ and fxdata.h
python3 make_art.py   # the Oracle, his fonts and the small pictures -> PastFuture/art.h
```

`art/facts.py` holds the facts (signs, animals, life paths, generations and the years), `art/special.py` the special
days for every date of the year (national days from `natdays_raw.txt`), and `rank_raw.txt` how common each birthday is.
`art/oracle.py` draws the Oracle, `art/visions.py`, `art/gems.py` and `art/stars.py` the pictures beside him,
`art/titlecyber.py` and `art/meus.py` the title screen, and `art/speechfont.py` and `art/fonts.py` the lettering.

## Browser version

`docs/` is a small web page that runs the real game files in the
[Ardens](https://github.com/tiberiusbrown/Ardens) emulator (MIT, by Peter Brown). It's served by GitHub
Pages from the `docs` folder.

## Credits

Made by Jay Chugstein (jaychugstein). I didn't make the parts below. These people did, and I'm grateful to every one of them.

| What | Who | Licence |
| --- | --- | --- |
| [Arduboy2](https://github.com/MLXXXp/Arduboy2) | Scott Allen, from the [Arduboy library](https://github.com/Arduboy/Arduboy) by Kevin Bates and others | BSD-3-Clause |
| [ArduboyFX](https://github.com/MrBlinky/ArduboyFX) | Mr.Blinky | CC0 |
| [ArduboyTones](https://github.com/MLXXXp/ArduboyTones) | Scott Allen | MIT |
| [Arduino AVR core](https://github.com/arduino/ArduinoCore-avr) | Arduino and its contributors | LGPL-2.1 |
| [Ardens](https://github.com/tiberiusbrown/Ardens), the emulator that runs the browser version | Peter Brown | [MIT](docs/ARDENS_LICENSE.txt) |
| [Poppins](https://github.com/itfoundry/Poppins) lettering | Indian Type Foundry | SIL Open Font License |
| TeX Gyre Termes lettering | GUST e-foundry | GUST Font License |
| [Noto](https://github.com/notofonts), in some pictures | Google, with Adobe for the CJK fonts | SIL Open Font License |
| [GNU FreeFont](https://www.gnu.org/software/freefont/), in some pictures | The GNU FreeFont team | GPL, with the font exception |

The [Arduboy](https://www.arduboy.com) was created by Kevin Bates. This is a fan-made game. It isn't made, approved or supported by Arduboy.

## License

MIT. See [LICENSE](LICENSE).
