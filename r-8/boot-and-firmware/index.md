# Roland R-8, R-8M and R-8 MkII: boot and firmware

## Firmware images

Each model's program is on one 128 KB EPROM (27C010) (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_r8.cpp)).
The R-8 2.02 image was read, and the R-8M 1.04 image checked for its start-up; both match the CRC32 of MAME's set, and
their size and SHA-256 are in [sources.md](https://wiki.jamtronix.com/r-8/sources/index.md#firmware-builds-read). Neither is linked: Roland did not issue
them as downloads. The image is the program as the CPU sees it from address `0`, with no header or scrambling (code).

| ID | Model | Version | Date | What changed | Tag |
|---|---|---|---|---|---|
| V1 | R-8 | 2.02 | not found | the newest R-8 build MAME names; what it changed is not documented anywhere found. Its start-up screen shows `Version 2.02` (string at `19C8F`) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_r8.cpp)); code (string) |
| V2 | R-8M | 1.04 | not found | not described; a µPD78213 program that starts at `14EA` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_r8.cpp)); code (start) |
| V3 | R-8 MkII | 1.0.3 | not found | not described | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_r8.cpp)) |

Earlier versions of each are not listed anywhere found.

## Interesting strings

From the R-8 2.02 image ([R1](https://wiki.jamtronix.com/r-8/sources/index.md#R1)); curated, not every string. Addresses are as elsewhere in this folder,
file offsets, which are also the addresses the program sees ([J3](#J3)), written without `0x`. Screen texts are
20-character display lines one after the other; names are fixed-width fields (instruments 8 characters, rhythm
names 8, menu items 9).

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0017E | date | IWA: '88.12.05 11:38 | a build stamp: initials, then a date and time, 5 Dec 1988 (inferred) |
| W2 | 19C01 | version | ROLAND <MODEL R-8>, HUMAN FEEL RHYTHM, <<<<< R-8 >>>>>, Version 2.02 | the start-up screens ([V1](#V1)) |
| W3 | 19C28 | status | INTERNAL RAM CHECK, Check NG., SYSTEM INITIALIZE, Press ENTER., ** KEY PAD CHECK ** LEVEL= | the start-up memory check and the initialise page ([B4](#B4), [K1](#K1)) |
| W4 | 1AE4D | test mode | *** TEST MODE ***, Test ended, Good Bye !! | the test mode's screens ([K4](#K4)) |
| W5 | 1C609 | test mode | ** SWITCH CHECK **, RAM, RAM CARD CHECK, TAPE SYNC IN CHECK, TAPE SYNC OUT CHECK, BIT / OFFSET CHECK, OUTPUT ASSIGN CHECK, PUSH <FOOT SW>, MIDI THROUGH CHECK, OFFSET ADJUSTMENT, OK !!, No Good !! | the test list and its results ([R1](#R1)–[R5](#R5)) |
| W6 | 07333 | test mode | RolandR-8Tst | a name just before the test-mode entry `7343` ([B4](#B4)); what it is used for was not traced (inferred) |
| W7 | 06B7C, 08D42 | status | RolandR-8 | the same name without `Tst`, in the data-dump code (inferred), beside `Now Sending.` at `0861E` |
| W8 | 1B21E | menu | SONG PTN MIDI ASGN CARD UTIL SND PFM FEEL DEF CAN FUNC MAC PAD MLT SCP … EXIT ENTR | the panel key names, 4 characters each, likely for the key checks (inferred) |
| W9 | 19D91 | menu | TX CH, RX CH, NOTE#, … BLK DUMP, INST, DISPLAY, LOAD RAM, SAVE RAM, FORMAT, LOAD ROM, SONG CLR, PTN CLR | the function pages' short names, 9 characters each |
| W10 | 1B790 | errors | Part # overflow., Ptn event full., Empty song., … MIDI error, … No card., Illegal card, MIDI buffer full, … Check sum error, System error | the error messages |
| W11 | 18CA0 | voices | DRY_K1, DRY_K2, WOOD_K1, … 808CLAP, … TAIKO1, … SURF, WHEEL1, REST, CLICK3, CLICK1 | the instrument names, 8 characters in 48-byte records |
| W12 | 1D00A | parameters | JUNGLE, 8BEAT1 … 16BEAT3, DISCO1, … METAL2, SWING1, BOSANOVA, MAMBO, … REGGAE, COUNT, DEMO 0, DEMO 1 | the preset rhythm names, 8 characters each |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the unit comes up in one of the main modes with the battery RAM's contents | documented |
| B2 | an SN-R8 card in a slot is checked at power-on or insertion (the R-8M shows "Checking Card" and takes no SysEx meanwhile) | documented |
| B3 | R-8: the reset vector (`0000`, bytes `92 01`) starts the program at `0192`: interrupts off, port set-up, stack at `FE00` in the CPU's own RAM, memory-expansion mode, timers, every interrupt masked. Most unused vectors also point to `0192` | code |
| B4 | R-8: at `021A` the program reads port 2 (`AND 28H`); with either bit set it records a flag and, after the next set-up calls, branches at `0238` to `7343`, which sets up the MIDI UART and runs the test mode instead of normal start-up (K4). A second check at `0283`–`0294` leads by another flag to `709E` (what it opens is not traced). Otherwise the start-up screens follow (`INTERNAL RAM CHECK`, `SYSTEM INITIALIZE` and the version, text from `19C28`) | code |
| B5 | R-8: no sum or check over the program was found between reset and the start-up screens; a full proof that there is none was not made | code |
| B6 | R-8M: reset vector `14EA`, the same kind of start-up for a µPD78213 (stack at `FE20`) | code |

### Power-on keys

| ID | Model | Keys held at power-on | What happens | Erases | Tag |
|---|---|---|---|---|---|
| K1 | R-8, R-8 MkII | **PAGE + SELECT** | an initialise page; ENTER, then ENTER again at "Are you sure?", restores all data; demo songs, preset copies in user patterns 00–31 and feel patches are set | everything | documented ([R-8 owner's manual](https://cdn.roland.com/assets/media/pdf/R-8_OM.pdf), [R-8 MkII owner's manual](https://cdn.roland.com/assets/media/pdf/R-8MKII_OM.pdf)) |
| K2 | R-8M | **CURSOR ▶ + ENTER** | "INITIALIZE", then ENTER twice restores the factory settings; EXIT leaves without | everything | documented ([R-8M owner's manual](https://cdn.roland.com/assets/media/pdf/R-8M_OM.pdf)) |
| K3 | R-8 MkII | keys not legible in the copy found | the service test mode (below) | user data, on entry | reported ([R-8 MkII service notes, Jan 1993, p. 10](https://www.manualslib.com/manual/4053635/Roland-R-8-Mkii.html?page=10)) |
| K4 | R-8 | keys on port 2 (bits 3 and 5 of the read at `021A`), which keys not traced; not in the owner's manual | the R-8 test mode (below) | not traced | code |

### The R-8 test mode

From the R-8 2.02 code; never run on a unit. Its screens are text in the image: `*** TEST MODE ***` (`1AE4D`), `Test
ended` and `Good Bye !!` (`1AE89`), and a switch-check list from `1C609`.

| ID | Test | What the code shows | Tag |
|---|---|---|---|
| R1 | switch check | `** SWITCH CHECK **` heads the list | code |
| R2 | RAM and RAM card | named `RAM, RAM CARD CHECK` | code |
| R3 | tape sync in and out | named in the list | code |
| R4 | DAC bits and offset, output assign, footswitch, offset adjustment | named in the list | code |
| R5 | MIDI THROUGH | a loop that waits for a byte in the UART's receive buffer and writes it to the transmit buffer (`1C8AD`–`1C8B6`): MIDI IN copied to MIDI OUT | code |

Which items erase the battery RAM is not traced. The list is close to the R-8 MkII's below.

### The R-8 MkII test mode

From the R-8 MkII service notes, first edition, January 1993, as rendered on
[ManualsLib](https://www.manualslib.com/manual/4053635/Roland-R-8-Mkii.html) (reported; the text there is an OCR with
several key names missing). On entry the two-colour LED lights orange; a pass shows "OK!!" with the LED green, a fail
"No Good" with it red. Roland warns that a fault the program can't see may still pass. Leaving: the exit key, "Are you
sure?", the key again, "Completed", and back to normal running.

| ID | Test | What it does | Tag |
|---|---|---|---|
| T1 | 1, MIDI | a loop through MIDI OUT and IN; a note sounds | reported |
| T2 | 2, keys and footswitch | each button in turn sounds the rim shot and shows its name; then the footswitch | reported |
| T3 | 3, pads | each pad shows its pressure and number; fails if one is missed or two are hit together | reported |
| T4 | 4, RAM and RAM card | the two RAMs (ICs 10 and 81) and a card with protect off | reported |
| T5 | DAC bits | four keys play a soft tom, so distortion shows a missing or bridged data line to the PCM54 | reported |
| T6 | 5, volume pedal | an EV-5 or EV-10 in VALUE must reach 0 and 240 | reported |
| T7 | 6, 7, tape sync in and out | the LED follows incoming sync; sync goes out at a set tempo | reported |
| T8 | 8, output routing | a sine to MULTI OUT 1–8 from pads 1–8, to the stereo outputs with pan from pads 9–16 | reported |
| T9 | 9, op-amp offset | trim VR4 with the CPU board open | reported |
| T10 | 10, sound ROM and card | checks the internal ROMs (ICs 30, 31, 82) and an SN-R8-03 card | reported |
| T11 | program version | the LCD shows the program ROM's (IC9) version | reported |
| T12 | DAC MSB trim | VR5, two levels, LED green then red | reported |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | there is no loader: the program is one 27C010 EPROM, so it changes by swapping the chip | inferred from the ROM name in [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_r8.cpp) |
| U2 | a socketed EPROM can be refitted, so a bad update is undone by refitting the old chip; whether the R-8's EPROM is socketed is not stated in anything read | inferred |

## Ghidra quick start

All rows: code (our reading of the R-8 2.02 image), unless a row says otherwise. Ghidra has no 78K/II language, so the
read was done with a disassembler of our own.

| ID | Row | Value |
|---|---|---|
| J1 | Image | R-8 2.02, 131,072 bytes, SHA-256 in [sources.md](https://wiki.jamtronix.com/r-8/sources/index.md#R1); a plain EPROM image, nothing to unpack. The labels file [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/r-8/ghidra-labels.csv) is for this build, in the addresses the program uses; it is also a plain symbol list (address, name, kind, note) for any other tool |
| J2 | Language | no Ghidra or Ghidra-Rare module for the 78K/II. We built a standalone disassembler: MAME's `upd78kd`, `upd78k1d` and `upd78k2d` sources and `disasmintf.h` (from [mamedev/mame](https://github.com/mamedev/mame/tree/master/src/devices/cpu/upd78k)), small shims for MAME's integer types and its `stream_format`, and a `main` that loads the file and calls the `upd78214_disassembler` class (the 78210 shares its register names) over a range; built with `clang++ -std=c++17`. MAME's own `unidasm` with `-arch upd78214` should give the same output (not tried) |
| J3 | Memory blocks | the whole image at `00000`–`1FFFF` (file offset = address); in MAME's map the battery RAM at `20000`–`27FFF` and the LP at `70000`–`7001F` (reported). The program's variables are reached by 16-bit addresses (`6C4F`, `79AB`, `7AC2`, `0046` …) that fall on program bytes in a flat map, and the LCD by an expanded address (`&!C000`): the decode from these to the physical map is not traced, so the labels file gives them in a space of their own, `DATA::` |
| J4 | Entry points | the vector table at `0000`, 16-bit little-endian: reset `0192`; `06` → `AAE2` (sound chip or periodic); `18` → `A565` and `24` → `A998` (timers); `20` → `AA67` (UART error); `22` → `A9BE` (MIDI receive). INTP0 (`04`) points to `0192` |
| J5 | Where to start | the MIDI receive interrupt at `A9BE`; the UART set-up at `A82C` (ASIM `89`, BRGC `85`: 31.25 kbaud); the SysEx parser at `C217` and the RQ1 answer at `93B0`; the start-up key read at `021A` and the test mode's MIDI THROUGH at `1C8AD`; the LCD text writer at `A79C`. Labels: [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/r-8/ghidra-labels.csv) |
| J6 | Traps | the program counter is 16 bits, so code in `10000`–`1FFFF` (the test mode, much of the text) shows branch targets 64 KB lower, as if it ran from `0xxxx`: how that half is switched in is not traced. Text and tables lie between code and decode as nonsense instructions (one example follows `9381`). Many routines are reached by `CALLT` through the table at `0040`–`007F` |

## Open questions

| ID | Question |
|---|---|
| Q1 | The R-8's and the R-8 MkII's test-mode entry keys (the R-8's are on port 2, read at `021A`; the R-8's own service notes were not read), and which test items erase user data |
| Q2 | How an R-8M shows its program version |
| Q3 | Earlier program versions and what each changed |
| Q4 | How the R-8 maps its 16-bit data addresses and the expanded LCD address onto MAME's physical map, and how the upper 64 KB of the program is switched in |
| Q5 | Whether any check of the program exists outside the start-up path read (B5) |
| Q6 | What the second start-up check (`0283`–`0294`, then `709E`) opens |
