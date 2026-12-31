# SP-1200: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Boot EPROM, 8 KB | main board; holds the loader, the diagnostics and the cassette/MidiDisk interface | not known | documented ([service manual](https://archive.org/details/emu-sp-1200-service-manual-1987_202010); [owner's manual](https://archive.org/details/synthmanual-emu-sp-1200-owners-manual)); the contents inferred from F1, F2 |
| V2 | Operating system | on every SP-1200 disk, loaded into RAM at power-on | shown by Special 23 at the end of its list; the manual's example compares 1.2 with 1.0. No list of versions found | documented ([owner's manual](https://archive.org/details/synthmanual-emu-sp-1200-owners-manual)) |
| V3 | Microcode PROM | the microcontroller's fixed timing | not a user update | documented ([service manual](https://archive.org/details/emu-sp-1200-service-manual-1987_202010)) |
| R1 | Reissue main firmware | on the unit; updated from the memory card | 1.01, 1.02, 1.04 (the current one, recommended for all). 1.04 is read here: 24,912 bytes of Z80 code, run from `0x0000` ([R1](https://wiki.jamtronix.com/sp-1200/sources/index.md#firmware-builds-read)) | documented ([Rossum, SP-1200 documentation](https://www.rossum-electro.com/pages/documentation)); the read code |
| R2 | Reissue EEPROM firmware | a separate part, updated only on units that need it | one release, of the same date as 1.04 | documented ([Rossum, SP-1200 documentation](https://www.rossum-electro.com/pages/documentation)); the date inferred from the file names |

Rossum's changes, from its page: 1.01 fixed a wrong "Read Error 43" message where "Select a File" was meant; 1.02 added
switching the filter envelopes off at power-on; 1.04 fixed clicks after truncating the start of a sound, and a
backlight-setting fault (documented: [Rossum, SP-1200 documentation](https://www.rossum-electro.com/pages/documentation)).

## Interesting strings

From the reissue's 1.04 ([R1](https://wiki.jamtronix.com/sp-1200/sources/index.md#R1)); addresses as loaded, from `0x0000`. Curated, not every string.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x003C | version | Main FW Rev 1.04 | the version text |
| W2 | 0x3910 | menu | 11 Catalog Funcs, 12 Clear All Mem, 13 Mem Remaining, 14 Write SMPTE … 29 RcvLegacyBank | the Special functions, from a table of text pointers at `0x39DA` beside their handlers' jump table at `0x3990` |
| W3 | 0x3AE4 | test | Lamp Test | a hidden lamp test with no Special number: its text is printed only by the code at `0x3AAF`, which follows Clear All Memory's confirmation; how a user reaches it was not traced |
| W4 | 0x42AE | updater | Insert Card with newSW,pressENTER, UpdatingSoftware, Cycle Power, 28 UpdateSftware | the update from the memory card ([U6](#U6)) |
| W5 | 0x43A9 | menu | 27 Create Folder, 26 LCD Control, LCD Color, Brightness % | Specials the reissue added |
| W6 | 0x4491 | menu | 29 RcvLegacyBank, Waiting4Transfer, PrsENTERtoCancel | a Special that receives a bank, very probably from an original SP-1200 (inferred from the name) |
| W7 | 0x5433 | errors | ProgramError, Flash Error, Invalid File, No Card Found, Card Swapped, BadCksum | the memory card's error words |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | all LEDs light for a second | documented ([service manual](https://archive.org/details/emu-sp-1200-service-manual-1987_202010)) |
| B2 | the display asks for a disk; inserting one loads the OS from it | documented ([owner's manual](https://archive.org/details/synthmanual-emu-sp-1200-owners-manual)) |
| B3 | a unit showing Insert Disk with a disk in may have no power to the drive; one stuck at Loading Software may have its drive cable reversed | documented ([service manual](https://archive.org/details/emu-sp-1200-service-manual-1987_202010)) |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **SETUP** held at power-on, or pressed before a disk is inserted | the diagnostics in the boot EPROM: twelve tests, stepped with ENTER (see [menu-map.md](https://wiki.jamtronix.com/sp-1200/menu-map/index.md#states)). Safe to switch off in any test | test 12's write/verify choice erases the floppy in the drive | documented ([service manual](https://archive.org/details/emu-sp-1200-service-manual-1987_202010)) |
| K2 | **DISK** held at power-on, or pressed before a disk is inserted | the cassette/MidiDisk interface: loads SP-12 sequences and sounds from cassette (through SMPTE In) or a JL Cooper MidiDisk, then writes them to a formatted SP-1200 disk | the target disk's sequences and sounds, both, even if only one was loaded | documented ([owner's manual](https://archive.org/details/synthmanual-emu-sp-1200-owners-manual)) |
| R3 | Reissue: **TUNE/MIX/MULTI** held at power-on | filter envelopes off on channels 1 and 2 until the next power-on (firmware 1.02 on) | no | documented ([Rossum, SP-1200 documentation](https://www.rossum-electro.com/pages/documentation)) |
| R4 | Reissue: **SYNC** held at power-on | the EEPROM update, confirmed with YES, ENTER, YES | not stated | documented ([Rossum, SP-1200 documentation](https://www.rossum-electro.com/pages/documentation)) |

### Reissue 1.04 start-up (code)

The rows below are from the reissue's 1.04 image. They describe the program the reissue runs, not E-mu's boot EPROM,
which was not read.

| ID | Step | Tag |
|---|---|---|
| R5 | reset at `0x0000`: four NOPs, then a jump to `0x0079` | code |
| R6 | `0x0079` copies 24 bytes from `0x004D` to RAM at `0x6140`, clears `0x6600`–`0x691F`, shows the version text at `0x003C`, sets I = `0x61` (interrupt vectors at `0x6150`, just past the image's end), writes the CTC vector base `0x50` to port `0x48`, and sends the SIO's set-up to ports `0x51` (9 bytes from `0x002F`) and `0x53` (8 bytes from `0x0068`) | code |
| R7 | the image's last 16 bytes, at `0x6140`, begin with the text SPZ0 and are overwritten by R6's copy, so they are a file trailer rather than program; what checks them is not traced | code; their role inferred |
| R8 | none of the boot EPROM's diagnostic or importer texts (K1, K2) is in 1.04, and neither is the "Filter Envs Off" message Rossum describes for 1.02 on (R3); they may be in another part of the reissue, such as the separately updated EEPROM (R2) | code; where they are inferred |

The service manual's troubleshooting table names a bad RAM PAL when neither the OS nor the diagnostics start (documented).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | E-mu units: boot from the new software disk, then DISK 9, answer NO to formatting and YES to Copy Software, and put in each disk to update. Sounds and sequences on them are kept | documented ([owner's manual](https://archive.org/details/synthmanual-emu-sp-1200-owners-manual)) |
| U2 | Formatting (DISK 9, YES) writes the sounds, sequences and software in memory onto the new disk | documented ([owner's manual](https://archive.org/details/synthmanual-emu-sp-1200-owners-manual)) |
| U3 | Recovery: nothing is written to a chip, so any good boot disk brings a unit back (inferred) | inferred |
| U4 | Reissue: copy the firmware file to the memory card's root (removing old ones), then SETUP, 23, 28 (Update Software) and ENTER | documented ([Rossum, SP-1200 documentation](https://www.rossum-electro.com/pages/documentation)) |
| U5 | Reissue: the firmware version shows briefly at power-on and at the end of the Special list | documented ([Rossum, SP-1200 documentation](https://www.rossum-electro.com/pages/documentation)) |
| U6 | Reissue 1.04: Special 28's texts ask for a card holding the new software and ENTER, show the update under way, then ask for a power cycle, or offer a retry | code |

Rossum's firmware files are linked from its [documentation page](https://www.rossum-electro.com/pages/documentation); no image is reproduced here.

## Ghidra quick start

For your own session on your own copy of Rossum's 1.04 file ([R1](https://wiki.jamtronix.com/sp-1200/sources/index.md#firmware-builds-read)); we publish no image.
Labels: [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/sp-1200/ghidra-labels.csv), loaded by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py)
([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)). The names are our own. This is the reissue's program, not E-mu's 1987 software.

| ID | Row | What to do |
|---|---|---|
| J1 | Image | `sp1200fw.bin` from Rossum's `SP1200fw_1_04_240507.zip`, 24,912 bytes, SHA-256 `49d877f6537568bafb0e250192ee239a28cb352bec5e42a99c6f2ca8206da337` (code) |
| J2 | Language | `z80:LE:16:default`, built into Ghidra, raw binary (code) |
| J3 | Memory blocks | the image at `0x0000`–`0x614F`; RAM from `0x6140` (R6 copies over the trailer) to at least `0x691F`; I/O space `0x00`–`0xFF` for the ports in [hardware.md](https://wiki.jamtronix.com/sp-1200/hardware/index.md#memory-map). Where RAM ends and where sound memory sits are not traced (code) |
| J4 | Entry points | reset `0x0000` to `0x0079` ([R5, R6](#R5)); interrupt mode 2 with I = `0x61`, so the vector table is built in RAM at `0x6150` and its handlers must be found from the code that fills it (code) |
| J5 | Where to start | the SIO byte routines `0x4C70` (send) and `0x4C7B` (receive, with a time-out that returns `0xFF`), the sound-dump packet sender `0x4B8C` and handshake sender `0x4CB5`, the display text routine `0x07E9` (reached by `RST 20`); all in [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/sp-1200/ghidra-labels.csv) (code) |
| J6 | Traps | `RST 08`, `RST 20` and `RST 28` are one-byte calls used many times, so mark them as functions first; `RST 20` takes a text pointer in DE ending in `0xFE`. Text sits between code throughout the image, so let analysis follow calls rather than disassembling linearly. The last 16 bytes are a trailer ([R7](#R7)) (code) |

## Open questions

| ID | Question |
|---|---|
| Q1 | E-mu's OS versions and dates, and which was last |
| Q2 | What else the boot EPROM can do; the diagnostics and the importer are the two modes found |
| Q3 | Whether the reissue keeps the boot-EPROM modes K1 and K2; 1.04 has none of their texts (R8) |
| Q4 | The manual says leaving the disk test returns to the button test, and also that 3 returns to the CPU RAM test; which is right |
| Q5 | Whether 1.04 runs from RAM or ROM at `0x0000` on the reissue (R6 writes into the image's last bytes, which suggests RAM), what puts it there, and what checks the SPZ0 trailer (R7) |
