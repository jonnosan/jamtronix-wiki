# Alesis QuadraVerb Plus: boot and firmware

From the Plus OS EPROM read off line. **Nothing here has been tried on a unit.**

## Firmware images

| ID | Item | Value | Tag |
|---|---|---|---|
| F1 | Store | the OS is a single socketed EPROM, a 27C512, holding the whole 8051 code space (64 KB). The "Plus" *is* this EPROM: a Plus is an EPROM swap into original QuadraVerb hardware | documented; code |
| F2 | Image format | a raw 8051 image, 65,536 bytes, no header. **The archived dumps are scrambled**: address bits A0–A7 are reversed, data bits are straight. Byte `a` of the program is at `(a & FF00h) \| bit-reverse(a & FFh)` in the file. The last two bytes are a checksum: 01FEh plus the sum of bytes `0x0000`–`0xFFFD`, high byte first | code |
| F3 | Builds read | 2.03, and one labelled v2.00 that shows `NUMBER: 2.01`. Most bytes differ in place because code was inserted and everything after it moved. The page lists, the power-on buttons and the 90 factory programs are the same; the scrolling credits of 2.01 are blank in 2.03. SHA-256 in [sources.md](https://wiki.jamtronix.com/quadraverb/sources/index.md) | code |

## Interesting strings

From 2.03 put in order ([B1](https://wiki.jamtronix.com/quadraverb/sources/index.md#B1), [F2](#F2)); curated, not every string. Addresses are 8051 code
addresses in the ordered image; W2 is from the 2.01 build ([B2](https://wiki.jamtronix.com/quadraverb/sources/index.md#B2)), also in order. Screens are
32-character templates, the display's two 16-character lines one after the other, with `x` where a value goes.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x11D9 | version, credit | ALESIS QUADRAVERB Plus (C) 1989 ALESIS CORPORATION SOFTWARE VERSION NUMBER: 2.03 | the start-up screens ([B6](#B6)) |
| W2 | 0x153B (2.01) | credit | SOFTWARE BY: FAST FORWARD DESIGNS-- MARCUS RYLE, MICHEL DOIDIC, CAROL NAKAHARA HARDWARE BY: ALESIS-- KEITH BARR, ALAN ZAK PRODUCT MANAGER: ROB BARRETT | the scrolling credits of 2.01; in 2.03 the same bytes are spaces ([F3](#F3)) |
| W3 | 0xC27D | test mode | QUAD DIAGNOSTICS, TESTING RAM..., ALL RAM OK, ERROR IN RAM, TESTING EPROM..., ERROR IN EPROM, EPROM OK, LED TEST, MIDI IN/OUT TEST, MIDI I/O ERROR | the self-test's screens ([K3](#K3), [T1](#T1)–[T4](#T4)) |
| W4 | 0x0097 | errors | MIDI INPUT BUFFER OVERFLOW | a MIDI receive error |
| W5 | 0x063D | status | BASIC PROGRAM | the name of the default edit buffer ([K1](#K1), [menu-map H4](https://wiki.jamtronix.com/quadraverb/menu-map/index.md#H4)) |
| W6 | 0x5AEF | algorithms | CONFIGURATION: EQ~PCH~DL~REVERB, LEZLIE~DL~REVERB, GRAPHIC EQ~DELAY, 5BAND EQ~PCH~DLY, 3 BAND EQ~REVERB, RING~DL~REVERB, RESONATOR~DL~REV, SAMPLING | the eight configurations, 16 characters each |
| W7 | 0x3CE3 | algorithms | REVERB TYPE: PLATE 2, ROOM 2, CHAMBER 2, HALL 2, REVERSE 2 | the reverb types |
| W8 | 0x4DA9 | algorithms | PITCH MODE: MONO CHORUS, STEREO CHORUS, MONO FLANGE, STEREO FLANGE, PITCH DETUNE, PHASE SHIFTER | the pitch block's modes |
| W9 | 0xC80F | status | SAMPLING........, WAITING FOR AUDIO THRESHOLD, PUSH EQ TO TRIG.SAMPLE PLAYBACK, SAMPLING ABORTED | the sampling configuration's screens |
| W10 | 0x5729 | menu | MIDI CHANNEL:, MIDI PROGRAM CHANGE:, PROGRAM TABLE, MIDI THRU, SYSEX ENABLE, SEND MIDI PROG: xx TO yy, FOOTSWITCH RANGE | the MIDI pages |
| W11 | 0x5A30 | menu | RECALL ALESIS PROG xx INTO yy, RECALL ALL 90 ALESIS PROGRAMS | restoring factory programs from the menu |
| W12 | 0xD368 | voices | EQ+CRS+DLY+RVB, PRE EQ REVERB, POST EQ REVERB, GATED REVERB, … Concert Hall 1, … KINGS CHAMBER, … BRITELITE GATE, MEAN GATE | the factory program names, 14 characters in each 128-byte program ([J6](#J6)) |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | Reset at `0x0000` is `LJMP 0x00E0` | code |
| B2 | `0x00E0`: stack, timers, serial port, internal RAM cleared, display set up (`0x0FF2`), MIDI settings read (`0x7D37`) | code |
| B3 | The buttons are scanned once (`0x03C9`, called at `0x0186`): BYPASS with STORE, PROGRAM or CONFIG branches off (next table) | code |
| B4 | Otherwise two marker bytes in the battery-backed RAM are checked (`0x83C6` = D5, `0x83C7` = 37); if they are wrong, the settings are initialised as with BYPASS + STORE | code |
| B5 | Programs without the Plus parameters (byte 25 is 0) get default values for them (`0x0213`) | code |
| B6 | Start-up screens, then the effect is loaded from the edit buffer (`0xA1E6`) and the page that was showing is drawn (`0x34F8`); main loop at `0x0282` | code |

### Buttons held at power-on

| ID | Hold | What it does | Tag |
|---|---|---|---|
| K1 | BYPASS + STORE | edit buffer and MIDI settings to their defaults (`0x01E0`); the 100 programs stay | code; untried |
| K2 | **BYPASS + PROGRAM** | **overwrites all 100 programs** (`0x0198`): 00–89 factory, 90–99 `BLANK PROGRAM`; also resets the settings. Nothing asks, and nothing on the display says so. PROGRAM is right next to STORE | code; untried |
| K3 | BYPASS + CONFIG | diagnostics / self-test (`0xC0EF`); the programs stay ("The self-test") | code; untried |

A footswitch that is closed in the BYPASS jack at power-on counts as BYPASS, so STORE or PROGRAM alone is then enough [code; untried].

### The self-test

BYPASS + CONFIG runs the factory diagnostic (`0xC0EF`). It is the only self-test — the normal boot runs no
RAM or ROM check, only the marker-byte check (B4) and program defaulting. It is non-destructive (the 100 programs
stay) and names each step on the display (code, 23 Dec 2026):

| ID | Step | Detail | Tag |
|---|---|---|---|
| T1 | RAM test | walk the external RAM `0x8000`–`0xFFFF`, write a stepping pattern, read it back, restore; a mismatch stops with a failure message | code |
| T2 | EPROM checksum | sum the bytes `0x0000`–`0xFFFD` and compare against the stored word at `0xFFFE`/`0xFFFF` | code |
| T3 | LED test | cycle 13 three-byte patterns (table at `0xC34D`) to the output latches `0x0800`/`0x0600`/`0x0400` | code |
| T4 | MIDI loopback | send `0x55` and require it back — **needs a cable from MIDI OUT to IN** — then a pass/fail message | code |
| T5 | Clip LED | the test continues to the clip-LED check | code |

## Firmware update

| ID | Item | Value | Tag |
|---|---|---|---|
| U1 | Update path | **none in the field**: no MIDI firmware-update message, no loader. The firmware is the socketed EPROM | code; inferred |
| U2 | Changing it | a different firmware (a factory revision, or a custom build) means burning a new 27C512 and swapping the socketed chip — which is exactly what going from a QuadraVerb to a QuadraVerb Plus is | code; inferred |
| U3 | Recovery | reverting is the same operation in reverse: swap the EPROM | inferred |

## Ghidra quick start

For your own session on your own copy of 2.03 ([B1](https://wiki.jamtronix.com/quadraverb/sources/index.md#B1)). The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/quadraverb/ghidra-labels.csv) (47 routines, tables, RAM and I/O addresses), loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)). Besides code addresses it names
`EXTMEM::`, the 8051's external data space, where the effects chip, the LCD, the latches and the battery RAM sit.

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the 65,536-byte OS EPROM, 2.03 ([B1](https://wiki.jamtronix.com/quadraverb/sources/index.md#B1)). The archived dump has address lines A0–A7 reversed: put it in order first, taking byte `a` of the program from file offset `(a & FF00h) \| bit-reverse(a & FFh)` ([F2](#F2)). The ordered image's SHA-256 is the second one in [B1](https://wiki.jamtronix.com/quadraverb/sources/index.md#B1). No header or container | code |
| J2 | Language | Ghidra's built-in `8051:BE:16:default`, raw binary loader, base 0 | code |
| J3 | Memory blocks | CODE `0x0000`–`0xFFFF`, the ordered image. In the external data space, uninitialised blocks: the effects chip `0x0000`–`0x0180`, the LCD `0x0200`–`0x0201`, the output latches `0x0400`, `0x0600`, `0x0800`, the battery RAM `0x8000`–`0xFFFF` ([A9](https://wiki.jamtronix.com/quadraverb/hardware/index.md#A9)–[A18](https://wiki.jamtronix.com/quadraverb/hardware/index.md#A18)) | code |
| J4 | Entry points | reset `0x0000` (`LJMP 0x00E0`), start-up at `0x00E0`; the serial interrupt `0x0023` (MIDI in and out); the main loop `0x0282` | code |
| J5 | Where to start | the MIDI status dispatcher `0xB91E` and its jump table `0xB92A`, Note On `0xB9B8` and the resonator pitch `0xCEF7` with its table `0xD021`, SysEx `0xBC34`; the power-on button scan `0x03C9` and the three branches `0x01E0`, `0x0198`, `0xC0EF` ([K1](#K1)–[K3](#K3)); the page table `0x35E1` and page drawing `0x34F8` | code |
| J6 | Traps | load the dump as it is and nothing decodes: put the address lines in order first (J1); the effects chip and the LCD are in the external data space (`MOVX`), at the same low addresses as code, so create them in that space, not over the code; the 90 factory programs fill `0xD2FE`–`0xFFFD` and data tables sit between code, so start from the vectors rather than a linear sweep | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | The effects chip's number formats: accumulator width, rounding and overflow. The instruction format itself was decoded by [Lemus](https://github.com/lemus-dev/lemus/blob/al-fx-quadgt-v0.1.7/machines/qv/docs/dasp24.md) ([sound-chip.md](https://wiki.jamtronix.com/quadraverb/sound-chip/index.md)) |
| Q2 | What else changed between 2.01 and 2.03, apart from the credits |
| Q3 | Whether other Plus EPROM revisions exist beyond 2.01 and 2.03 |
