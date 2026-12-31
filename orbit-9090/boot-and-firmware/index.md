# Orbit 9090: boot and firmware

## Firmware images

| ID | Item | Detail | Tag |
|---|---|---|---|
| F1 | Where it lives | two 256 KB EPROMs (27C2001 type): U23 holds the even bytes ("MSB"), U24 the odd bytes ("LSB"). Interleaved, even byte first, they make one 512 KB 68000 image at address 0 | reported (board photo); code |
| F2 | Header | at 0x140: the checksum byte (0x10 in V2.00); at 0x144 the length it covers (0x80000, the whole image); from 0x148 the version string "1997 E-mu v2.00" (the version reply sends its digits from 0x154, 0x156 and 0x157) | code |
| F3 | Free space | the last ~190 KB of the image (from 0x50B4E to the end) is one run of zeros, almost certainly unused; nothing else free is bigger than 452 bytes | code |
| F4 | Vectors | reset PC 0x2980, initial stack 0xFFFFFE | code |
| F5 | Builds | V1 (the original 9090 firmware, 1996) and V2.00 (the 9095 upgrade kit, 1997). Only V2.00 was read | documented; code |
| F6 | Layout | code 0x100–0x107FF (hand-written assembly, then C from about 0xC7CC) and 0x4E000–0x50B4D (the C-compiled Beats and Song code); between them the screen templates (from 0x8000), the parameter descriptors (0x9528) and value types (0xA560), instrument and sample tables, the ROM presets (0x26AA0, 132 bytes each), tempo tables, and the ROM beats (a linked list from 0x3E100); the factory Songs at 0x506EE | code |

## Interesting strings

