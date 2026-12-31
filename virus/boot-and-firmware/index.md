# Access Virus: boot and firmware

## Firmware images

The whole program, both processors' code and the factory presets, is in one 512 KB flash chip, and Access issued
updates as MIDI files of SysEx. No image was read for this folder.

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Virus A OS | flash | OS 1 to 3; 2.5.2 has its own addendum; 2.8 is the newest named | documented (2.5.2); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/access/acvirus.cpp), [The Usual Suspects](https://theusualsuspects.io/technical/osirus-c)) |
| V2 | Virus B, Rack, Classic OS | flash | OS 4.x; from 4.5 separate files for hardware revisions marked S and T on the start-up screen; B 4.9T, Rack 2.1T, Classic 4.9 named | documented (S/T); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/access/acvirus.cpp)) |
| V3 | Virus C, Rack XL OS | flash | OS 5 and 6; C, kc and Indigo share one OS that detects its hardware; 6.5 and 6.6 named | documented (shared OS); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/access/acvirus.cpp)); a later Virus C build, `vc_650g` of 14 Dec 2009, read ([R1](https://wiki.jamtronix.com/virus/sources/index.md#R1); code) |
| V4 | Second part | flash | a separate "second" file carries the ROM sound banks (C and D) and the demo song; a 1024-sound file replaces the demo with more banks | documented |

### Flash layout

| ID | Banks (32 KB each) | Contents | Tag |
|---|---|---|---|
| F1 | 0–2 | 8051 OS code and data; bank 0 always mapped at `0000` | reported ([dsp563c/dsp563c-tools](https://github.com/dsp563c/dsp563c-tools), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/access/acvirus.cpp)) |
| F2 | 3–6 (to 7) | the DSP's boot program and its code and data chunks, from offset `0x18000` | reported ([dsp563c/dsp563c-tools](https://github.com/dsp563c/dsp563c-tools)) |
| F3 | 7, 15 | flash programming routines (more at the end of bank 6, by MAME; in the C 6.6 image bank 6 is DSP image, code); they show "DO NOT TOUCH ME" while writing | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/access/acvirus.cpp)) |
| F4 | 8–14 | factory presets: multis from `0x48000`, singles from `0x50000`; bank 15 begins with flash routines ([F3](#F3)) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/access/acvirus.cpp), [dsp563c/dsp563c-tools](https://github.com/dsp563c/dsp563c-tools), [The Usual Suspects](https://theusualsuspects.io/technical/osirus-c)) |
| F5 | end of the DSP chunks | a version string such as `(C)ACCESS [date][vc_650b]` | reported ([Gearmulator](https://github.com/dsp56300/gearmulator/blob/main/source/axel/virusLib/romfile.cpp)) |

## Interesting strings

From the Virus C flash, OS 6.6 ([R1](https://wiki.jamtronix.com/virus/sources/index.md#R1)); curated, not every string. Addresses are flash offsets: below
`0x8000` that is also the 8051 address; above it, the text is in bank (offset ÷ `0x8000`) and seen at `0x8000` + (offset
mod `0x8000`) when that bank is in ([J3](#J3)). Start-up names are spelt with a space between letters; some developer
messages are in German, translated in the last column.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x3AA96 | version, date | (C)ACCESS [12-14-2009-18:22:54][vc_650g] | the copyright and build stamp after the DSP chunks: build vc_650g of 14 Dec 2009 ([F5](#F5)) |
| W2 | 0x2E | date | 368 14.12.2009 | a second stamp of the same day near the reset code; 368 very likely a build count (inferred) |
| W3 | 0x3E008, 0x3F008 | credit, updater | FlashProgramming AMD 29F040 (c) Joerg Meissner 1999, DO NOT TOUCH ME | the flash writer's credit, in banks 7 and 15, and the screen it shows while writing ([F3](#F3)) |
| W4 | 0x5C31 | version | V I R U S   C, V I R U S    K C, I n d i g o  2, OS 6.6 | the start-up screens of the models sharing this OS, and the version ([B5](#B5)) |
| W5 | 0x625E | debug | ST7066  Sitronix, KS0066   Samsung, unbekannt, Displaytyp: | which display controller was found ("unbekannt": unknown; "Displaytyp": display type) |
| W6 | 0x66AB | test mode | teste EditMode, teste KeyTab, Wert zu klein!, Wert zu gross!, testende, we_jmptab: error … paneltab: error | the edit-mode and key-table tests ("teste": test; "Wert zu klein/gross": value too small/large; "testende": end of test) ([K3](#K3)) |
| W7 | 0xDB56 | test mode | Now: RAM-TEST, Now: KEY-TEST, Press a KEY  !, Release the KEY!, Now: LED-TEST, Now: KNOB-TEST, TEST KNOB!, !! WRONG KNOB !! | the factory tests' screens ([K3](#K3)) |
| W8 | 0xDDCB | updater | OS UPDATE, [STORE] Receive, [STORE]    Send, RECEIVING UPDATE, Wrong bank!, Checksum Error, … This update is copy-protected!, Impossible to load old system! | the SYSTEM UPDATE screens and their errors ([K1](#K1), [U2](#U2)) |
| W9 | 0xE02F | updater | Send which file?, [STORE]   FIRST, [STORE]  SECOND, Enter code ONE … Enter code FOUR, My code is:, Enter your code! | choosing the OS or the second file to send, and a code-entry step; what the codes unlock: entry not found (inferred) |
| W10 | 0xE7A0 | test mode | Show, Tannenbaum, Show Error-Messages, This is disabled for the SHOW | a "Show" item ("Tannenbaum": Christmas tree) and a show mode that disables some functions; entry not found (inferred) |
| W11 | 0xE805 | debug | Test-Buffer..., GlobalBuff-Check, RAM-Bank-Check, VRAM-Test, erwarte Taste..., Habe geschrieben, Habe gelesen:, Schreibe 320KB.. | developer memory checks ("waiting for a key", "have written", "have read", "writing 320KB") |
| W12 | 0xE57F | errors | Schaue nach Keyboard....., keyboard timeout, DSP gibt zurueck:, host startup timeout | start-up faults ("looking for the keyboard", "the DSP returns") |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | The 8051 starts at `0000` in flash bank 0, a jump to its reset routine | reported ([dsp563c/dsp563c-tools](https://github.com/dsp563c/dsp563c-tools)); code (Virus C: reset at `0x5C75`) |
| B2 | It streams the DSP banks through the host port as 24-bit words: a length and an address for a short boot program, which the DSP's built-in bootstrap loads (usually at P:`0100`) and runs | reported ([dsp563c/dsp563c-tools](https://github.com/dsp563c/dsp563c-tools), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/access/acvirus.cpp)); code (Virus C 6.6: the bootstrap program, 0x51 words, at P:`0100`; the loader is in bank 7) |
| B3 | That program takes the rest in chunks of command, address, length: `0` P, `1` X, `2` Y memory, `3` Y split into two 12-bit halves, `4` jump. Each flash bank starts with an index byte that counts down to 0 and two size bytes | reported ([dsp563c/dsp563c-tools](https://github.com/dsp563c/dsp563c-tools)); code (Virus C 6.6: five chunks from bank 3 on, flash `0x18000`, the same container as the TI's DSP image) |
| B4 | Bank 0, with the reset code, is likely part of what an update rewrites; the low 32 KB of program space may be remapped during an update so the writer runs from RAM | the remap is MAME's assumption ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/access/acvirus.cpp)); the bank-0 rewrite and that no separate boot block survives inferred |
| B5 | The start-up screen shows the OS version (and on a B from 4.5, the S or T revision letter) | documented |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **STORE** held at power-on | SYSTEM UPDATE screen: receive an OS (Virus A procedure), or send this unit's OS to another with VALUE +, STORE, STORE, then VALUE + (C, B, Rack) | no; a received OS replaces the old one only when burnt | documented ([Virus A addendum](https://www.virus.info/download/185), [Virus C manual](https://www.virus.info/download/170)) |
| K2 | **LFO 1 SHAPE** held at power-on | system reset, for a unit that behaves oddly | some globals (such as the global channel) reset; programs kept | documented ([Virus C manual](https://www.virus.info/download/170)) |

| K3 | fourteen held keys tested at switch-on, among them K1 and K2 | others start the OS-update screen and the factory tests: a knob test (turn each knob to both ends), a key test (press and release each key), and edit-mode and key-table tests; which panel key starts which is not known | not known | code |

No test or service mode is documented; K3 is from the Virus C's code.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Play the update MIDI file into MIDI In with MIDI clock off; the Virus counts the blocks it receives. On the Virus A, first hold STORE at power-on and press STORE again to arm the receiver; the B and C receive it in normal operation | documented |
| U2 | The data is held in the delay memory and checked; a fault shows RECEPTION FAILED and the old OS stays. Slower playback (about 60 BPM) cures interface overruns | documented |
| U3 | Press STORE to burn the flash; it takes about 30 seconds and must not lose power; the unit resets itself after | documented |
| U4 | A file for another model or hardware revision is refused with an error (B from OS 4.5; the Rack has its own OS) | documented |
| U5 | One Virus can copy its OS into another: K1 on the sender, then STORE on the receiver to burn | documented |
| U6 | No recovery route is documented for a unit that stops booting after a failed burn | inferred (none in the manuals) |

## Ghidra quick start

For your own session on your own Virus C flash image ([R1](https://wiki.jamtronix.com/virus/sources/index.md#R1)). The labels file is [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/virus/ghidra-labels.csv),
a first-pass file for the fixed bank (flash `0x0000`–`0x7FFF`), loaded by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the 512 KB flash (Am29F040B) as read, a plain image; hash in [sources.md](https://wiki.jamtronix.com/virus/sources/index.md#R1) | code |
| J2 | Language | Ghidra's built-in `8051:BE:16:default`, raw binary loader | code |
| J3 | Memory blocks | CODE `0x0000`–`0x7FFF`: flash `0x0000`–`0x7FFF`, fixed. CODE `0x8000`–`0xFFFF`: one 32 KB bank, flash at bank × `0x8000` ([A2](https://wiki.jamtronix.com/virus/hardware/index.md#A2)); load each bank you need as its own program or overlay. Bank 0 is the fixed code, 1 tables, 2 edit-mode code, 3–5 the DSP boot stream, 7 the DSP loader, 9–15 presets | code |
| J4 | Entry points | reset `0x0000` (`LJMP 0x5C75`); the serial (MIDI) interrupt `0x0023` (`LJMP 0x7265`) | code |
| J5 | Where to start | the bank setter `0x1E23` (port P5's top four bits) and its callers, such as `0x7145`, which calls into bank 2; the MIDI parser `0x2712` with its status table `0x2765` and SysEx state table `0x288B`, the SysEx command chain `0x2C23`, the parameter-change handler `0x3185`; the SysEx header check `0x59F4` and byte reader `0x5A57`; the update receiver `0x57AB` with its checksum test `0x5A40` and screen `0x54BA`; the held-key test `0x7068` | code |
| J6 | Traps | the DSP banks (from bank 3, [F2](https://wiki.jamtronix.com/virus/index.md#F2)) hold DSP data: an 8051 disassembly of them looks like code but is not; the parameter SysEx is handled in the fixed bank, not a banked one | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the flash is socketed on any model, and whether a programmer-written image boots unchanged |
| Q2 | Whether any part of bank 0 stays unwritten during an update (a boot block that could receive a new OS after a failed burn) |
| Q3 | What the low nibble of the bank-switch argument does, as [MAME](https://github.com/mamedev/mame/blob/master/src/mame/access/acvirus.cpp) asks |
| Q4 | The 8051's copy-protection mark in an update (Q1 in [midi-undocumented.md](https://wiki.jamtronix.com/virus/midi-undocumented/index.md#open-questions)); the block checksum and bank checks are read ([X4](https://wiki.jamtronix.com/virus/midi-undocumented/index.md#X4)) |
