# SP-12: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Program | 24 KB in EPROMs on the main board; owners describe an OS upgrade as two chips | 2.3 (the owner's manual's version), 2.4 (by May 1986), 2.6. The 2.6 read here: a 16 KB image at `0x0000` and an 8 KB image at `0x4000`, reporting Vers 2.6 1/20/87 ([R1, R2](https://wiki.jamtronix.com/sp-12/sources/index.md#firmware-builds-read), code) | documented ([owner's manual](https://web.archive.org/web/20061008234008/http://www.emulatorarchive.com/assets/PDF/SP-12%20User%20Manual.pdf)); reported ([Electronics & Music Maker, May 1986](https://www.muzines.co.uk/articles/emulator-sp12-updates/1684); [SP-1200 owners' forum](https://www.tapatalk.com/groups/sp1200/sp-12-os-upgrade-t1187.html)) |
| V2 | Debug EPROM | E-mu's service chip, fitted in place of IC114. The image read is a 27C256 (32 KB) holding one 16 KB program twice, with a 1987 copyright ([R3](https://wiki.jamtronix.com/sp-12/sources/index.md#firmware-builds-read)) | 1.6 (the service manual's); 1.8 (the image read reports Diagnostic 1.8) | documented ([service manual](https://web.archive.org/web/20240702212643/https://www.theemus.com/documentation/sp12/SP12_Service_Manual.pdf)); code (the image) |
| V3 | Factory sounds | six sound ROMs | — | reported ([R-Massive](https://zine.r-massive.com/?p=5771)) |

Whether 2.3 is the version of the manual or of the software it describes is not stated (inferred: the latter).

## Interesting strings

From OS 2.6 ([R1, R2](https://wiki.jamtronix.com/sp-12/sources/index.md#R1)) and the debug EPROM ([R3](https://wiki.jamtronix.com/sp-12/sources/index.md#R3)); curated, not every string. OS
addresses are CPU addresses (EPROM A at `0x0000`, EPROM B at `0x4000`, [J3](#J3)); debug EPROM addresses are file
offsets in its first copy. Display texts are 16-character lines.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x001D | credit | (c) 1985 E-MU SYSTEMS INC. | the OS's copyright line |
| W2 | 0x20AF | version, date | Vers 2.6 1/20/87 | the OS version and its date, 20 January 1987 ([V1](#V1)) |
| W3 | 0x0FF2 | status | Turbo | the extra-memory (Turbo) option's word ([U2](#U2)) |
| W4 | 0x045D | errors | SoftwareError, Write Protected, Drive Not Ready, Disk Error #, NoDisk Connected … Verify MISMATCH | the cassette and disk messages |
| W5 | 0x31C0 | menu | Set-up Function?, Multipitch, Multilevel, Exit Multi Mode?, Dyn Buttons?, Save Current Mix … Midi Parameters, Decay/Tuning | the SET-UP functions ([menu-map S3](https://wiki.jamtronix.com/sp-12/menu-map/index.md#S3)) |
| W6 | 0x4858 | menu | 11 Catalog Funcs, 12 Clear All Mem, 13 Mem Remaining, 14 Write SMPTE, 15 Clear Snd Mem … 20 DK/Tune Range | the catalogue of special functions ([menu-map S4](https://wiki.jamtronix.com/sp-12/menu-map/index.md#S4)) |
| W7 | 0x559D | parameters | Sync: Internal, MIDI, SMPTE, Click … Click Divisor, SMPTE Rate:, SMPTE Start: | the sync choices |
| W8 | 0x0007 | credit | (c) 1987 E-MU SYSTEMS INC. | debug EPROM: its copyright line ([V2](#V2)) |
| W9 | 0x1093 | test mode, version | Diagnostic 1.8, Enter Test # | debug EPROM: its version and the prompt for a test number ([B3](#B3)) |
| W10 | 0x01C7 | test mode | Testing Memory, Testing TurboMem, Mem Test Fail @ … Bad? | debug EPROM: the memory test at start ([B2](#B2)) |
| W11 | 0x0325 | test mode | Button Test, play 1 … play 8, record, mix/step … cass/disk, set-up … nine | debug EPROM: the button test, naming each panel key ([B4](#B4)) |
| W12 | 0x0D1D | test mode | NV Ram Test Pattern…, To Test NV RAM Power Off, NV RAM Test: OK, Writing NV RAM, Trim RT1 To 800 | debug EPROM: the battery-backed memory test, which writes that memory, and the DAC trim ([B4](#B4)) |

## Boot sequence

The program runs from EPROM, and sequences and user sounds are kept in battery-backed RAM, so the unit starts with
the last state (documented). No key held at power-on is documented or reported, and no test or service menu was found
in 2.6 (code).

| ID | Step | Tag |
|---|---|---|
| B5 | reset at `0x0000` writes `0x78` to port `0x88` and jumps to `0x0ECE` | code |
| B6 | `0x0ECE` sets the stack to `0x6200`, clears RAM from `0x6200` to `0x652C`, selects interrupt mode 2, sends the SIO's set-up to ports `0x51` and `0x53` with the SIO vector base `0x40`, and writes the CTC vector base `0x50` to port `0x48`; the vector table is at `0x0040` | code |

### The debug EPROM

| ID | Step | Tag |
|---|---|---|
| B1 | fitted in IC114, it runs on the fewest parts it can: the Z80, the EPROM, two decode chips, reset and clock circuits and one regulator | documented |
| B2 | flashes all LEDs three times, tests the sequence memory (an asterisk marks the expansion memory) and reports errors | documented |
| B3 | then asks for a test number, two digits | documented |
| B4 | tests: 01 buttons, 02 sliders, 03 display, 04 LEDs, 05 CTC, 06 SIO, 07 sound memory, 08 metronome, 09 footswitches, 10 MIDI, 11 cassette, 12 SMPTE, 13 sound and data bits, 14 battery-backed memory, 15 DAC trim, 16 dynamic buttons, 17 disk and SMPTE; ENTER leaves a test | documented |

All rows: [E-mu, SP-12 service manual 1.1](https://web.archive.org/web/20240702212643/https://www.theemus.com/documentation/sp12/SP12_Service_Manual.pdf).

The image read ([R3](https://wiki.jamtronix.com/sp-12/sources/index.md#firmware-builds-read)) names these tests in its texts: memory and Turbo memory, buttons,
lamps, CTC read/write and interrupt, SIO read/write, sound memory, footswitches, cassette, SMPTE, select output, NV RAM
(it writes a test pattern to the battery-backed memory) and disk/SMPTE; its button test names the panel keys one by one (code).
Its test routines are not decoded one by one. Run the NV RAM test only on a unit whose sequences and sounds are backed
up (inferred from the test writing that memory).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | replace the program EPROMs; there is no loader | documented; reported ([SP-1200 owners' forum](https://www.tapatalk.com/groups/sp1200/sp-12-os-upgrade-t1187.html)) |
| U2 | the Turbo kit adds static RAMs and a PAL; software 2.x knows the extra memory | documented; the software link inferred |
| U3 | E-mu's Riley Smith designed a modification that lets the sample input trigger sounds; the new software carries what it needs | reported ([Electronics & Music Maker, May 1986](https://www.muzines.co.uk/articles/emulator-sp12-updates/1684)) |

## Ghidra quick start

For your own session on your own copies of the 2.6 images ([R1, R2](https://wiki.jamtronix.com/sp-12/sources/index.md#firmware-builds-read)); we publish no
image. Labels: [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/sp-12/ghidra-labels.csv), loaded by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py)
([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)). The names are our own.

| ID | Row | What to do |
|---|---|---|
| J1 | Image | 2.6: EPROM A, 16,384 bytes, SHA-256 `b4d41b30b9031192f4809b44c4c0d3298876800a31a1dfeb01492c8ce5c7ac47`, and EPROM B, 8,192 bytes, `ba78256303dca5901def08fce52453589fbea7785c6d9ab937040c544535d4e1`; join them A then B into one 24,576-byte file, or load each as its own block (code) |
| J2 | Language | `z80:LE:16:default`, built into Ghidra, raw binary (code) |
| J3 | Memory blocks | EPROM A at `0x0000`–`0x3FFF`, EPROM B at `0x4000`–`0x5FFF`; RAM for the work variables at `0x6200`–`0x65FF` (where RAM begins, and where the battery-backed and sound memory sit, is not traced); I/O space `0x00`–`0xFF` for the ports in [hardware.md](https://wiki.jamtronix.com/sp-12/hardware/index.md#memory-map) (code) |
| J4 | Entry points | reset `0x0000` to `0x0ECE` ([B5, B6](#B5)); interrupt mode 2 with I = `0x00`, vectors at `0x0040`: SIO `0x0040`–`0x004F` (MIDI receive `0x16FD`, transmit `0x163C`), CTC `0x0050`–`0x0057` (code) |
| J5 | Where to start | the MIDI parser `0x173E` with its byte fetch `0x1721`, the note table `0x18A1` and the mode handler `0x1632` ([U1](https://wiki.jamtronix.com/sp-12/midi-undocumented/index.md#U1)); the RAM it uses at `0x64A9`, `0x65EC`, `0x65ED`; all in [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/sp-12/ghidra-labels.csv) (code) |
| J6 | Traps | EPROM A calls into B often (over 250 times), so load both before analysing. Status-affects-vector is on, so each SIO interrupt has its own vector: follow the table, not a single handler. The debug EPROM ([R3](https://wiki.jamtronix.com/sp-12/sources/index.md#firmware-builds-read)) is a separate program for the same socket, with its 16 KB repeated in a 32 KB chip; it is not covered by the labels (code) |

## Open questions

| ID | Question |
|---|---|
| Q1 | The full list of software versions and their dates |
| Q3 | What 2.6 changed |
| Q4 | What debug EPROM 1.8 changed from the service manual's 1.6 |
