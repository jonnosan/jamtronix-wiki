# Novation Bass Station: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | BassStation Rack user guide | MIDI chart 1.0, 1 April 1995 | [Novation's legacy downloads](https://downloads.novationmusic.com/novation/synthesisers-legacy/bass-station-rack) ([the PDF](https://fael-downloads-prod.focusrite.com/customer/prod/downloads/BassStation%20Rack%20User%20Guide%20-%20EN.pdf)) | MIDI, panel, specifications |
| D2 | Super Bass Station user guide | MIDI chart 1.0, 14 March 1997 | [the PDF on Novation's site](https://fael-downloads-prod.focusrite.com/customer/prod/downloads/Super%20Bass%20Station%20User%20Guide.pdf) | MIDI, power-on keys, specifications |
| D3 | BassStation keyboard owner's manual | © 1994 | [polynominal.com](https://www.polynominal.com/novation-bass-station-keyboard/novation-bass-station-manual.pdf) | MIDI, memories, connections |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

An owner's dump of each, from a public archive. The hashes match the sets in [MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/basssta.cpp)'s driver.

| ID | Build | Size | CRC32 | SHA-1 | SHA-256 |
|---|---|---|---|---|---|
| R1 | Rack v1.5 | 32,768 bytes | `a8bc9721` | `2c2dc3bee0fabf1e77d02cdf3e53885f2c5b913e` | `fd53abdf1deca220011bce0cc6c84b8ddd58e62e3d62bbce3753a34648d73722` |
| R2 | Super v1.9 (hashed, not studied) | 65,536 bytes | `045bf9e3` | `69155026c2497a4731162cadb6b441e00902d3f6` | `ef93fe08d01ed6843c70c10319dd2f5d28fdf085904d40ad26cc5c9f3e9d2523` |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | a recursive-descent disassembler on [MAME](https://github.com/mamedev/mame)'s [MN1880 decoder](https://github.com/mamedev/mame/blob/master/src/devices/cpu/mn1880/mn1880d.cpp) | the v1.5 listing: 83 % of the ROM reached as code |
| T2 | [Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)'s Bass Station Rack core | running v1.5: dumps, controllers, WRITE switch |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [lemus-dev/lemus, machines/bsrack](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack) | a software Rack that runs the original v1.5 program with a modelled voice; its [firmware.md](https://github.com/lemus-dev/lemus/blob/main/machines/bsrack/docs/firmware.md) holds the address map; its notes on the firmware, board and circuit are the fullest there are (AGPL-3.0) |
| A2 | [MAME basssta driver](https://github.com/mamedev/mame/blob/master/src/mame/novation/basssta.cpp) | the Rack and Super as a skeleton: memory map, no sound |
| A3 | [Zen Instruments: Bass Station schematic](https://zeninstruments.blogspot.com/2017/09/novation-bass-station-schematic.html) | the keyboard's analogue board traced by hand (Issue 4, 1995), without part values |
| A4 | [polynominal.com: Bass Station Rack](https://www.polynominal.com/novation-bass-station-rack/index.html) | photos, description, sounds |
| A5 | [Sound On Sound: BassStation](https://www.soundonsound.com/reviews/novation-bassstation), [Rack](https://www.soundonsound.com/reviews/novation-bassstation-0), [Super](https://www.soundonsound.com/reviews/novation-super-bass-station) | reviews from when they were new |
| A6 | [The Bass Station Story](https://novationmusic.com/articles/the-bass-station-story) | Novation's own history |
| A7 | [GForce Software, Bass Station](https://www.gforcesoftware.com/products/novation-bass-station/) | a plug-in recreation of the 1993 keyboard, made with Novation, with polyphony added |
| A8 | [cracked-machine/BassStationSequencerSW](https://github.com/cracked-machine/BassStationSequencerSW) and [cracked-machine/BassStationSequencerMidiController](https://github.com/cracked-machine/BassStationSequencerMidiController) | a 32-step hardware sequencer for the keyboard (STM32), which plays it through a crosspoint switch wired to the internal key ribbon; needs a change to that cable |
| A9 | [ctymko/guru-novation-super-bass-station](https://github.com/ctymko/guru-novation-super-bass-station) | a controller definition for the Super Bass Station: its control-change numbers and ranges |
