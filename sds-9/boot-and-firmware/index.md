# Simmons SDS 9: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Program | one 27128 EPROM, 16 KB, at IC47, for an Intel 8031 | 6.0 read off line (a dump shared publicly; size and SHA-256 in [sources.md](https://wiki.jamtronix.com/sds-9/sources/index.md#firmware-builds-read)); a 4.0 EPROM has been offered for sale as dealer stock ([Reverb listing](https://reverb.com/item/16546675-simmons-sds-9-eprom-v4-0-firmware)) | reported ([owner's schematic](https://archive.org/details/sm_SDS9-schematics)); code (6.0); reported (4.0) |
| V2 | Snare and rim sounds | separate 2764 or 27128 EPROMs behind the hatch, labelled snare, rim A and rim B; Simmons sold a library of them | three sound images read with the program: sample data, no code | documented; reported (the parts); code (data, not code) |

Simmons published no program image.

## Boot sequence

The code rows are from the 6.0 program, read off line in Ghidra; the image could not be re-checked byte by byte for
this page.

| ID | Step | Tag |
|---|---|---|
| B1 | reset at `0x0000` jumps to `0x0030`, which sets the stack pointer to `0x60`, clears the internal RAM and calls the set-up routines at `0x2F29`, `0x134F`, `0x0752`, `0x380B` and `0x227F` | code |
| B2 | it then enables external interrupt 0 (the 555's 1 kHz clock), timer 0 and the serial port, and turns interrupts on; external interrupt 1 and timer 1 have no handler | code; reported (the 555: [owner's schematic](https://archive.org/details/sm_SDS9-schematics)) |
| B3 | the serial port is set up at `0x3828`: mode 1 with the receiver on (`SCON=0x50`), timer 1 in mode 2 with `TH1=0xFF`, which with the 12 MHz crystal gives 31,250 baud. Timer 0 is set to mode 2 at `0x0779` for an internal tick | code |
| B4 | the unit always powers up in play mode on factory kit A1 (bank A lit, display 1) | documented |
| B5 | a power-up error code "F" exists; the user guide gives it a section, not read here | documented (the section's title) |
| B6 | the reset line holds the CPU while the supply settles; the RAM's supply switches to the battery when the mains goes, and the RAM's select is held off while the supply falls | reported ([owner's schematic](https://archive.org/details/sm_SDS9-schematics)) |

### Power-on keys

None found in the pages read, and none isolated in the program read. The buttons sit on the 8255's port C (`0x8002`), so
a power-on key check would read that port early in the set-up routines (inferred).

### Self test

Not found. The unit has a single 7-segment digit and no character display, so there are no test-mode strings to search
for. The set-up calls at `0x134F`, `0x380B` and `0x227F` are the places a test would be entered from (inferred; not read
through).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | no update path is documented: no loader and no update over MIDI or tape; a new program means a new 27128 at IC47 | inferred |
| U2 | back up first: the user kits, the kit sequence and the MIDI settings go to cassette or over MIDI | documented |
| U3 | the snare and rim EPROMs are owner-replaceable: Simmons's EPROM Blower records new samples into them | documented; reported ([Electronics & Music Maker](https://www.muzines.co.uk/articles/simmons-9th/9117)) |

## Ghidra quick start

All rows: code (our reading of the 6.0 image), unless a row says otherwise.

| ID | Row | Value |
|---|---|---|
| J1 | Image | 6.0, 16,384 bytes, SHA-256 in [sources.md](https://wiki.jamtronix.com/sds-9/sources/index.md#firmware-builds-read); the raw file loads as it is. The three sound EPROMs are sample data, not code |
| J2 | Language | `8051:BE:16:default` (built into Ghidra), raw binary, base `0000`. About 114 functions; roughly two thirds of the image is code |
| J3 | Memory blocks | CODE `0000`–`3FFF` = the file; EXTMEM `4000`–`4027` the DAC outputs (write), `6000`–`600F` the ADC, `8000`–`8003` the 8255, `A000` the output latch, `E000`–`E7FF` the battery RAM (mirrored up to `FFFF`). The decode is from the [owner's schematic](https://archive.org/details/sm_SDS9-schematics) (reported; [hardware.md](https://wiki.jamtronix.com/sds-9/hardware/index.md#memory-map)) |
| J4 | Entry points | reset `0000` (jumps to `0030`); external interrupt 0 `0003` (jumps to `1034`, the 1 kHz clock); timer 0 `000B` (jumps to `0625`); external interrupt 1 `0013` and timer 1 `001B` empty; serial `0023` (jumps to `3571`, MIDI) |
| J5 | Where to start | the serial handler at `3571` and the note-on path to the bass output at `4006`; the serial set-up at `3828`; the start-up at `0030` and its five calls. Labels: [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/sds-9/ghidra-labels.csv) (the peripherals and RAM as `EXTMEM::`) |
| J6 | Traps | Ghidra's 8051 output can read tables as code and give them port or SysEx meanings: the `F0 F1 … F7` run at `147F` is a table, and `F0 75 90 F7` elsewhere is instruction bytes, not a SysEx frame. The `6000` block latches its channel from the address of any access, so a read of `600F` returns the last conversion and also selects channel 15, which is tied to ground (inferred from the decode). `Exxx` addresses are RAM, not I/O |

## Open questions

| ID | Question |
|---|---|
| Q1 | Which program versions exist (6.0 has been read; a 4.0 EPROM has been offered for sale), and what changed between them |
| Q2 | What power-up error "F" means: a lost battery, a checksum, a missing EPROM |
| Q3 | Whether a test mode exists, and from which of the set-up calls it is entered |
| Q4 | Why the program writes the 8255's port C (`0x8002`), which the schematic wires to the buttons: a mode change, a read shown as a write, or part of a scan |
