# Oberheim DPX-1: boot and firmware

## Firmware images

The whole program is in two 28-pin EPROMs, 27256 or 27512 by a jumper (documented: schematic 2114, sheet 2); there is no loader. Versions, from the service manual's engineering change
orders (ECOs) and the 2.1/2.2 addendum:

| ID | Version | What changed | Kit, ECO | Tag |
|---|---|---|---|---|
| V1 | 1.0 | first release; EPROMs "DPX 1.0 H" and "DPX 1.0 L" | — | documented |
| V2 | 1.1 | update | kit 770106 | documented |
| V3 | 1.3 | fixes and three new features (described in addendum 950083, not seen) | ECO 1108, kit 770109 | documented |
| V4 | 1.4 | fixes to 1.3 | ECO 1113 | documented |
| V5 | 1.5 | named in ECO 1117 as one a unit may run before 2.2 | — | documented |
| V6 | 2.1 | Akai S900 disks, HDX-20 hard disk, filter brightness, a larger sample dump implementation | — | documented |
| V7 | 2.2 | CD-ROM interface, individual voice outputs, disk writing, MIDI echo, transposes, S900 improvements, fixes | ECO 1117 (22 Jan 1988), kit 770114 | documented |

The addendum says 2.1 includes much of 1.3, 1.4 and 1.5, so a unit updated from 1.0 or 1.1 gets all of it new
(documented).

## Image format

| ID | Item | Value | Tag |
|---|---|---|---|
| F1 | Layout | a plain 68000 program, big-endian: the H EPROM holds the even bytes (the high byte of each word), the L EPROM the odd ones; interleaved, 2.2 is 128 KB (two 27512s) and 1.4 64 KB (two 27256s) | code |
| F2 | Load address | `0x400000`; the stack and reset addresses at the start are `0x00001e8c` and `0x0040054e` | code |
| F3 | Start-up table | the bytes from `0x08` to `0xBF` are not vectors but a run-length-packed image of start-up RAM (a count, a flag, 0 for a fill, and data); the reset code unpacks it and builds the working vector table in RAM at 0 | code |
| F4 | Markings | `(C)1988,ECC DEVELOPMENT` at `0x4000cc`; no symbols, file names or assertion texts (849 strings in all), so the program is read by its structure | code |
| F5 | Integrity check | none found on the program itself: no checksum or signature test of the EPROMs | inferred (none seen in the read) |

## Interesting strings

