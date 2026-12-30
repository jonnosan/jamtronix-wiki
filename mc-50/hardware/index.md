# Roland MC-50 and MC-50mkII: hardware

From Roland's MC-50 service notes, June 1990 ([ManualsLib](https://www.manualslib.com/manual/3491626/Roland-Mc-50.html)),
the MC-50mkII service notes, November 1992 ([ManualsLib](https://www.manualslib.com/manual/4047596/Roland-Mc-50-Mk-Ii.html)) and the
owner's manual's specifications ([Roland](https://static.roland.com/assets/media/pdf/MC-50_MC-50MKII_OM.pdf)), unless a row says otherwise;
addresses from the [MAME driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_mc50.cpp) and from our reading of the MC-50 and mkII ROMs (code, where a row says so). The ManualsLib pages
are OCR text of scans: reference designators in particular are uncertain where a row says so.

## I/O

All rows: documented (service notes and owner's manual specifications), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MIDI IN | in | 5-pin DIN | MIDI, through a PC910 opto-isolator | documented |
| IO2 | MIDI OUT 1, MIDI OUT 2 | out | 5-pin DIN | MIDI; each track can be sent to either, so 32 channels | documented |
| IO3 | MIDI THRU | out | 5-pin DIN | copy of MIDI IN | documented |
| IO4 | Tape Sync II in and out | in; out | RCA (phono) | FSK tape sync carrying song position; output about −10 dBm | documented; that it carries song position reported ([Music Technology, Jan 1991](https://www.muzines.co.uk/articles/roland-mc50-micro-composer/761)) |
| IO5 | Start/Stop | in | 1/4" jack | footswitch | documented |
| IO6 | Punch in/out | in | 1/4" jack | footswitch | documented |
| IO7 | Metronome output | out | 1/4" jack | mono unbalanced (inferred), with a level control | documented; mkII service notes also name a headphone jack for the metronome (documented, OCR text) |
| IO8 | Disk drive | — | built-in 3.5" drive, JU-253A3M | 2DD disks, 720 KB; 2HD disks are refused | documented |
| IO9 | Power | in | adaptor jack | Roland AC adaptor ACI-120 (117 V), ACI-220 (220 V) or ACB-240E/240A (240 V); current rating 800 mA ([owner's manual, specifications](https://static.roland.com/assets/media/pdf/MC-50_MC-50MKII_OM.pdf)) | output voltage and polarity not stated |

## Block diagrams

```mermaid
flowchart TB
  k1["digital"]:::dig
  k2["analogue"]:::ana
  k3["converter"]:::conv
  k4([socket or control]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

The MC-50 makes no sound beyond a metronome click, so here solid arrows carry data (MIDI, disk, tape sync) and dotted
arrows control.

### Physical: chips and sockets

All digital except the metronome output, the FSK filters and the power supply.

```mermaid
flowchart LR
  panel([keys, alpha dial, footswitches]):::ext -.-> ga["I/O gate array M60014-0123FP"]:::dig
  ga -.-> cpu["HD64180R1F6, 10 MHz"]:::dig
  rom["mask ROM LH534H, 512 KB"]:::dig --> cpu
  ram["DRAM 2 x MSM514256, 256 KB"]:::dig <--> cpu
  min([MIDI IN]):::ext --> cpu
  cpu --> mout([MIDI OUT 1, OUT 2]):::ext
  cpu <--> fdc["WD1772-02 floppy controller; HD63266 on mkII"]:::dig
  fdc <--> fdd([3.5 inch 2DD drive]):::ext
  cpu <--> fsk["MN53015 FSK gate array"]:::dig
  fsk <--> tape([Tape Sync II in, out]):::ext
  cpu -.-> lcd["LCD 20 x 2, backlit"]:::dig
  cpu -.-> met["metronome output stage"]:::ana --> mj([metronome out]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

MIDI is on the HD64180's own two serial channels (code, [A6](#A6)): channel 0 receives MIDI IN and sends OUT 1,
channel 1 sends OUT 2. The floppy controller's interrupt goes to INT1 and its data requests to DMA channel 0 (code,
agreeing with [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_mc50.cpp)).

### Logical: inside the HD64180, stock firmware

No sound is made, so the logical view is of the program, from the owner's manual: two system programs in ROM and a
third route from disk.

```mermaid
flowchart LR
  boot["power-on code in ROM"]:::dig -.-> mrc["Super-MRC: record, edit, play"]:::dig
  boot -.-> mrp["Super-MRP: play lists"]:::dig
  boot -.-> sys["system program loaded from disk (key 3, or Restart)"]:::dig
  mrc --> out([MIDI OUT 1, 2]):::ext
  mrp --> out
  disk([disk]):::ext --> sys
  disk --> mrc
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

None known. Roland's own disk-loaded system programs (MRB-500 bulk librarian, MRM-500 MIDI file converter) replace
Super-MRC until the next power-on (documented: [owner's manual](https://static.roland.com/assets/media/pdf/MC-50_MC-50MKII_OM.pdf) for
the boot route and MRB-500, [Roland's support downloads](https://www.roland.com/us/support/general_apps_tools/) for MRM-500; reported: [Music Technology, Mar 1991](https://www.muzines.co.uk/articles/roland-mrm-500/788)).

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Sequencer | Super-MRC in ROM: eight phrase tracks of 16 channels each, a rhythm track of one-bar patterns, a tempo track; 96 clocks a beat | digital (HD64180) | documented |
| K2 | Song memory | DRAM, about 40,000 notes, up to eight songs; nothing kept at power-off | digital | documented |
| K3 | Disk | WD1772-02 (MC-50) or HD63266 (mkII) driving a 2DD drive | digital | documented |
| K4 | Tape sync | MN53015 FSK gate array; Tape Sync II carries position, so playback can start mid-song after a lock-up delay | digital | documented |
| K5 | Metronome | high and low beeps to the metronome output, level on the rear panel | analogue output stage (inferred) | documented |
| K6 | Sound, filters, effects | none | — | documented (none described) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Hitachi HD64180R1F6 (Z180 family); 10 MHz crystal | documented (parts list); the CPU clock from the crystal reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_mc50.cpp)) |
| P2 | Program memory | 4-Mbit (512 KB) mask ROM, LH534H | documented (owner's manual: 512 KB ROM; parts list) |
| P3 | RAM | 256 KB, two MSM514256-12 DRAMs (256K × 4 each); no battery backup | documented; the organisation inferred from the part; the start-up turns DRAM refresh on and tests 256 KB (code) |
| P4 | Display | LCD, 20 characters × 2 lines, backlit; module EA-D20225PX-1 | documented; the module reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_mc50.cpp)) |
| P5 | Disk | 3.5" 2DD, 720 KB; drive JU-253A3M | documented |
| P6 | Sequencer | 8 phrase tracks × 16 channels, rhythm and tempo tracks; 96 clocks a beat; 9,999 bars; 240 rhythm patterns a song; 64 notes recorded at once | documented |
| P7 | Second crystal | 8 MHz, for the floppy controller | documented (parts list); its use reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_mc50.cpp)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Hitachi HD64180R1F6 | CPU with MMU, DMA, two serial channels and timers; its reference designator is not on the parts page | internal registers I/O `0000`–`003F` | documented; address reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_mc50.cpp)); the start-up sets ICR to `00`, which puts them there (code) |
| H2 | Sharp LH534H, Roland part 15209267 | 4-Mbit mask ROM: Super-MRC and Super-MRP | memory `00000`–`3FFFF` and `80000`–`FFFFF` | documented; addresses reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_mc50.cpp)) |
| H3 | 2 × OKI MSM514256-12 | DRAM, 256 KB | memory `40000`–`7FFFF` | documented; address reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_mc50.cpp)); the boot's RAM test walks `40000`–`7FFFF` (code) |
| H4 | Mitsubishi M60014-0123FP (Roland R11-0007) | I/O gate array | not stated | documented |
| H5 | Panasonic MN53015 | FSK tape-sync gate array | not stated; [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_mc50.cpp) would wire its interrupt to INT0 (not emulated) | documented; the interrupt reported |
| H6 | WD1772-02 (MC-50) | floppy controller; interrupt on INT1, data requests on DMA channel 0 | I/O `00C0`–`00C3`, mirrored | documented; address and wiring reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_mc50.cpp)); code: the BIOS writes WD1772 commands (force interrupt `D0`, write track `F8`) to `C0`, its INT1 handler reads the status there, and DMA channel 0 moves data to and from `C3` |
| H7 | Hitachi HD63266F (mkII) | floppy controller in place of the WD1772 | not stated | documented (mkII service notes, OCR); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_mc50.cpp)) |
| H8 | TC74HC139P | address decoding | — | documented |
| H9 | M51953AL | reset (supply voltage detector) | — | documented |
| H10 | PC910 | MIDI IN opto-isolator | — | documented |
| H11 | µPC2405HF | 5 V regulator (inferred from the part) | — | documented |
| H12 | M5239L, HD74LS05P, TC40H004P, 74HC04, 74HCU04 | not described (the 74HCU04 likely the crystal oscillator, inferred) | — | documented |

## Memory map

From the [MAME driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_mc50.cpp) (reported) and from the code:
physical addresses after the HD64180's MMU. The service notes give no addresses.

| ID | Space, range | Contents | Tag |
|---|---|---|---|
| A1 | memory `00000`–`3FFFF` | the first 256 KB of the ROM, where the CPU starts at reset; its first 8 KB stay mapped at logical `0000`–`1FFF` through the start-up | reported; the 8 KB window code (CBAR `82`) |
| A2 | memory `40000`–`7FFFF` | DRAM, 256 KB | reported |
| A3 | memory `80000`–`FFFFF` | the whole 512 KB ROM | reported; the start-up's DMA copies read the ROM here (from `FF000` and `80600`) (code) |
| A4 | I/O `0000`–`003F` | the HD64180's own registers (MMU, DMA, serial, timers) | reported |
| A5 | I/O `00C0`–`00C3` | WD1772 floppy controller (MC-50), mirrored every `0100` | reported; code ([H6](#H6)) |
| A6 | I/O `0000`–`0009` | the CPU's serial channels, MIDI: channel 0 IN and OUT 1, channel 1 OUT 2. The start-up sets both to 8 data bits at 1/160 of the CPU clock (31,250 baud at 5 MHz) with receive and send off; the MIDI check turns them on. Where Super-MRC services them was not found: the BIOS's interrupt table points both channels at stubs that turn them off again | code; the 5 MHz clock inferred (10 MHz crystal, divided by two) |
| A7 | I/O `00F8`–`00FC` | the display and keys: the start-up writes the LCD's set-up (an HD44780-style command list: `30 30 30 38 08 01 06 0C`) and its own characters to `F8`, and reads the keys on `F8`–`FC`; DMA channel 1 is pointed at `F8` | code; the LCD controller's type inferred from its commands |
| A8 | I/O `00A0`–`00A3` | a peripheral set up at power-on (control words `4F`, `4B` to `A2`); INT0's handler reads `A3` | code; what the chip is not known |
| A9 | I/O `00E0`–`00F4`, `00E8` | board control written at start-up (`E0`, `E4`, `F0`, `F2`, `F4`, `E8`); the metronome uses `E8` and `F2` | code; the metronome use from the ROM's metronome check |
| A10 | logical layout after start-up | the start-up (`0276`) sets CBAR `A2`, BBR `40`, CBR `70`: logical `0000`–`1FFF` ROM, `2000`–`9FFF` DRAM from `42000`, `A000`–`FFFF` the top of DRAM (`7A000`–`7FFFF`), where the copied BIOS page runs at `F000` | code; the later bank switching (overlays) not traced |

The gate array, FSK chip, LCD and keys are not yet mapped in [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_mc50.cpp); A6 to A10 are our reading of the code, and the FSK chip's port is not yet found.
In the same driver the MC-300 has an 8 KB boot ROM and RAM from `40000` up: the older machine starts from a small ROM
and loads its system from disk (reported).

## Sources

The MC-50 service notes' parts list, IC data, test program and change information; the MC-50mkII service notes; the
owner's manual's specifications; the [MAME driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_mc50.cpp); our reading of the two ROMs. Full
list in [sources.md](https://wiki.jamtronix.com/mc-50/sources/index.md).
