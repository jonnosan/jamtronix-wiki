# Behringer BCR32: file and filesystem formats

What user data the device stores and how. The firmware image is in [boot-and-firmware.md](https://wiki.jamtronix.com/bcr32/boot-and-firmware/index.md);
the dump messages are in [midi-documented.md](https://wiki.jamtronix.com/bcr32/midi-documented/index.md).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | internal memory | 192 Zaquencer patterns (12 pages × 16 slots) and 64 controller presets | the panel; SysEx dump and load; the maker's Control Tribe app | documented |
| M2 | internal flash sectors 6–7 (256 KB) | device presets and settings | as M1 | documented ([MusicTribeOpenSource/0715-AAW](https://github.com/MusicTribeOpenSource/0715-AAW)); inferred (that M1 lives here) |
| M3 | SPI flash, first 320 KB | device data: presets, settings and factory information, the CV calibration in sector 50 | the panel and SysEx (inferred); CV calibration | documented ([MusicTribeOpenSource/0715-AAW](https://github.com/MusicTribeOpenSource/0715-AAW)); code (its demo's `Board/bsp_flash.h`); inferred (how it is reached) |
| M4 | RAM | a pattern or preset after the first STORE, which keeps it only until power-off; a second, held-SELECT STORE writes it permanently | the panel | documented (D1 p.19, p.22) |

There is no card slot, and no file import or export (MIDI files included) is mentioned (documented).

## Formats

### SysEx dumps

Export and import are offered from the panel: in ZAQ all memory, the twelve pages, the current page or the current
pattern; in CTRL all 64 presets or the current one. An import goes back to the slots the dump came from (D1 p.22)
(documented). The layout is not documented. The release notes add that drum hit levels travel in the dump as
block type `05` under `0x0F` (D2), which suggests a dump made of typed blocks (documented; inferred).

### What a pattern holds

Per track: steps with pitch, velocity, mute, delay, length, two controller values (α, β), chord and skip; length,
start, offset, clock divider, shuffle and direction; from 1.0.5 each drum hit's level (D1 p.17–19; D2) (documented).
Whether a stored pattern also holds the tempo, scale, MIDI channels and α/β destinations (set in ZAQ GLOBAL) is not
stated.

Not decoded.