From OS V2.00, the two EPROMs interleaved ([R3](https://wiki.jamtronix.com/orbit-9090/sources/index.md#R3)); curated, not every string. Addresses are the image's
own (it runs at 0). Screen text is laid out for the 2 × 16 LCD: the credit screens are 36-byte entries, the top line,
a `~` that splits the lines, then the bottom line.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x148 | version | 1997 E-mu v2.00 | the version string in the header ([F2](#F2)) |
| W2 | 0x91F0 | credit | ORBIT V2 ~Development Team; PRODUCT MANAGER ~Sean Wilhelmsen; V2 SOFTWARE ~Tony Dean; V1 SOFTWARE ~Scott Ruda; SOUNDS SCULPTOR ~Janis Chaffin; FOOTWORK ~Dan Skweir; SOUNDS MANAGER ~Tim Swartz; SOUNDS ~Sam Ward, Mark Camp, Andy Schlesinger, Eric Cunningham, Jay Dittamo, Ed Dickie, Jeremy Goody, Chris Lang, Rob Lodes, Jason Miles, David Ritch, Robert Semrow, Michael Struble, Chris Vrenna; ALUMNUS ~Niel Warren | the credit screens, one per person (each SOUNDS name is a screen of its own); how they are shown was not traced (entry not found) |
| W3 | 0x9508 | credit, date | E-mu Systems Inc    MCMXCVII | the closing credit screen: the maker and 1997 in Roman numerals |
| W4 | 0xDEB4 | version | Orbit V2, The Dance Planet | the model's name and tagline, very likely the start-up screen (inferred) |
| W5 | 0x2CC2 | errors | * SYSTEM ERROR *     pc= | the crash screen ([B4](#B4)) |
| W6 | 0xC7C0, 0x5DD0 | test mode | DIAGNOSTICS; 1 Auto Cycle, 2 Auto Test, 3 Panel, 4 LCD, 5 NV RAM, 6 Program ROM, 7 G/H/Sound ROM, 8 NV Glitch, 9 MIDI, 10 Freq Response, 11 Channel Test, 12 Audio Return, 13 Initialize | the diagnostics menu, held cursors at power-on ([B2](#B2), [G1](#G1)–[G8](#G8), [menu-map S83](https://wiki.jamtronix.com/orbit-9090/menu-map/index.md#S83)) |
| W7 | 0x6152 | test mode | RAM TEST, data bus short, msb (even byte), lsb (odd byte), +address short, -address short | the RAM test's fault messages |
| W8 | 0xCE60, 0xCEE8 | test mode | DESTROYS PRESETS Enter = OK; PANEL TEST Data: Vol:; CALIBRATE VOLUME Min: Max: | the NV RAM test's warning ([G5](#G5)), the panel test, and a volume-knob calibration beside it (inferred: part of the panel test) |
| W9 | 0xD212 | test mode | G-Chip Test, H-Chip Test, SOUND ROM, Bank A, Bank B | the sound-chip and sample-ROM tests ([G2](#G2), [hardware C6, C7](https://wiki.jamtronix.com/orbit-9090/hardware/index.md#C6)) |
| W10 | 0x2110 | menu | DEMO SEQ  1  2  ENTER=Stop >=Nxt | the demo screen ([menu-map S81](https://wiki.jamtronix.com/orbit-9090/menu-map/index.md#S81)) |
| W11 | 0x9DA2, 0xA16C | menu | User Presets, Factory Presets, Tuning Table, Prog/Preset Map, Master Settings, User Beat Data; Equal, Just C, Vallotti, 19-Tone, Gamelan, User | names of the unit's data sets; the tuning choices |
| W12 | 0xDFD2, 0xE0D6 | errors | Fatal Error!, bad currentmenu | internal error messages |

## Boot sequence

| ID | Step | What happens | Tag |
|---|---|---|---|
| B1 | Reset | starts at 0x2980 | code |
| B2 | Diagnostics check | reads row 2 of the button matrix; **if both of its buttons are held**, jumps to the diagnostics menu (0x5E70) instead of booting. Row 2 holds scanned buttons 3 and 4, and 4 is the remote panel's Cursor, so the two are very probably **both cursor buttons**: the same entry E-mu's Proteus 2000 family is reported to use | code; inferred (which buttons); untried |
| B3 | LCD | HD44780 initialisation (38, 0C, 06, 02, 01) and 7 custom characters loaded into the character RAM | code |
| B3a | Settings check | adds up the program map and compares it with the sum kept at 0xFFC8D8. **If they differ, the master settings, Beats settings, program map, per-channel state, user beat settings and all 28 Songs are reset to the factory values below** (0x32B6). User presets are not touched by that reset | code |
| B3b | RAM probe | writes and reads back 128 words at 0xFF2000. If they hold, the model byte is 2 and there are 256 user presets (640 presets in all); if not, 0 and 64 user presets (192 in all). Inferred: this tells a unit with the full RAM from one without | code; inferred (purpose) |
| B4 | Running | the OS; a crash shows "* SYSTEM ERROR * pc=" with the address | code |

**The diagnostics menu** ("DIAGNOSTICS"), as read from the code; nothing here has been run [code]. Expect to leave it
by switching off.

All rows: code (V2.00; nothing run), unless a row says otherwise.

| ID | Item | Needs | Safe for user data? |
|---|---|---|---|
| G1 | 3 Panel, 4 LCD | someone pressing buttons and looking | yes |
| G2 | 6 Program ROM, 7 G/H/Sound ROM | nothing (self-checks) | yes |
| G3 | 9 MIDI | a cable from MIDI OUT to MIDI IN: it sends bytes 0–127 sixteen times and compares what comes back; without the loop it reports a failure | yes |
| G4 | 10 Freq Response, 11 Channel Test, 12 Audio Return | ears or an analyser on the outputs: they only generate tones (5 Hz–19 kHz, channel by channel); nothing is read back | yes |
| G5 | 5 NV RAM | nothing, but after a pass it runs the factory reset of B3a (as Initialize does): master and Beats settings, program map and Songs go back to factory. **It also replaces all 256 user presets with the factory ones** (0xCE4E calls 0xD7EC) | **no** |
| G6 | 1 Auto Cycle, 2 Auto Test | Auto Test runs RAM, Program ROM, Sound ROM and MIDI in a row, so it needs the MIDI loop and **wipes RAM**; Auto Cycle presumably repeats it | **no** |
| G7 | 8 NV Glitch | not traced | assume no |
| G8 | 13 Initialize | | **no**: that is its job |

Back up user presets, Beats data and Master settings over SysEx before running any of the unsafe ones.

## Factory values

What the reset in B3a (also run by the diagnostics' Initialize) writes [code, 0x32B6 and 0x50448].

All rows: code (the reset at 0x32B6 and 0x50448), unless a row says otherwise.

| ID | Setting | Factory value |
|---|---|---|
| V1 | Master tune, transpose | 0, 0 |
| V2 | Global bend range, velocity curve | 2, 3 |
| V3 | MIDI basic channel, MIDI mode, device ID | 1, Multi, 0 |
| V4 | MIDI Overflow, Mode Change | off, off |
| V5 | Controllers A–D, footswitches 1–3 | CC 1–4, CC 64–66 |
| V6 | Channels | all enabled, program change on for all; volume 127, pan P; program map 1:1 |
| V7 | Beats | mode Factory, tempo 120, beat 0, X-Factor 0, Song Start/Stop on, Beats MIDI Out off |
| V8 | Beats keys | Start 126, Stop 127, Mute 125 |
| V9 | Beats controls | Tempo up/down CC 8/9, X-Factor up/down CC 5/6 |
| V10 | Retrigger, scratch | retrigger channel 16, rate setting 11; pitch-wheel scratch channel 16, amount 10 |
| V11 | User beats 0–99 | each beat's tempo and preset from the ROM beat, X-Factor 0 |
| V12 | Songs 0–27 | the 28 factory Songs (below) |

**The factory Songs** (image 0x506EE, 40 bytes each, the layout of `33` in [midi-documented.md](https://wiki.jamtronix.com/orbit-9090/midi-documented/index.md)
D24). Songs 0–15 each loop one beat forever at its own tempo and X-Factor (Song 0: beat 64, 120 BPM, X −2). Songs
16–27 play a beat two to five times at different X-Factors or tempos, then go back to event 0 forever (Song 16:
beat 58 at X −12, −17, −12, −16; Song 21: beat 88 four times at 156 BPM, once at 78, twice at 156). Every Song ends
in a Stop event [code].

## Firmware update

| ID | Topic | Detail | Tag |
|---|---|---|---|
| U1 | Route | **chips only**: there is no flash and no software update path. V1 → V2 was E-mu's EPROM kit 9095, fitted by the owner | documented; reported (kit) |
| U2 | Undo | keep the original EPROMs: putting them back restores the unit | inferred |
| U3 | Checksum | the low byte of the sum of every byte in the image (length from 0x144) must equal the byte at 0x140; it holds on V2.00. **Only the diagnostics check it** (Program ROM and Auto Test); the boot does not. So a modified image would boot as long as the hardware takes it, and needs only that byte adjusted for the diagnostics to pass | code |
| U4 | Sample ROM | separate (the 8 MB card); unchanged between V1 and V2 | documented |

## Ghidra quick start

For your own session on your own copy of V2.00 ([R1–R3](https://wiki.jamtronix.com/orbit-9090/sources/index.md#firmware-builds-read)). The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/orbit-9090/ghidra-labels.csv) (25 routines, tables, RAM and I/O addresses; all 25 import once the J3 blocks
exist), loaded by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)). Its two RAM labels are
at the `0xFFFFxxxx` addresses the code uses (J6).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the two 262,144-byte EPROM dumps of V2.00 ([R1, R2](https://wiki.jamtronix.com/orbit-9090/sources/index.md#firmware-builds-read)), interleaved byte by byte, U23 ("MSB") as the even byte first: the 524,288-byte image R3, whose SHA-256 is in [sources.md](https://wiki.jamtronix.com/orbit-9090/sources/index.md#firmware-builds-read) ([F1](#F1)) | code |
| J2 | Language | Ghidra's built-in `68000:BE:32:default`, raw binary loader, base 0 | code |
| J3 | Memory blocks | ROM: the image at `0x000000`–`0x07FFFF`. Uninitialised: I/O `0x600000`, 0x1000 bytes ([A2–A10d](https://wiki.jamtronix.com/orbit-9090/hardware/index.md#memory-map)); the G-chip `0x800000` and the H-chip `0xA00000`, 0x10000 each; RAM `0xFFFF0000`–`0xFFFFFFFF` (J6) | code |
| J4 | Entry points | the vector table at 0: initial stack `0xFFFFFE`, reset `0x2980`; interrupts 65 `0x2D0A` (slow tick), 66 `0x3688` (fast tick), 70 `0x703C` (MIDI out), 71 `0x6F28` (MIDI in) ([interrupts](https://wiki.jamtronix.com/orbit-9090/hardware/index.md#interrupts)) | code |
| J5 | Where to start | the SysEx handler `0x79EE` and its command table `0x7A42`; the button scan `0x6B60` and matrix read `0x6AB4`; the LCD routines `0x3012` / `0x3022` and the changed-character update `0x2EDC`; the diagnostics menu `0x5E70`; the Beats player `0x2786`; the image layout in [F6](#F6) | code |
| J6 | Traps | the code addresses RAM as `0xFFFFxxxx` (absolute long), which the 68000's 24-bit bus folds onto `0xFFxxxx`: the pages give the 24-bit form, so put the RAM block at `0xFFFF0000` for the references to land. Below `0x10800` most code is hand-written assembly whose MIDI parsing yields per byte (a subroutine saves its return address and resumes on the next byte), which the decompiler cannot follow: read the listing there. Some handlers are installed by address into RAM slots and never called directly (the panel-mode button handlers `0x6C14`–`0x6C76`), so auto-analysis misses them; disassemble them by hand. The parameter descriptors at `0x9528`–`0xA55F` hold runs of code pointers: a jump-table scan there makes false functions | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Confirm the diagnostics entry on a unit (which two buttons), using only the safe items |
| Q3 | V1's image: not read |
| Q4 | The sound chips' part numbers and register meanings (their addresses are in hardware.md; no schematic found) |
| Q5 | What "8 NV Glitch" does |
