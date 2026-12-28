# Clavia Nord Rack 2: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Nord Lead 2 and Rack 2 OS | one OS chip on the main board, which Clavia sold as a replacement "EEPROM" | 1.0 (the manual), 1.03 and 1.04 in the field, 1.06 the last (dated 1 January 2003 by Clavia; a minor memory fix) | documented ([Nord Keyboards](https://www.nordkeyboards.com/legacy-products/nord-lead-2/downloads)); 1.03, 1.04 and the fix reported ([electro-music.com](https://electro-music.org/forum/post-294871.html)) |
| V2 | Nord Lead 2X OS | 512 KB ROM; an eight-byte signature (`nr2`, `nL2`) sits somewhere in it | not listed by Clavia | reported ([The Usual Suspects](https://theusualsuspects.io/technical/nodalred2x), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/skeleton/nordlead.cpp)) |
| V3 | Sounds | the Nord Lead 2's programs 1–40 are RAM; their factory versions are kept in ROM as performances L0–L9 | | documented |

Clavia never published an OS file for these models.

## Boot sequence

For the 2X, from [Gearmulator's firmware analysis](https://github.com/dsp56300/gearmulator/blob/main/doc/n2x_firmware_sysex_analysis.md) (reported).

| ID | Step | Tag |
|---|---|---|
| B1 | A boot loader in ROM `0000`–`0FFF` reads a length from ROM `1000` (`60`, 24,576 groups of four bytes: 96 KB) | reported ([Gearmulator's firmware analysis](https://github.com/dsp56300/gearmulator/blob/main/doc/n2x_firmware_sysex_analysis.md)) |
| B2 | It copies the OS from ROM `1001` into RAM at `100000` | reported ([Gearmulator's firmware analysis](https://github.com/dsp56300/gearmulator/blob/main/doc/n2x_firmware_sysex_analysis.md)) |
| B3 | It jumps to `1000C8`, which loads the base register A4 with `110832`; all OS code addresses its data relative to A4 | reported ([Gearmulator's firmware analysis](https://github.com/dsp56300/gearmulator/blob/main/doc/n2x_firmware_sysex_analysis.md)) |
| B4 | The 68331 then resets the DSPs and loads them through their host ports | reported ([The Usual Suspects](https://theusualsuspects.io/technical/nodalred2x)) |
| B5 | At every power-on, Local is set on and the Special functions off | documented |

### Power-on keys

None documented or reported.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Nord Lead 2 and Rack 2: the OS is changed by fitting a new chip; Clavia offered 1.06 that way and no longer has stock. No MIDI or card update exists in Clavia's documents | documented ([Nord Keyboards](https://www.nordkeyboards.com/legacy-products/nord-lead-2/downloads)) |
| U2 | A unit on an older OS needs a chip with 1.06 or its own chip reprogrammed; a programmer and the chip's part number are needed, not given by Clavia | reported ([electro-music.com](https://electro-music.org/forum/post-294871.html)); the steps inferred |
| U3 | Back up programs and performances first, by Dump All or to a card | documented (the dump); its use here inferred |

## Open questions

| ID | Question |
|---|---|
| Q1 | The Nord Lead 2's OS chip part, its size, and whether it is socketed on every board |
| Q2 | The Nord Lead 2's CPU and DSP count from a schematic |
| Q3 | Whether the 2X's ROM is a mask ROM or a programmable part, and whether any 2X OS update was issued |
| Q4 | Whether a Nord Lead 2 image runs on [Gearmulator](https://github.com/dsp56300/gearmulator)'s 2X hardware model |
