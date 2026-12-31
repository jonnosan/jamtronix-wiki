# Roland MKS-70: boot and firmware

## Firmware images

ROM A 1.08 was read for this folder (32,768 bytes, the same as MAME's mks70 set; [sources](https://wiki.jamtronix.com/mks-70/sources/index.md#R1)); ROMs B and C were
identified but not disassembled. Roland never published an image; Vecoven publishes his own firmware as SysEx files on his
site's download page, not linked here because it links the image files.

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | ROM A, assigner program, 32 KB | assigner board IC6, seen at 8000–FFFF | 1.03, 1.08 (the last Roland); JX-10 2.00, 2.10, 2.30 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jx8p.cpp), [llamamusic](https://llamamusic.com/super-jx/ROMs.html)) |
| V2 | ROMs B and C, sound board programs, 16 KB each (JX-10 8 KB) | one on each sound board, IC1, seen at 0000–3FFF by the 8031 | 1.02 and older (stuck notes reported); 1.03 to 1.06 the same data, B and C differing from each other | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jx8p.cpp), [llamamusic](https://llamamusic.com/super-jx/ROMs.html), [Vecoven FAQ](https://www.vecoven.com/superjx/superjx/faq.html)) |
| V3 | JX-10 2.30 "tone edit" | ROM A | a third-party patch of 2.30 that lets tones be edited by SysEx, by Colin Fraser; carried by MAME | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jx8p.cpp), [Colin Fraser](http://www.colinfraser.com/jx10/jx.htm)) |
| V4 | µPD7538A display controller | assigner board, mask ROM | not dumped | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jx8p.cpp)) |

### Vecoven firmware

