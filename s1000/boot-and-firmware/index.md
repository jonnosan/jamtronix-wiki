# Akai S1000 family: boot and firmware

## Firmware images

The OS is in two EPROMs on the main board, and the same OS can also be loaded from a floppy or a hard disk (documented:
Akai UK's version 2.0 notes). The S1000's 4.40 image was read for these pages ([sources.md](https://wiki.jamtronix.com/s1000/sources/index.md#R1)); it has no version or date text of its own, so it is named 4.40 from its file names (inferred). Akai issued version 2.00 as a free floppy that owners
could copy, or on chips for a fee (documented: version 2.0 notes); a copy from the maker's own site was not found.

| ID | Model | Version | Seen in | Tag |
|---|---|---|---|---|
| V1 | S1000 | before 2.00 | the 2.0 notes refer to the older versions and what changed | documented |
| V2 | S1000 | 2.00 (1989): timestretch, resampling, sample merge, loop tuning, S900 programs loaded, program change loads a disk volume, disks over 60 MB in partitions, sample data out over SCSI, DAT backup through the IB104 | Akai UK's version 2.0 notes | documented |
| V3 | S1000 | 2.21 | a two-chip set in [MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp), with "Oct 91" in its chip labels | reported ([MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp)) |
| V4 | S1000 | 4.30, 4.40 | [MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp); 4.40 is its default and the version third-party OS patches start from ([HardwareSecurityModule/akai-s1000-enhanced](https://github.com/HardwareSecurityModule/akai-s1000-enhanced)) | reported |
| V5 | S1100 | 1.01 | the EPROM part names in the S1100 parts list | documented |
| V6 | S1100 | 2.02, 4.30; 1.36 for the S1100EX | [MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp) | reported |
| V7 | S1000, S1100 | an update to read S3000-series disks, announced in 1993 | [Sound On Sound, March 1993](https://www.muzines.co.uk/articles/raising-the-standard/10525) said it was planned within a year; which version it became is not stated | reported ([Sound On Sound](https://www.muzines.co.uk/articles/raising-the-standard/10525)) |
| V8 | S1000PB, S1000HD | run the S1000 OS; the PB cannot use the sampling and sample-editing functions | the 2.0 notes | documented |

## Interesting strings

From the S1000's 4.40 image ([R3](https://wiki.jamtronix.com/s1000/sources/index.md#R3)); curated, not every string. Addresses are offsets in the image
loaded flat at `0000:0000`, as in the rest of this folder ([J3](#J3)). Screen texts are broken up by bytes `0x80`–`0x8F`
that very probably place the text on the LCD (inferred), and end in `0xFF`; the function-key labels are a row of
5-character fields. The image carries no version or date text ([Firmware images](#firmware-images)).

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x04C7 | test mode | HARDWARE TEST; 1cpu 2wav 3dac 4off 5adl 6adr 7adm boot | the hardware test menu and its function keys ([K5](#K5)) |
| W2 | 0x056D | test mode | 1.CPU MEMORY TEST, 2.WAVEFORM MEMORY TEST, 3.DAC MSB TRIM, 4.OUTPUT OFFSET TRIMS … 7.ADC MSB TRIM | the test items, each with its trim instructions ([K5](#K5)) |
| W3 | 0x09FB | test mode | SHORTED ADDR?, R/W ERRORS, NO CARD ?, NOT TESTED | the memory tests' results ([K1](#K1)) |
| W4 | 0x7152 | test mode | prev next prog samp wave bit- bit+ boot | the keys of the test's sample-by-bit view ([K5](#K5)) |
| W5 | 0x16F55 | debug | AX SI CS ZCSOAPDIT BX DI DS CX BP ES BRK DX SP SS IP; GO LINE STEP Bcyc BPon Boff ADDR | a CPU debugger screen: the registers, the flags, and keys to run, step, set breakpoints and look at or change memory; the same code as the S3000XL's ([s3000xl W6](https://wiki.jamtronix.com/s3000xl/boot-and-firmware/index.md#W6)); not called directly and not in the boot vectors, but the panel's dispatch is indirect, so a hidden page may still reach it; how is not known |
| W6 | 0x185EB | debug | REPNZ, PUSHA, XLAT … JMP FAR, [BX+SI], ROLRORRCLRCRSHLSHR | an x86 instruction-name table, very probably the debugger's disassembler (inferred) |
| W7 | 0x16FEB | debug | MIDI LOAD; NORMAL SPEED, DOUBLE SPEED, QUAD SPEED | next to the debugger: a load over MIDI at up to four times the normal rate; what it loads and its entry not found (inferred) |
| W8 | 0x45EA | test mode | MIDI NOTE TRANSMIT TEST; channel:, note:, velocity: | a page that sends a test note (inferred) |
| W9 | 0x57AF | loader | OPERATING SYSTEM XX.XX, NO OPERATING SYSTEM ON THIS DISK | saving and loading the OS on disk ([U1](#U1)) |
| W10 | 0x1B40 | status | ME-35T MIDI IN & OUT MUST BE CONNECTED! | a page that needs Akai's ME-35T trigger-to-MIDI unit attached (inferred) |
| W11 | 0x5560 | errors | !! ERROR - bad floppy disk format !!, !! HARD DISK READ ERROR !!, !! FORMAT ERROR !! | disk errors |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | With an OS disk in the drive at power-on, the sampler loads that OS | documented (version 2.0 notes) |
| B2 | With an OS saved on the first volume of a hard disk, it loads at power-on | documented (version 2.0 notes) |
| B3 | With version 2.00 in ROM and a 2.00 floppy in the drive at power-on, the ROM wins; the disk OS can still be loaded afterwards from DISK mode, and then replaces the ROM's | documented (version 2.0 notes) |
| B4 | So the choice probably goes by version number: a disk OS newer than the ROM's starts, an equal one does not. A third-party delay OS reports itself as 4.99 so that it is the one chosen | inferred; the 4.99 reported ([HardwareSecurityModule/akai-s1000-effect-delay](https://github.com/HardwareSecurityModule/akai-s1000-effect-delay)) |
| B5 | A disk OS can carry the owner's sampling defaults and the hard disk's SCSI ID: set them, then save the OS back to its disk. This is not possible with the OS in ROM | documented (version 2.0 notes) |
| B6 | No key held at power-on is documented in what was read here. The hardware test ([K1](#hidden-modes)) is entered after power-on | documented (S1100 service manual) |
| B7 | **In 4.40 the reset vector** (`FFFF:0000`, the image's last 16 bytes) jumps to `F000:8F40`. That routine sets up I/O at `0x3004` and `0x3012`, copies the first 64 KB of the ROM to `0000:0000` and the second to `1000:0000`, and jumps to `0000:0000`, which skips the vector table (built later) to the main entry at `0000:0040`. So the OS always runs from RAM, whether it came from ROM or disk | code |
| B8 | No checksum or signature test was seen on that ROM path; the disk path was not read | code (the ROM path); the disk path open |

### Hidden modes

| ID | Keys | What happens | Tag |
|---|---|---|---|
| K1 | after power-on, MARK/# and NAME together (every red LED lights), then +/< | **hardware test menu**: F1 CPU memory test, F2 wave memory test (about 35 seconds; a bank without a board shows that no card is fitted), F5 and F6 left and right ADC offset trims, F8 restarts. F3, F4 and F7 are not used | documented (S1100 service manual) |
| K2 | MARK/# and NAME together, then −/> | sets the default values, used before the DAC adjustment; whether it clears memory is not stated | documented (S1100 service manual) |
| K3 | the same keys on the S1000 | not described in anything read; the same panel and OS family make it likely | inferred |
| K5 | the S1000's 4.40 hardware test menu | seven items, selected by the function keys: 1 CPU memory test, 2 waveform memory test (four banks), 3 DAC MSB trim (for the purest 30 Hz sine at output 1), 4 output offset trims (ADC, left, right, echo), 5 and 6 left and right ADC offset nulls (minimum record level, low gain, inputs shorted), 7 ADC MSB trim (a 30 Hz 40 mV peak-to-peak sine into the left input); F8 reboots. A second page views a sample by bit, with its own keys. The menu text is at `0x04C4` and `0x7152`; the keys that open it in 4.40 are not traced | code (the menu text) |
| K4 | the same keys on later Akai samplers | the wave memory test is reached the same way on the S3000, S3000XL, CD3000i and CD3000XL | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | **From floppy**: insert the OS disk and switch on; the OS runs from RAM until power-off. To keep a copy, DISK, save, choose OPERATING SYSTEM; this clears memory | documented (version 2.0 notes) |
| U2 | **To a hard disk**: save the OS to the first volume of the first disk; it loads at each power-on | documented (version 2.0 notes) |
| U3 | **In ROM**: replace the two OS EPROMs. Nothing writes to them, so a bad disk OS is cured by removing the disk | documented (2.0 notes: installing on chip); inferred (recovery) |
| U4 | **Third-party OS**: [HardwareSecurityModule/akai-s1000-enhanced](https://github.com/HardwareSecurityModule/akai-s1000-enhanced) (Enhanced OS 6.x: MIDI control of cutoff, envelope depth, key tracking, sample start, glide, effect send) and [HardwareSecurityModule/akai-s1000-effect-delay](https://github.com/HardwareSecurityModule/akai-s1000-effect-delay) (a tape-style delay). Both are made by patching the owner's own stock 4.40 disk OS and booted from a hard-disk image; neither ships Akai's code | reported ([HardwareSecurityModule/akai-s1000-enhanced](https://github.com/HardwareSecurityModule/akai-s1000-enhanced), [HardwareSecurityModule/akai-s1000-effect-delay](https://github.com/HardwareSecurityModule/akai-s1000-effect-delay)) |
| U5 | Hardware upgrades: EXM005 and EXM008 memory, IB103 SCSI, IB104 AES/EBU, IB102 Atari/Supra hard-disk interface | reported ([Wikipedia](https://en.wikipedia.org/wiki/Akai_S1000)); documented (S1100 options) |

## Ghidra quick start

All rows: code (our reading of the S1000's 4.40 image), unless a row says otherwise.

| ID | Row | Value |
|---|---|---|
| J1 | Image | S1000 4.40: the two 64 KB EPROMs (IC9 even bytes, IC10 odd bytes) interleaved, not joined end to end, into one 131,072-byte image; SHA-256s in [sources.md](https://wiki.jamtronix.com/s1000/sources/index.md#R1) |
| J2 | Language | `x86:LE:16:Real Mode` (built into Ghidra) |
| J3 | Memory blocks | load the image flat at `0000:0000`: that is where the boot code copies it ([B7](#B7)), first 64 KB as segment `0000`, second as `1000`. In the running machine the ROM itself sits at `0xE0000`–`0xFFFFF`. I/O is in the x86 I/O space: the chips at `0x0000`–`0x6FFF` ([hardware.md](https://wiki.jamtronix.com/s1000/hardware/index.md#A4)); the code also uses ports at `0x80xx` ([A7](https://wiki.jamtronix.com/s1000/hardware/index.md#A7)) |
| J4 | Entry points | reset at the image's last 16 bytes (`FFFF:0000`, file `0x1FFF0`) → the boot copy at `0x18F40` → `0000:0000` → main entry `0x0040` |
| J5 | Where to start | the main entry `0x0040`; the MIDI send routine `0x82B5`, the SysEx header builder `0xE39B`, the block packer `0xE33D`, the 14-bit sender `0xEB84`; the hardware test text `0x04C4`. Labels: [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/s1000/ghidra-labels.csv) |
| J6 | Traps | don't join the two EPROMs end to end; don't take the image's first 1 KB as the vector table (it is data; the live table is built at start), so start from `0x0040` and follow the calls; the second ROM pair (IC11, IC12) holds tables, not code; the RAM variables the code uses are offsets in a data segment not pinned here, so they are not in the labels file |

## Open questions

| ID | Question |
|---|---|
| Q1 | The rule the boot code uses to choose between ROM, floppy and hard disk, and whether the disk path checks a checksum (the ROM path doesn't, [B8](#B8)) |
| Q2 | Whether the S1000 opens its hardware test ([K5](#K5)) with the S1100's keys (K1) |
| Q3 | What changed in 2.21, 4.30 and 4.40, and when each came out |
| Q4 | Which version first reads S3000-series disks |
| Q5 | Whether the S1000KB has its own build |