From software 2.2 ([B1](https://wiki.jamtronix.com/dpx-1/sources/index.md#firmware-builds-read)), the two EPROMs interleaved; curated, not every string.
Addresses are the 68000's, at base `0x400000`. The display has two characters, so its words are not stored as text;
these are the image's few readable strings. Some are stored a second time with every character doubled
(`((CC))11998888…`), which reads as plain text in either EPROM on its own (inferred).

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x4000CC | credit, date | (C)1988,ECC DEVELOPMENT, LOS ANGELES CA, USA | the copyright line, just after the start-up table ([F4](#F4)) |
| W2 | 0x4000F8 | credit | YO-HO! YO-HO!(A PIRATE'S LIFE FOR ME) | a joke line before the credits |
| W3 | 0x40011D | credit | DPX-1 SOFTWARE BY: JIM LETTS, CAROL NAKAHARA, CHRIS PETTUS, RANDY PICOLET AND KEN YAPKOWITZ. | the software credits |
| W4 | 0x400179 | credit | DPX-1 HARDWARE BY: MARTIN CHANEY, IRA FRANK, JIM LETTS AND TO | the hardware credits; the text stops at two zero bytes, then `OBERHEIM.HI, MOM!` follows |
| W5 | 0x4087F8 | credit, date | Author: Wizard Ken -- 1986 | a routine's author line, with a doubled copy |
| W6 | 0x40874E | other | EQUENTIAL1985 | a fragment, perhaps of a Sequential 1985 marker (inferred) |
| W7 | 0x4123D6, 0x4152A6 | version | (c)1987 Oberheim/ECC, (c)1987 Oberheim/ECC DPX-1 | the second is the text an Oberheim-format disk must carry in its first sector ([file-formats G10](https://wiki.jamtronix.com/dpx-1/file-formats/index.md#G10)) |
| W8 | 0x400815 | errors | ---Undefined Routine--- | shown when an unused vector is taken (inferred) |
| W9 | 0x400887 | errors | !!! WATCHDOG TIMED OUT !!! | a watchdog fault message |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | At switch-on the drives are tried, the 3.5" first, then the 5.25"; with neither holding a disk the display shows `nd` | documented |
| B2 | With no disk loaded, **patch 01 plays a sawtooth from ROM and 02–04 sine waves**: Oberheim's own test of the outputs after an upgrade | documented ([service manual](https://audiopro.r-massive.com/Oberheim/DPX/Oberheim%20DPX-1%20Service%20Manual.pdf)) |
| B3 | Volume (CC 7) starts at full from 2.2 | documented |
| B4 | The software version is shown under EXTENDED FUNCTIONS | documented |
| B5 | No power-on key combination is documented or reported; the code has one, for the service menu ([B7](#B7)) | documented; reported (none in [Sound On Sound](https://www.muzines.co.uk/articles/oberheim-dpx1-sample-player/2478) or the owners' pages); code (B7) |
| B6 | At reset a start-up latch makes the EPROMs answer at every address (RAM is disabled), so the 68000 reads its vectors from them; the first access to the EPROMs' own block at `0x400000` clears it and work RAM appears at 0 | documented (schematic 2114: the START latch and U308); inferred (the sequence) |
| B7 | **Service menu at power-on.** The reset code reads the front-panel key latch (`0xFF9C01`); if it reads `0x44` (ASCII `D`: bits 2 and 6) it enters a service menu of 16 numbered tests instead of starting normally ([menu-map.md](https://wiki.jamtronix.com/dpx-1/menu-map/index.md#service-tests)). The service code reads those two bits as separate keys, so two keys held together probably give that value; which keys is not known ([Q4](#Q4)) | code; inferred (two keys) |
| B8 | Otherwise the reset code unpacks start-up RAM ([F3](#F3)), runs its start-up routines and starts the player; leaving the service menu takes the same path | code |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Swap both EPROMs, H in U413 and L in U310; meant for an authorised service centre, and installing it yourself voided the warranty | documented |
| U2 | Going to 2.2 from anything but 2.1 (that is, from 1.x) also needs a jumper by C409 moved | documented (ECO 1117) |
| U3 | 2.1 or 2.2 must be in before the CD-ROM / voice outputs kit; the earliest units also need a 13-conductor cable added to the analogue board (kit 770107) | documented |
| U4 | No third-party firmware is known | reported (none found) |
| U5 | The board takes 27256 or 27512 EPROMs, chosen by a jumper on pin 1 (+5 V for the 27256, CPU address line A16 for the 27512): up to 128 KB of program without changing the board | documented (schematic 2114, sheet 2) |

## Custom firmware

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | Feasibility | the program is plain 68000 code in socketed EPROMs with no check on it ([F5](#F5)), and Ghidra reads it cleanly; a new build would have to reproduce the start-up RAM table, the disk-transfer routines the program copies into RAM, the voice-engine timing and the format loaders. Possible to study, a large job to build; none is known | inferred |

## Ghidra quick start

For your own session on your own copy of 2.2 ([B1](https://wiki.jamtronix.com/dpx-1/sources/index.md#firmware-builds-read)). The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/dpx-1/ghidra-labels.csv) (16 routines, tables, RAM and I/O addresses), loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | 2.2's two 27512 EPROMs ([B1](https://wiki.jamtronix.com/dpx-1/sources/index.md#firmware-builds-read)), interleaved byte by byte, H as the even bytes and L as the odd ([F1](#F1)): 131,072 bytes, SHA-256 in sources.md | code |
| J2 | Language | Ghidra's built-in `68000:BE:32:default`, raw binary loader, base `0x400000` | code |
| J3 | Memory blocks | the image at `0x400000`–`0x41FFFF`; uninitialised: work RAM `0x000000`–`0x03FFFF`, the drive and jumper port at `0x200000`, sample memory `0x800000`–`0x8FFFFF`, and the I/O the code uses at `0xFF8000`–`0xFFFFFF`; for the two labels at the schematic's addresses (`0xE01000`, `0xE01400`), a block at `0xE00000` too ([memory map](https://wiki.jamtronix.com/dpx-1/hardware/index.md#memory-map-as-the-22-code-uses-it)) | code |
| J4 | Entry points | the first long is the stack (`0x1e8c`), the second the reset address `0x40054e`; the MIDI receive interrupt `0x40f996`; the rest of the vector table is built in RAM at 0 at boot, so other handlers are found from the reset code | code |
| J5 | Where to start | the reset code `0x40054e` and its service-menu branch to `0x41419e` (test table `0x415246`); the MIDI receive interrupt `0x40f996`; the SysEx entry `0x40fc4c` and its six format detectors `0x4038fc`; the channel-mode table `0x40f958` and the system-message table `0x40f938`; the preset reader `0x40763c` | code |
| J6 | Traps | the bytes from `0x08` to `0xBF` are a packed start-up RAM image, not vectors: don't let the loader make code of them ([F3](#F3)); the code writes some I/O in a `0xFFFF…` form as well as `0x00FF…` (the 68000 ignores the top byte), and those references fall outside a block at `0xFF8000`: read them as the same registers; no symbols or assertion texts, so the strings and the I/O references are the way in | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Which versions other than 1.4 (27256s) and 2.2 (27512s, [F1](#F1)) ship on which size; whether the jumper ECO 1117 moves by C409 is the board's 27256/27512 jumper (not stated in either document) |
| Q2 | How the unit tells the HDX-20 and the CD-ROM drive apart from a floppy |
| Q3 | What 1.5 changed |
| Q4 | Which front-panel keys, held at power-on, make the key latch read `0x44` and open the service menu |