Frederic Vecoven rewrote the assigner program from scratch, using an emulator of his own to study Roland's code, and
modified the sound board program (reported: [Vecoven, history](https://www.vecoven.com/superjx/superjx/history.html)).

| ID | Build | Where it goes | What it is | Tag |
|---|---|---|---|---|
| W1 | 3.00–3.15 | an EPROM in place of ROM A | the rewritten assigner: per-tone SysEx IPR, tone CCs (3.02), both tones at once, odd/even note filtering for two MKS-70s (3.04), 16-bank cartridges (3.05), GU280 display (3.11), MKS-70 arpeggiator (3.14) | reported ([release notes](https://www.vecoven.com/superjx/superjx/release.html)) |
| W2 | 3.16–3.24 | the flash module (3.17, 3.20–3.22 also EPROM) | 16 or 32 banks in flash, MIDI updates; JX-8P tone import (3.18, bootloader 1.02) | reported ([release notes](https://www.vecoven.com/superjx/superjx/release.html)) |
| W3 | 4.00–4.18 | ROM A or flash, with the PWM kit: DS80C320 CPUs and new ROMs B and C on the sound boards | pulse-width modulation, new envelopes and LFO; from 4.07 runs without the PWM daughter boards but still needs the new CPUs and ROMs | reported ([release notes](https://www.vecoven.com/superjx/superjx/release.html), [Vecoven FAQ](https://www.vecoven.com/superjx/superjx/faq.html)) |
| W4 | Bootloader 1.00, 1.02 | flash module | receives the application over SysEx; 4.12 needs 1.02 | reported ([release notes](https://www.vecoven.com/superjx/superjx/release.html)) |
| W5 | 3.24 display echo (r3–r8) | flash module, application only | [houtson/mks-70_control](https://github.com/houtson/mks-70_control)'s experimental patch of Vecoven 3.24: sends the display as SysEx; not a Vecoven release | reported |

Listed on [altstrument](https://altstrument.org/devices/roland-mks-70/) (Vecoven Super JX and three editors) and, for
the keyboard, [altstrument's JX-10 page](https://altstrument.org/devices/roland-jx-10/); the
[awesome list](https://github.com/Lapin/awesome-music-gear-firmware#roland) has no Super JX entry (both searched 28 Dec
2026).

## Interesting strings

From ROM A 1.08 ([R1](https://wiki.jamtronix.com/mks-70/sources/index.md#R1)); curated, not every string. Addresses are CPU addresses, file offset + `0x8000`
([J3](#J3)). The long messages are 32-character blocks, two display lines of 16, stored back to back with no
terminator, so a row's address is the start of its block; the tone-parameter names are 10-byte fields and the
short messages 16 characters with two bytes between each. Rows use X because W is taken by the Vecoven table.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| X1 | 0xEC92 | version | ******  ROLAND  MKS-70  ******** | the sign-on ([B1](#B1), [B3](#B3)) |
| X2 | 0xECD2, 0xECF2 | credit | PROGRAMED  BY  TAKAHARU  FUKUI; 89/ 6/ 7 VER 1.08 ( GALLEY     ) | the programmer's credit, and the build line: version 1.08, dated 7 June 1989 (the date order is inferred); `VER 1.08` is the sign-on's version ([B3](#B3)); one of the power-on credit screens ([X4](#X4)) |
| X3 | 0xED12, 0xED32 | credit | THANKS  ERIC & ADRIAN; FU-25B MAKOTO | thanks, in two more blocks |
| X4 | 0xED52, 0xED72 | credit | MIDI SOUND MODULE ROLAND  MKS-70; DESIGNED  BY  YOSHIAKI  HAYASHI; HARDWARE  BY  YOSHIHIRO  TANAKA; SPETIAL THANKS TO MIHOKO ASAKURA | the product line and the design, hardware and thanks credits; shown by front-panel buttons held at power-on: reset (`0xC136`) reads the panel ports `0x4000`–`0x4002` and a dispatcher (`0xC19C`) picks a credit screen, drawn at `0xEC04`; which buttons is not known |
| X5 | 0xEDD2 | credit | HELLO  I'M SUPER JX SOUND MODULE | a greeting screen, one of the power-on credit screens ([X4](#X4)) |
| X6 | 0xEDF2 | status | *******  BEND RANGE 12   *******, *******  BEND RANGE  2   ******* | two bend-range banners; what shows them: entry not found (inferred) |
| X7 | 0xEC32, 0xEC72 | menu | COPY CARTRIDGE TO INTERNALMEMORY; COPY INTERNALMEMORY TO CARTRIDGE; MASTER TUNE         A=     HZ | cartridge copy prompts and the master tune page |
| X8 | 0xEA54 | status | WRITE  TONE, LOAD  COMPLETE, INSERT CARTRIDGE, MEMORY PROTECTED, MEMORY  ERR, MIDI  BULK DUMP, MISMATCH, BULK DUMP ERROR | short messages for writing, the cartridge and bulk dumps |
| X9 | 0xE41A | parameters | 11 A / B  BALANCE, 12 DUAL DETUNE, 13 UPPER SPLIT POINT … 54 CHASE PLAY SWITCH | the patch edit parameters, numbered as on the panel ([J5](#J5)) |
| X10 | 0xE77D | parameters | 12 CONTROL CHANNEL, 13 PATCH PROG CHANGE, 14 SYSTEM EXCLUSIVE, 22 A PROG CHANGE … 34 B MIDI VOLUME | the MIDI settings |
| X11 | 0xEEE2 | parameters | DCO1 RANG, DCO1 WF, DCO1 TUNE … VCF FREQ, VCF RES … ENV2 KEY, VCA MODE | the tone edit parameters |
| X12 | 0xF10E | voices | PIANO 1, E.GRAND 1, PIANO 3, CELLO SECT, ARCO STRNG … | the factory tones, a name at the head of each tone record ([J5](#J5)) |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | At power-on a message is shown with the outputs muted, then after a few seconds the play display | documented |
| B2 | The sound board's 8031 runs without interrupts but for the serial port: one loop of about 10 ms updates every voice's CVs | reported ([Vecoven, history](https://www.vecoven.com/superjx/superjx/history.html)) |
| B3 | 1.08: the reset vector (`0xFFFE`) points to `0xC000`, which first checks cartridge byte `0x3FFF` for `A5` and jumps to `0x2000` if it finds it ([R4](https://wiki.jamtronix.com/mks-70/midi-undocumented/index.md#R4)); otherwise it sets up RAM and the stack and starts. The sign-on text is `ROLAND MKS-70` and `VER 1.08` | code |

### Power-on keys

Roland's manual documents none. With Vecoven's firmware (reported: [Vecoven FAQ](https://www.vecoven.com/superjx/superjx/faq.html),
[flash manual](https://www.vecoven.com/superjx/downloads/files/SuperJX-flash.pdf)):

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **B** held, flash module | bootloader: a self-test, then `BOOTLOADER READY`; it takes a firmware SysEx file. A runs the application if it is valid; B shows the bootloader and application versions; C the flash ID and CPLD version | the application, when one is sent | reported ([flash manual](https://www.vecoven.com/superjx/downloads/files/SuperJX-flash.pdf)) |
| K2 | **ENTER** held | sets the GU280 display option to off (garbage on the display) | no | reported ([Vecoven FAQ](https://www.vecoven.com/superjx/superjx/faq.html)) |
| K3 | **WRITE** and LEFT held (named for the JX-10) | all settings to defaults; patches and tones kept | settings | reported ([Vecoven FAQ](https://www.vecoven.com/superjx/superjx/faq.html)) |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Roland: replace ROM A on the assigner and, if old, ROMs B and C; on the MKS-70 the sound boards are lifted to reach the assigner | reported ([llamamusic](https://llamamusic.com/super-jx/ROMs.html), [Vecoven's EPROM guide](https://www.vecoven.com/superjx/downloads/files/EPROM_A_REPLACEMENT_MKS70.pdf)) |
| U2 | Vecoven, EPROM: the same swap. Flash module: it plugs into the ROM A socket (pin 1 marked); then K1 and send the SysEx file with about 100 ms between messages | reported ([flash page](https://www.vecoven.com/superjx/flash/flash.html), [flash manual](https://www.vecoven.com/superjx/downloads/files/SuperJX-flash.pdf)) |
| U3 | The bootloader checks the application: a CRC-16 (CCITT-FALSE) over 8000–FFFF, computed in two 16 KB halves, must leave residue zero; update packets carry 32 data bytes in groups of seven with a high-bit byte | reported ([houtson/mks-70_control](https://github.com/houtson/mks-70_control)) |
| U4 | Dump patches and tones before 4.x: 4.x converts tones and 3.x can't read them back | reported ([Vecoven release notes, 4.00](https://www.vecoven.com/superjx/superjx/release.html)) |
| U5 | Development: Vecoven built a USB EPROM emulator and a PIC-based stand-in assigner to work on the sound boards | reported ([Vecoven, history](https://www.vecoven.com/superjx/superjx/history.html)) |

## Ghidra quick start

All rows: code (our reading of ROM A 1.08), unless a row says otherwise.

| ID | Row | Value |
|---|---|---|
| J1 | Image | ROM A 1.08, 32,768 bytes ([sources](https://wiki.jamtronix.com/mks-70/sources/index.md#R1)); ROMs B and C are the sound boards' 8031 programs, not covered by the labels |
| J2 | Language | `HD6301:BE:16:default` from the community [HC11 module](https://github.com/aleph-void/AV-Ghidra-SLEIGH-Motorola-HC11/blob/ghidra-rare/GHIDRA-RARE.md) (it covers the HD6303R), raw binary loader; the sound boards: `8051:BE:16:default`, built in |
| J3 | Memory blocks | ROM A at `0x8000`–`0xFFFF` (address = file offset + `0x8000`); the HD6303's registers and RAM at `0x00`–`0xFF`; cartridge `0x2000`–`0x3FFF`; battery RAM `0x6000`–`0x7FFF` ([A1](https://wiki.jamtronix.com/mks-70/hardware/index.md#A1)–[A7](https://wiki.jamtronix.com/mks-70/hardware/index.md#A7)) |
| J4 | Entry points | vectors at `0xFFF0`: serial (MIDI) `0xACB1`, timer overflow `0xFE4A`, output compare `0xD2FA`, input capture `0xFE55`, IRQ1 (panel scanner) `0xE239`, SWI `0xFE60`, NMI `0xFE6B`, reset `0xC000` |
| J5 | Where to start | the serial interrupt `0xACB1`, the status parser `0xAD0A`, the data dispatch `0xADD9` with its table `0xADE6`, the SysEx parser `0xAE00`, the `4n` handler `0xB036`; the edit-parameter names near `0xE41A` and the factory tone names near `0xF10E`. Labels: [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/mks-70/ghidra-labels.csv) |
| J6 | Traps | `LDAA #$41` at `0x8C02` is an ASCII `A` in a display routine, not the Roland ID (the ID check is at `0xAE0B`); the reset code uses `0x1000`–`0x17FF` with the stack at `0x17FF`, where MAME maps the MB63H149 scanner ([Q5](#Q5)); a flat import of ROMs B and C into Ghidra's 8051 finds no functions until the bytes go in the CODE space |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether Roland's program shows its version on any key combination |
| Q2 | What changed between ROM A 1.03 and 1.08 |
| Q3 | Which MKS-70 button is the FAQ's LEFT |
| Q4 | What a cartridge must hold for the reset hook ([B3](#B3)) |
| Q5 | What sits at `0x1000`–`0x17FF`: MAME maps the MB63H149 scanner there, while the 1.08 reset code puts its stack at `0x17FF` and its MIDI send buffer at `0x1200`–`0x137F` (the scanner may hold RAM, or MAME's map is wrong) |
