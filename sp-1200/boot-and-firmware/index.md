# SP-1200: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Boot EPROM, 8 KB | main board; holds the loader, the diagnostics and the cassette/MidiDisk interface | not known | documented ([service manual](https://archive.org/details/emu-sp-1200-service-manual-1987_202010); [owner's manual](https://archive.org/details/synthmanual-emu-sp-1200-owners-manual)); the contents inferred from F1, F2 |
| V2 | Operating system | on every SP-1200 disk, loaded into RAM at power-on | shown by Special 23 at the end of its list; the manual's example compares 1.2 with 1.0. No list of versions found | documented ([owner's manual](https://archive.org/details/synthmanual-emu-sp-1200-owners-manual)) |
| V3 | Microcode PROM | the microcontroller's fixed timing | not a user update | documented ([service manual](https://archive.org/details/emu-sp-1200-service-manual-1987_202010)) |
| R1 | Reissue main firmware | on the unit; updated from the memory card | 1.01, 1.02, 1.04 (the current one, recommended for all) | documented ([Rossum, SP-1200 documentation](https://www.rossum-electro.com/pages/documentation)) |
| R2 | Reissue EEPROM firmware | a separate part, updated only on units that need it | one release, of the same date as 1.04 | documented ([Rossum, SP-1200 documentation](https://www.rossum-electro.com/pages/documentation)); the date inferred from the file names |

Rossum's changes, from its page: 1.01 fixed a wrong "Read Error 43" message where "Select a File" was meant; 1.02 added
switching the filter envelopes off at power-on; 1.04 fixed clicks after truncating the start of a sound, and a
backlight-setting fault (documented: [Rossum, SP-1200 documentation](https://www.rossum-electro.com/pages/documentation)).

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

The service manual's troubleshooting table names a bad RAM PAL when neither the OS nor the diagnostics start (documented).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | E-mu units: boot from the new software disk, then DISK 9, answer NO to formatting and YES to Copy Software, and put in each disk to update. Sounds and sequences on them are kept | documented ([owner's manual](https://archive.org/details/synthmanual-emu-sp-1200-owners-manual)) |
| U2 | Formatting (DISK 9, YES) writes the sounds, sequences and software in memory onto the new disk | documented ([owner's manual](https://archive.org/details/synthmanual-emu-sp-1200-owners-manual)) |
| U3 | Recovery: nothing is written to a chip, so any good boot disk brings a unit back (inferred) | inferred |
| U4 | Reissue: copy the firmware file to the memory card's root (removing old ones), then SETUP, 23, 28 (Update Software) and ENTER | documented ([Rossum, SP-1200 documentation](https://www.rossum-electro.com/pages/documentation)) |
| U5 | Reissue: the firmware version shows briefly at power-on and at the end of the Special list | documented ([Rossum, SP-1200 documentation](https://www.rossum-electro.com/pages/documentation)) |

Rossum's firmware files are linked from its [documentation page](https://www.rossum-electro.com/pages/documentation); no image is reproduced here.

## Open questions

| ID | Question |
|---|---|
| Q1 | E-mu's OS versions and dates, and which was last |
| Q2 | What else the boot EPROM can do; the diagnostics and the importer are the two modes found |
| Q3 | Whether the reissue keeps the boot-EPROM modes K1 and K2 |
| Q4 | The manual says leaving the disk test returns to the button test, and also that 3 returns to the CPU RAM test; which is right |
