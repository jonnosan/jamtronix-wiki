# Roland Juno-106: boot and firmware

## Firmware images

No image was read for this folder. Roland never published one. The programs live in the two CPUs or in EPROMs beside
them (documented: service notes, parts change notes and selectively used semiconductors).

| ID | Part | Where it lives | Versions and dumps | Tag |
|---|---|---|---|---|
| V1 | CPU board program (master) | a 2764 EPROM at IC2 beside a µPD7810G (IC1), or inside a µPD7811G-101; a µPD7811G of another model (-033, -037, -076) is also fitted, run with the EPROM | dumped: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/juno106.cpp)'s juno106 set names `v5 a_5.ic2`, 8,192 bytes, CRC32 `4818686b`, SHA-1 `4ab414a70281d382cb45478a62a6467e8dbb0a5d`; the parts list names the EPROM 2764-A649 | documented (parts); reported (the set) |
| V2 | Module board program (slave) | a 2764 EPROM at IC37 beside a µPD7810G (IC29), or inside a µPD7811G-102 | dumped: MAME's set names `v2 b_2.ic37`, 8,192 bytes, CRC32 `e0dc721e`, SHA-1 `892b919a2476b269d916ba01dd5a81a25e044171`; the parts list names the EPROM 2764-B650 | documented (parts); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/juno106.cpp)) |
| V3 | Tools | — | Ghidra with the community [AV-Ghidra-SLEIGH-NEC-uPD78xx](https://github.com/aleph-void/AV-Ghidra-SLEIGH-NEC-uPD78xx/blob/ghidra-rare/GHIDRA-RARE.md) module, or MAME's unidasm (`upd7810`); [MAME's juno106](https://github.com/mamedev/mame/blob/master/src/mame/roland/juno106.cpp) maps both CPUs, the RAM and the timers, but has no inputs and no sound | reported |
| V4 | The mask-ROM CPUs' programs | inside µPD7811G-101 and -102 | not known to be dumped; whether they match the EPROM programs is not known | inferred |
| V5 | MKS-7 Super Quartet | its own main and module programs, `mks7-a-main.ic43` and `mks7-b-module.ic38` (8 KB each), on the same CPU pair | dumped, in MAME's mks7 set; its rhythm sample ROMs are listed as not dumped | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/juno106.cpp)) |

The labels `v5` and `v2` suggest the fifth CPU board and second module board versions; the version history is not
known (inferred).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | At power-on the unit selects bank group A and MIDI channel 1, receives in OMNI ON, POLY and sends OMNI OFF and POLY ON on channel 1 | documented (owner's manual) |
| B2 | The patch memory is battery-backed; Roland advises a new cell about every five years | documented (owner's manual) |
| B3 | If switched on again too soon after switching off it may not start; switching off and on again a few seconds later clears it | documented (owner's manual) |
| B4 | Each µPD7810/7811 runs from internal or external ROM according to its MODE0 and MODE1 pins | documented (service notes, CPU pin table) |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **KEY TRANSPOSE** held | the **test mode** of the CPU board's program, for the adjustments; the display shows a test sign. See [T1](#T1)–[T8](#T8) | not stated | documented (service notes, adjustment) |

The owner's manual documents no power-on key.

### Test mode

All rows: documented (service notes, adjustment section), unless a row says otherwise.

| ID | Control | In the test mode |
|---|---|---|
| T1 | POLY 1 | unison: all six voices on the key played |
| T2 | POLY 2 | non-rotary: voices taken in order from 1 to 6 while keys are held; a single key always plays voice 1; the display shows the voice number |
| T3 | POLY 1 and POLY 2 | rotary: voices in turn, the seventh key taking the first's voice; the display shows the voice number |
| T4 | Bank group A / B | hold off / hold on |
| T5 | BANK 1–8 | each loads a fixed panel setting for one adjustment (bank 3 for the VCF and VCA gain steps, 5 for PWM, 6 for noise); moving a control edits it, with a dot in the display, and the same BANK button returns to the setting. PATCH buttons do nothing |
| T6 | MIDI CH | sets the D/A output to 0 V for the offset adjustments; a key on the keyboard releases it |
| T7 | SAVE and VERIFY lights | show the MIDI function switch: VERIFY alone for I, SAVE alone for II, neither for III |
| T8 | Leaving | not stated; switching off is the way out (inferred) |

The master sends the slave a test program run command over their link (documented: service notes, circuit description).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Roland: replace the CPU, or the EPROM if the board has a µPD7810. A µPD7811G-101 or -102 can replace any CPU on its board whether or not an EPROM is fitted; with the EPROM present it does no harm | documented (service notes, parts change notes) |
| U2 | Own build: a board with a µPD7810G and a socketed 2764 takes a new EPROM; with a µPD7811G-101/-102 the program is inside the CPU, so a µPD7810G and EPROM (with the mode pins set for external ROM) would be needed | inferred (service notes) |
| U3 | No MIDI or tape loader for the program is documented; the tape interface carries patches only | documented (owner's manual) |
| U4 | The commercial [Kiwi-106](https://kiwitechnics.com/kiwi-106.htm) upgrade fits the Juno-106, Juno-106S and HS-60 and replaces the stock behaviour with its own | reported |

## Ghidra quick start

For your own session on your own copy of the image; we publish no image. The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/juno-106/ghidra-labels.csv) (7 addresses), loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the CPU board's v5, the first 4,096 bytes ([R1](https://wiki.jamtronix.com/juno-106/sources/index.md#R1); the second half is blank) | code |
| J2 | Language | `upd78:LE:16:default`, from the Ghidra-Rare module [AV-Ghidra-SLEIGH-NEC-uPD78xx](https://github.com/aleph-void/AV-Ghidra-SLEIGH-NEC-uPD78xx/blob/ghidra-rare/GHIDRA-RARE.md) | code |
| J3 | Memory blocks | the image at `0x0000`; on-chip RAM `0xFF00`–`0xFFFF`, uninitialised | code |
| J4 | Entry points | reset `0x0000`, on to `0x009C`; the serial interrupt `0x0028`, on to `0x0595` | code |
| J5 | Where to start | the MIDI receive `0x0595`, the SysEx checks `0x0679`, the MIDI send `0x07AF` | code |
| J6 | Traps | tables sit between the routines, so a straight sweep loses its place: start from the entries above. RAM is reached by a page register and an 8-bit offset; the page is `0xFF` | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | What sign the display shows in the test mode (the service notes' printed segments are unclear in the scan) and what each BANK button sets |
| Q2 | Whether the module board's program has a test mode of its own, run by the master's command |
| Q3 | Which versions of each program exist besides MAME's v5 and v2, and what changed |
| Q4 | Whether the µPD7811G-101/-102 programs match the EPROM programs |
