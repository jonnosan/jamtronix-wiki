# Behringer Virtualizer 3D FX2000: boot and firmware

From the controller's flash, read from a unit and decompiled off line ([B1](https://wiki.jamtronix.com/fx2000/sources/index.md#B1)), and ST's documents for
the controller. Nothing found in the code here was tried on a unit unless its tag says so.

## Firmware images

| ID | Item | Value | Tag |
|---|---|---|---|
| F1 | Where it lives | all in the STM32F103's 256 KB on-chip flash: the update loader, the application, the DSP56364's program inside the application, and the user presets and settings in the top seven pages ([memory map](https://wiki.jamtronix.com/fx2000/hardware/index.md#memory-map)). The board has no EPROM, socket or parallel flash | code; measured 24 Dec 2026 (the board) |
| F2 | Distribution | **none**: Behringer has issued no FX2000 firmware, and no update file is published anywhere | inferred (searched 16 Dec 2026) |
| F3 | Version | no version is documented or shown in normal use. The build string in the loader is dated `2009.Sept`; the test mode's first screen blinks `V102`, the character after the `V` carrying bit 7, presumably the decimal point (`V1.02`) | documented (the manual's silence); code; inferred (the point) |
| F4 | Image format | a flat image of the flash. The application starts with a Cortex-M vector table at `0x08002000` and has a header with its page count (`0x080020E0`) and CRC32 (`0x080020E4`); the loader's update packets carry it 256 bytes at a time ([U4](#U4)) | code |

## Ghidra quick start

For your own session on your own read of the flash ([B1](https://wiki.jamtronix.com/fx2000/sources/index.md#B1)). The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/fx2000/ghidra-labels.csv) (the loader's and the application's main routines, the DSP image, the display
tables, RAM variables and I/O), loaded by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the whole 262,144-byte flash of the September 2009 build, SHA-256 `abc8c8e60e66ec930cb06a31c53b95e4527dfc22fa68084fe35c20c940fc447c` ([B1](https://wiki.jamtronix.com/fx2000/sources/index.md#B1)); loaded as it is, nothing to unpack | code |
| J2 | Language | Ghidra's built-in `ARM:LE:32:Cortex` (Cortex-M3, Thumb only), raw binary loader, little-endian | code |
| J3 | Memory blocks | the image at `0x08000000`, all 256 KB. Uninitialised: SRAM from `0x20000000` (48 KB); the option bytes at `0x1FFFF800`; at least the peripherals the labels name: SPI2 at `0x40003800`, GPIO ports A, B and C, USART1, and the flash interface (`0x4002201C`) | code |
| J4 | Entry points | two vector tables: the loader's at `0x08000000` (reset `0x0800027D`, Thumb, so the code is at `0x0800027C`) and the application's at `0x08002000` (reset `0x0800319D`, code at `0x0800319C`) | code |
| J5 | Where to start | the application's power-on (`0x08003278`: the key pairs, then the DSP boot) and main loop (`0x080086B4`); MIDI receive `0x08004074`, controllers and program change `0x08004624`, the dump `0x08004408`; the panel tick `0x08002D54` and display writer `0x08002A9C`; the DSP boot `0x080027CC` and parameter write `0x08002614`; the test mode `0x080036EC`; the routine that erases the user pages `0x08005088` | code |
| J6 | Traps | the loader and the application are separate programs with their own vector tables in one image; the application's header at `0x080020E0` lies inside the span of its vector table; about 36 KB from `0x0801EDAC` is the DSP56300 program, data to the ARM — Ghidra has no DSP563xx module, so it is read with a separate DSP56300 disassembler ([E3](https://wiki.jamtronix.com/fx2000/hardware/index.md#E3), [the DSP internals](https://wiki.jamtronix.com/fx2000/hardware/index.md#the-dsp-and-its-load-path)); the top seven pages hold one unit's presets, not code | code; inferred (no DSP563xx module in Ghidra) |

## Interesting strings

From the September 2009 image ([B1](https://wiki.jamtronix.com/fx2000/sources/index.md#B1)); curated, not every string. Labels are 4-character display
fields; a character with its top bit set is shown here with a full stop after it, very likely the display's decimal
point (inferred).

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x080000E0 | credit, date | FX2000 JOINT DEV BY BEHRINGER SOFTWARE CN AND SOFTWARE GLOB. PROGRAMMER: TZ, JW, LRN, ZTZ. 2009.Sept | who wrote it: two Behringer software groups and four programmers by their initials; built September 2009 ([F3](#F3)) |
| W2 | 0x08000DA2 | updater | UPDT, SUCC, FAIL | the loader's display words ([B3](#B3)) |
| W3 | 0x080283AD | menu | CHAN OMNI CONT PRGM STOR DUMP DR.EN | the SETUP items; their values follow: OFF, C-01 to C-16; OFF, ON; OFF, RECV, SEND, BOTH; MONO, STER; EXTN, INTN; SER.1, SER.2, PARA |
| W4 | 0x080295A8 | algorithms | CATH PLAT HALL ROOM CONC STUD STAG SPRG AMBI EARL … VOCO VOIC RESO | the effect names, reverbs first, then delays, modulation, dynamics, enhancers, filters, amp and lo-fi, vocoder |
| W5 | 0x08029698 | algorithms | CH/R FL/R LE/R PS/R DL/R TR/R PH/R CH/D FL/D PS/D TR/D | the combined effects: chorus, flanger and others with reverb (/R) or delay (/D) |
| W6 | 0x0802970E | controls | -OK- GO BYP MUTE EXT COMP BTN1 … BTN7 EXTN INTN | short panel and status words |
| W7 | 0x080299CE | test mode | KEY, ENC, K OK, AU 1 to AU 7, V1.02 | the test mode's screens: keys, encoder, seven audio steps, and the version it blinks ([B2](#B2), [F3](#F3)) |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| S1 | The loader runs first. If the application's CRC is wrong, or EDIT + SETUP are held, it waits for an update ([U3](#U3)); otherwise it starts the application | code |
| S2 | The application checks two key pairs: STORE + PRESET (factory restore) and EFFECT + COMPARE (test mode) ([B1, B2](#B1)) | code |
| S3 | It resets the DSP, loads its kernel and an algorithm's overlay over SPI2 ([E4](https://wiki.jamtronix.com/fx2000/hardware/index.md#E4)), then enters the main loop | code |
| S4 | At power-on the display shows the name of the last effect used, and the last preset used is recalled | documented |
| S5 | SETUP values are kept over power-off; store enable (STOR) is the exception, OFF after every power-on | documented |

### Power-on key combinations

**Back up first.** Three of these end by erasing and rewriting the user presets and settings: B1, B2, and a completed
update through B3. The panel's dump sends one preset and the settings per frame ([F1](https://wiki.jamtronix.com/fx2000/file-formats/index.md#F1)), so a
backup is one dump per user preset.

| ID | Keys held at power-on | What happens | Tag |
|---|---|---|---|
| B1 | STORE + PRESET | **factory restore**: shows `INIT`, then counts `R 1` to `R 100` as it rewrites the user presets; every change made to them is lost. The code erases and rewrites all seven user pages, the settings among them | documented; code (the pages) |
| B2 | EFFECT + COMPARE | **an undocumented test mode, which erases.** In order: the version blinks ([F3](#F3)); a lamp chase; P01 to P04, a flash test that erases and programs four of the user pages, saving and restoring them (a fault shows `Er` and a number, and stops there); P05, an SRAM and DSP test; an LED and segment walk; `KEY` with `BTN1` to `BTN7`, a test of each key; `ENC`, a test of the knobs; `AU 1` to `AU 7`, audio test tones. **When it finishes, it calls the factory restore's routine, which erases and rewrites the user presets and settings** | code; not tried on a unit |
| B3 | EDIT + SETUP | the **update loader**: the display blinks `UPDT` and it waits for an update on MIDI IN ([U3](#U3)). Nothing is written until a good packet arrives | code; not tried on a unit |
| B4 | STORE + COMPARE | nothing: the application tests only B1's and B2's pairs, and the loader only B3's. (On the [DSP2024P](https://wiki.jamtronix.com/dsp2024p/boot-and-firmware/index.md#B2) this pair shows the version) | code |

The six keys are scanned as one matrix column, one row each, in the manual's panel order: PRESET, EFFECT, EDIT,
STORE, COMPARE, SETUP. The test mode also checks a seventh input (`BTN7`), presumably the MIX/BYPASS push or the
wheel's [code; inferred: what the seventh is].

## Firmware update

| ID | Item | Value | Tag |
|---|---|---|---|
| U1 | In-field update | none issued by Behringer and none documented; the loader in the bottom 8 KB of flash takes one over MIDI | documented; inferred (none issued); code (the loader) |
| U2 | From the application | the running application has no update or boot command over MIDI: only the loader takes updates | code |
| U3 | Entering the loader | it waits for an update when the application's CRC is wrong, or when EDIT + SETUP are held at power-on, blinking `UPDT`. Switching off before a good packet arrives leaves the flash as it was | code; not tried on a unit |
| U4 | Packet | 321 bytes on MIDI IN (USART1, 31,250 baud): `F0 00 20 32 00 1E 34 00`; the packet count, 4 nibbles, low first; the packet index, 4 nibbles; the CRC32 of the 256 data bytes, 8 nibbles; 37 groups of 7 data bytes and one byte of their top bits (the first data byte's in bit 6); `F7` | code |
| U5 | Where it goes | packet *n* is written at `0x08002000` + *n* × 256, packets in order from 0, at most 960; each 2 KB page is erased as its first packet arrives. No packet can address the loader below `0x08002000` | code |
| U6 | After the last packet | the loader erases `0x0803C800`–`0x0803FFFF`: **the user presets and settings are lost** | code |
| U7 | Checksum | the STM32's own CRC unit: polynomial `04C11DB7`, start `FFFFFFFF`, over little-endian words. The application's header gives the page count at `0x080020E0` and the CRC at `0x080020E4`, computed from `0x08002000` over that many 2 KB pages with both header fields taken as zero. On the image read here: 80 pages, `0x6F1ABC53`, and recomputing it gives the same | code; computed from the image |
| U8 | The loader protects itself | its four pages are write-protected (option byte WRP0 = `FC` on the unit read), and no packet reaches them, so a failed update leaves the loader working and a new update can be sent | code; measured 30 Dec 2026 (WRP0) |
| U9 | Custom firmware | feasible in principle through the loader: the packet format and the CRC are known, and the DSP's program sits in the image in a known framing ([E3](https://wiki.jamtronix.com/fx2000/hardware/index.md#E3)). The DSP56300 code has since been disassembled, and the kernel's interface to its algorithm overlays is known: each algorithm is a per-block subroutine entered at `P:0x021f` and ending in a return ([E9](https://wiki.jamtronix.com/fx2000/hardware/index.md#E9)). Custom DSP code can be host-loaded and run on the DSP live, in place of a stock algorithm, without a flash update ([E10](https://wiki.jamtronix.com/fx2000/hardware/index.md#E10)); a full custom effect would still need the kernel's per-call register setup, not yet mapped. A **modified controller application flashed through this loader runs on the STM32** — the loader checks only the CRC32, computed over the new image, so there is no signature to satisfy — and such an application is what performed the DSP reads and the live overlay (measured 31 Dec 2026). A full stock-equivalent flash image of one's own was not rebuilt | code; inferred (feasible); measured 31 Dec 2026 (a modified app and a live overlay) |
| U10 | Errors | 1 to 8: a packet out of order, the count changed, two kinds of bad header, no `F7`, a bad CRC, a timeout, too large; shown on the display as `Er` and the number | code; inferred (the display) |
| U11 | The controller's own boot loader | every STM32F10x has ST's factory boot loader in system memory, run when BOOT0 (pin 60) is high at reset; it can read and write the flash over a serial port, unless read protection is set | documented (AN2606, PM0075); not tried |
| U12 | Read protection | `FLASH_OBR` (`0x4002201C`) bit 1 says whether the flash is read-protected, and reading it is harmless. **Taking protection off erases the whole flash**, so an unlock, an option-byte write or a mass erase destroys a unit's only copy of its program. It was off on the unit read | documented (PM0075); measured 30 Dec 2026 |
| U13 | Debug port | the controller's SWD pins (SWDIO pin 46, SWCLK pin 49) come out on the header X25, which is how the flash was read ([X25](https://wiki.jamtronix.com/fx2000/hardware/index.md#the-x25-header)) | documented (the pins); measured 30 Dec 2026 |

## Open questions

- Does the test mode's version screen read `V1.02` on a unit, and do units made before 2016 carry the same build?
- What is IC14, and what is on the front-panel board?
- How do the two effect engines share the one DSP within the per-block algorithm call ([E9](https://wiki.jamtronix.com/fx2000/hardware/index.md#E9))?
- What does the kernel set its pointer registers to at the per-block call — i.e. the register setup a from-scratch algorithm overlay would need ([E9](https://wiki.jamtronix.com/fx2000/hardware/index.md#E9))?
