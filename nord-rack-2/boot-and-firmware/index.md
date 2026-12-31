# Clavia Nord Rack 2: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Nord Lead 2 and Rack 2 OS | one OS chip on the main board, which Clavia sold as a replacement "EEPROM" | 1.0 (the manual), 1.03 and 1.04 in the field, 1.06 the last (dated 1 January 2003 by Clavia; a minor memory fix) | documented ([Nord Keyboards](https://www.nordkeyboards.com/legacy-products/nord-lead-2/downloads)); 1.03, 1.04 and the fix reported ([electro-music.com](https://electro-music.org/forum/post-294871.html)) |
| V2 | Nord Lead 2X and Nord Rack 2X OS | a 512 KB ROM; one image serves both models, and an eight-byte signature (`nr2`, `nL2`, each ended by a zero byte) names both. The dump is a raw image (no packing or encryption) of plain 68331 code and data; whether the part is a mask ROM or programmable is open ([Q3](#Q3)) | 1.00 (the version string in the image), the only one | the signature, the version string and the raw image: code; the signature also reported ([The Usual Suspects](https://theusualsuspects.io/technical/nodalred2x), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/skeleton/nordlead.cpp)); the only version documented ([Nord Keyboards](https://www.nordkeyboards.com/legacy-products/nord-lead-2x/downloads)) |
| V3 | Sounds | the Nord Lead 2's programs 1–40 are RAM; their factory versions are kept in ROM as performances L0–L9 | | documented |
| V4 | 2X DSP programs | inside the 2X ROM: DSP A's program at `015745`, DSP B's at `016479`, a coefficient table at `00F841`; see [hardware.md](https://wiki.jamtronix.com/nord-rack-2/hardware/index.md#dsp56362-programs) | 1.00 | code |

Clavia never published an OS file for these models. The 2X OS 1.00 was read for this folder ([sources.md](https://wiki.jamtronix.com/nord-rack-2/sources/index.md#firmware-builds-read)); the Nord Lead 2 and Rack 2's OS was not, so the boot sequence below and the 2X rows of the update table are for the 2X only.

## Interesting strings

From the Nord Lead 2X and Rack 2X OS 1.00 ROM ([B1](https://wiki.jamtronix.com/nord-rack-2/sources/index.md#B1)); curated, not every string. Addresses are ROM
addresses (file offsets; the ROM is at `0x000000`, [J3](#J3)). W1, W2 and W4 lie in the slice the reset code copies to
RAM ([B3](#B3)), where they run at the ROM address − `0x1001` + `0x100000`. The image holds little text: apart from
these rows it is code, DSP programs and demo-song data.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x01325F | version | 1.00, nr2, nL2 | the version string and the two-model signature ([V2](#V2)) |
| W2 | 0x0189AF | status | PLaying demo song.  Press Up for next song or Shift to stop. | the demo-song player's message (`PLaying` is spelled so); how the demo is started was not traced here |
| W3 | 0x01B000 | demo songs | MThd … Track 12; untitled, Nord Lead 2  1; untitled, Nord Lead 3; Track 15; Track 1 | seven demo songs stored as Standard MIDI Files (at `0x01B000`, `0x01B7AE`, `0x023336`, `0x026A68`, `0x02A199`, `0x02E086`, `0x0310AD`), with the track names and text events they were saved with |
| W4 | 0x018835 | status | %s.Pc, %s.Pr, P%d, %d.P%d, Per | display formats for program and performance numbers on the LED display (inferred) |

## Boot sequence

Nord Lead 2X OS 1.00.

| ID | Step | Tag |
|---|---|---|
| B1 | The reset vector gives a stack at `140000` and a start address of `0000C2` | code |
| B2 | The reset code programs the 68331's chip selects and sets up the serial interface of its queued serial module, which is the MIDI port | code |
| B3 | It copies `18000` bytes (96 KB) from ROM `1001` into RAM at `100000` and runs the OS there: entry `1000C8`, with the base register A4 loaded with `110832`; all OS code addresses its data relative to A4 | code, matches [Gearmulator's firmware analysis](https://github.com/dsp56300/gearmulator/blob/main/doc/n2x_firmware_sysex_analysis.md), which reports the copy length as read from the ROM (reported) |
| B4 | The OS boots both DSPs through their host ports with one uploader routine (`10E7C0`), DSP A first, then DSP B, and then sends them a coefficient table and 12 voice-configuration blocks ([D1](https://wiki.jamtronix.com/nord-rack-2/hardware/index.md#D1)–[D5](https://wiki.jamtronix.com/nord-rack-2/hardware/index.md#D5)) | code |
| B5 | At start-up, a routine at `100490` walks a single bit across the keyboard and port lines | code; that it is a power-on self test is likely (inferred) |
| B6 | A second path starts at `0000C6`, taken when D6 holds `12345678`: the bootstrap loader ([U4](#U4)) | code |
| B7 | At every power-on, Local is set on and the Special functions off | documented |

### Power-on keys

None documented or reported. The 2X read found no test, service or engineering mode ([S1](https://wiki.jamtronix.com/nord-rack-2/midi-undocumented/index.md#S1)); keys held at power-on were not studied as such.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Nord Lead 2 and Rack 2: the OS is changed by fitting a new chip; Clavia offered 1.06 that way and no longer has stock. No MIDI or card update exists in Clavia's documents | documented ([Nord Keyboards](https://www.nordkeyboards.com/legacy-products/nord-lead-2/downloads)) |
| U2 | A unit on an older OS needs a chip with 1.06 or its own chip reprogrammed; a programmer and the chip's part number are needed, not given by Clavia | reported ([electro-music.com](https://electro-music.org/forum/post-294871.html)); the steps inferred |
| U3 | Back up programs and performances first, by Dump All or to a card | documented (the dump); its use here inferred |
| U4 | 2X: the ROM holds a serial bootstrap loader. Its entry from reset is `0000C6`, taken when D6 holds `12345678` ([B6](#B6)); the serial-download routine at `000184` sets up the 68331's serial interface again (SCCR0 set to 9), reads bytes from it, which is MIDI, and keeps a checksum near `110602`. The loader streams a new application into RAM, shows its progress as a bar on the front-panel LEDs, and runs it. No chip is changed. Clavia documents no such update and issued no 2X update | code; documented (no update issued) |
| U5 | 2X: the running OS can reach the loader. Entry 63 of a 68-entry command table in RAM at `117C00` is a routine at `1106D8` that jumps to `0000C6` | code |

What starts the 2X's loader from outside (a SysEx message or another trigger), the framing of an image on the wire, and what the checksum near `110602` covers were not read. Persistence was not examined: the code read shows the loader loading into RAM and running the image, and whether an image is ever written back to the ROM or the EEPROM, or is gone at the next power-on, is open ([Q5](#Q5)). So the loader is a reset-time serial loader; it is not known to make a unit recoverable, nor to be an owner's update path.

## Custom firmware

Nord Lead 2X OS 1.00; nothing here is known to hold for the Nord Lead 2 or Rack 2, whose route is the OS chip ([U2](#U2)).

| ID | Point | Tag |
|---|---|---|
| CF1 | The 68331 code is fully recovered: 384 functions, the MIDI parser and the DSP boot among them; the image is not encrypted or packed | code |
| CF2 | Both DSP programs are stored plain and can be extracted; they are ordinary DSP56300 code ([D1](https://wiki.jamtronix.com/nord-rack-2/hardware/index.md#D1)–[D3](https://wiki.jamtronix.com/nord-rack-2/hardware/index.md#D3)) | code |
| CF3 | A new application can be loaded into RAM over MIDI through the bootstrap loader, and run, with no chip swap, unlike the Nord Lead 2 ([U4](#U4)) | code |
| CF4 | Custom firmware for the 2X is feasible | inferred (from CF1–CF3) |

The read stopped at feasibility: the loader's on-wire framing and the checksum near `110602` were not reversed, whether a loaded image persists was not examined, and no image was built. Those are the unknowns that gate a custom build.

## Ghidra quick start

For your own session on your own copy of the 2X OS 1.00 ROM ([B1](https://wiki.jamtronix.com/nord-rack-2/sources/index.md#firmware-builds-read)); we publish no image. The labels file is [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/nord-rack-2/ghidra-labels.csv), a
first-pass file naming the anchors below, loaded by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py)
([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the 2X ROM: 524,288 bytes, SHA-256 `5256d2ebe23c39ef01590a78e2f9718ae3d356394f9a82f476ffecc302282f63` ([B1](https://wiki.jamtronix.com/nord-rack-2/sources/index.md#firmware-builds-read)). It is the Nord Lead 2X / Rack 2X; the Nord Lead 2's own OS (1.06) is not covered | code |
| J2 | Language | `68000:BE:32:default`, Ghidra's own 68000; the MC68331's CPU32 extras (`TBL`, `LPSTOP`) may not decode. The two DSP56362 programs need a DSP56300 language: use the community [Ghidra-Rare DSP56300 module](https://github.com/aleph-void/AV-Ghidra-SLEIGH-Motorola-DSP56300/blob/ghidra-rare/GHIDRA-RARE.md), as the wiki's DSP56k toolchain lists | code |
| J3 | Memory blocks | ROM `0x000000`–`0x07FFFF`; RAM `0x100000`–`0x13FFFF`, into which the reset code copies 96 KB from ROM `0x1001` (load that slice at `0x100000` too to read the OS at its run address); DSP host ports `0x200000`; front panel `0x202000` and `0x202800`; keyboard `0x203000` ([memory map](https://wiki.jamtronix.com/nord-rack-2/hardware/index.md#memory-map)). The chip-select map is read from the code and matches [Gearmulator](https://github.com/dsp56300/gearmulator)'s | code; reported (Gearmulator) |
| J4 | Entry points | reset vector: stack `0x140000`, start `0x0000C2` ([B1](#B1)); the OS runs from `0x1000C8` with A4 = `0x110832` ([B3](#B3)) | code |
| J5 | Where to start | the DSP uploader `0x10E7C0` ([D1](https://wiki.jamtronix.com/nord-rack-2/hardware/index.md#D1)) and the two DSP programs in ROM at `0x015745` and `0x016479`, coefficients at `0x00F841`; the RAM command table `0x117C00`, whose entry 63 leads to the bootstrap loader ([U5](#U5)) | code |
| J6 | Traps | the OS addresses its data relative to A4, so set A4 = `0x110832` before reading data references; the DSP programs are in the DSP's bootstrap format inside the 68k ROM, not separate files | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | The Nord Lead 2's OS chip part, its size, and whether it is socketed on every board |
| Q2 | The Nord Lead 2's CPU and DSP count from a schematic |
| Q3 | Whether the 2X's ROM is a mask ROM or a programmable part |
| Q4 | Whether a Nord Lead 2 image runs on [Gearmulator](https://github.com/dsp56300/gearmulator)'s 2X hardware model |
| Q5 | How the 2X's bootstrap loader is triggered over MIDI, its framing, and what the checksum near `110602` covers; whether a loaded image is ever written back to the ROM or the EEPROM; the other entries of the 68-entry command table at `117C00` |
