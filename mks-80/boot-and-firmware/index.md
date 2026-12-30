# Roland MKS-80: boot and firmware

## Firmware images

PROM A 5 and PROM B 3 were read here (code), and A 4 and B 2 compared byte by byte: A 4 and A 5 differ in one byte, the version digit at `0x306`; B 2 and B 3 in two immediate operands, at `0x18A9` and `0x199A` (code). The builds are in [sources.md](https://wiki.jamtronix.com/mks-80/sources/index.md#firmware-builds-read). Roland never published an image. From the second-edition service notes (April 1985) and their
later bulletins, as scanned ([Internet Archive](https://archive.org/details/roland_MKS-80_MPG-80_SERVICE_NOTES_2nd)),
documented unless a row says otherwise.

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | PROM A, 8 KB 2764 (later 27C64) | CPU board, beside the master P8051-319 | 0, 1, 2 in a few early units (to be replaced); 3 and 4 with no significant difference (4 from serial 470650); 5 with Rev 5 | documented |
| V2 | PROM B, 8 KB 2764, one on each module board | module board IC4, beside the slave CPU | 1.0; 2.0 with a new, more reliable auto-tune, a direct replacement that works with any PROM A; 3 with Rev 5 | documented |
| V3 | Rev 5 set | from serial 511800 | new module boards with Roland's IR3R03 VCO and IR3R05 VCF/VCA, PROM A 5 and PROM B 3 (cross-mod and resonance adjustments reprogrammed) | documented |
| V4 | MPG-80 programmer PROM, 27C64 | MPG-80 CPU board IC9 | 4.0, then 5.0 from serial 490900: better noise immunity, so the MPG-80 no longer sends edits when no control moves | documented |

Neither [altstrument](https://altstrument.org/) nor the [awesome list](https://github.com/Lapin/awesome-music-gear-firmware)
lists the MKS-80 (searched 28 Dec 2026), and no custom firmware or emulator for it was found.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | The display shows AUTO TUNE twice while the voices tune, then the play display; patch 11 of the selected memory area is recalled (internal 11 if no cartridge) | documented |
| B3 | PROM A's reset at `0x0000` writes FF to the output latch, clears RAM and jumps to `0x030A`, which reads the MIDI channel switch (external `0x003F`) and the mode switches (external `0xA0xx`), sets the UART to 31.25 kbaud and enables the timer 0 and serial interrupts | code |
| B2 | Each module board's slave CPU tunes its VCOs: a multiplexer picks one VCO, a comparator feeds the CPU, which corrects that VCO's CV through the DAC, voice by voice | documented |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **AUTO TUNE + WRITE** | shows PROM A's version for a couple of seconds, then normal operation | no | documented; code (the start-up code tests panel bits at `0x034A` and shows the text "MKS-80 ver 5.0" from `0x02FA`) |
| K2 | MPG-80: **TONE MANUAL + PATCH MANUAL** at its power-on | the MPG-80's RAM test | not stated | documented |

### Test mode

| ID | Entry | What it does | Tag |
|---|---|---|---|
| T1 | after power-on, CPU board DIP switch SW-1 to JIG | adjustment mode: DAC offset and check, VCF resonance, VCA level and other trims, chosen by panel buttons; SW-1 back afterwards | documented; code (the list in PROM A 5 at `0x1AAE`: D/A offset, VCF freq, VCO pw, VCO linearity, VCO cross mod, VCO check-f, VCO check-w, D/A check, VCA offset, VCA level, VCF resonance, AUTO TUNE) |
| T2 | SW-1 set before power-on | no test mode | documented |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Updates were PROMs fitted by service; no loader is documented | documented (PROMs); the absence of a loader inferred |
| U2 | A custom build would be a 2764 in place of PROM A (control, MIDI, panel) or PROM B (voices, tuning); keep a backup of memory on a cartridge or over MIDI first, as the service notes advise before any work | inferred; the backup documented |
| U3 | PROM A and B, and the module board ICs, belong together on Rev 5; earlier module PROM B 2.0 works with any PROM A | documented |

## Ghidra quick start

| ID | Row | Detail |
|---|---|---|
| J1 | Image | PROM A 5 (8,192 bytes) and PROM B 3 (8,192 bytes), SHA-256s in [sources.md](https://wiki.jamtronix.com/mks-80/sources/index.md#firmware-builds-read); each is loaded whole, as it is (code) |
| J2 | Language | `8051:BE:16:default`, built into Ghidra (code) |
| J3 | Memory blocks | one program block `0x0000`–`0x1FFF` from file offset 0 for each image (the address is the file offset); the 8051's external data space is separate: `0x003F` MIDI channel switch, `0xA0xx` mode switches, `0x40xx`/`0x42xx` display and latches, `0x80xx` output latch (code) |
| J4 | Entry points | PROM A: reset `0x0000` (to `0x030A`), timer 0 `0x000B`, serial `0x0023`; PROM B: reset `0x0000` (to `0x0329`), serial `0x0023`; seed them, or Ghidra finds no functions in the raw image (code) |
| J5 | Where to start | PROM A: SysEx receive `0x0F06` (checks at `0x0F0B`, `0x0F11`, `0x0F2E`, `0x0F34`; dispatch `0x0F93`), handshake loop `0x1962` (checks at `0x1980`, `0x1987`, `0x198E`), message texts `0x1A60`, adjustment list `0x1AAE`, display driver `0x1746`; PROM B: serial interrupt `0x0023` with its tables at `0x03BD`/`0x03CF`; labels in [ghidra-labels-master.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/mks-80/ghidra-labels-master.csv) and [ghidra-labels-slave.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/mks-80/ghidra-labels-slave.csv); the in-function check points are listed here, not as labels (code) |
| J6 | Traps | the decompiler shows constants 40, 42, 44 and 45 that are external-memory pages and port P2 writes, not SysEx bytes: read the compare instructions in the listing (the real EOF check is `CJNE R3,#0x45` at `0x198E`); the version and banner texts sit in code space right after a jump (`0x0002`, `0x02F9`) (code) |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether PROM A and PROM B are socketed on every board |
| Q2 | The frame layout on the serial line between the master and the slave CPUs (the 31.25 kbaud transport and the slaves' parser are read: [R5](https://wiki.jamtronix.com/mks-80/midi-undocumented/index.md#R5)) |
| Q3 | Whether the P8051-319's internal ROM holds anything, or the part is used only as an 8031 |
| Q4 | What test-mode adjustments each panel button selects |
