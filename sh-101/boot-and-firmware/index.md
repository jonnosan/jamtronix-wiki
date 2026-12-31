# Roland SH-101: boot and firmware

## Firmware images

No image was read for this folder. Roland never issued one.

| ID | Part | Where it lives | Versions | Dump known? | Tag |
|---|---|---|---|---|---|
| V1 | TMP80C49P-6-7301, the whole program | IC6 on the control board, mask ROM inside the CPU (2 KB for an 8049) | one mask number, 7301, in the service notes | yes: an owner's read of the internal ROM, 2,048 bytes, is public, with a commented disassembly in [joebritt/SH101_Disassembled](https://github.com/joebritt/SH101_Disassembled); MAME has no set | documented (part); inferred (size from the part); reported (the dump) |

The 80C49 was read in an ordinary EPROM programmer after it was desoldered (reported:
[joebritt/SH101_Disassembled](https://github.com/joebritt/SH101_Disassembled)). The disassembly notes four subroutines,
one level of stack, no timer or interrupts, and one main loop (reported).

A copy in a public firmware collection (2,048 bytes, SHA-256 `9a0e99ca9d8aad0e64fc3870b204b858a0fdbce62c6d083e09003fdcbd5c3a4f`)
is a failed read: only its first 176 bytes are program. From `0x0B0` on, almost every byte equals the low byte of its
own address, and the program's first call, to `0x20A`, lands in that run (code). The image in
[joebritt/SH101_Disassembled](https://github.com/joebritt/SH101_Disassembled) is whole: program up to `0x488`, then
empty (code, 31 Dec 2026).

Custom firmware is listed on neither [altstrument](https://altstrument.org) nor the
[awesome list](https://github.com/Lapin/awesome-music-gear-firmware#roland) (both searched 31 Dec 2026); the CPU
replacement [Tubbutec SH-1oh1](https://tubbutec.de/sh-1oh1/) is commercial, and
[bjornlustic/SuperOS-101](https://github.com/bjornlustic/SuperOS-101) names a replacement firmware but held no files
when looked at (31 Dec 2026).

## Boot sequence

All rows: documented (service notes, CPU program), unless a row says otherwise.

| ID | Step |
|---|---|
| B1 | At reset the program reads the buttons; LOAD and KEY TRANSPOSE both held enter the test mode ([K2](#K2)); only that pattern does (reported: [joebritt/SH101_Disassembled](https://github.com/joebritt/SH101_Disassembled)) |
| B2 | Otherwise an initial set: the RAM's keyboard and switch-mode data are cleared; the sequence is kept |
| B3 | The main loop: read the range and switches, send the range to the D/A, read the keyboard, check the clock (a new random value on each rising edge), output random, read the function buttons, then load, play or arpeggio, CV out, gate and LEDs; round again every 1.5 to 3.5 ms |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | none | normal start; the sequence kept by the batteries | keyboard and switch-mode data in RAM | documented (service notes) |
| K2 | **LOAD + KEY TRANSPOSE** | **test mode**: the key CV and range go to 0 V and the gate off; then each function button sets fixed levels for adjustment: PLAY 2.75 V key CV, gate off; arpeggio DOWN 2.5 V, gate off; U&D 4.75 V, gate on; UP range 4.75 V, gate on; LOAD all 0 V. HOLD, or power off and on, leaves to the normal start | no | documented (service notes) |

The test-mode voltages are for the service notes' D/A, VCO and VCF adjustments (documented).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | None: the program is in the CPU's mask ROM and Roland issued no other mask | documented (one part number); inferred (no update) |
| U2 | A different program needs a different CPU. The 80C49 is soldered single-sided on the control board; a CPU-replacement kit is fitted by desoldering it and fitting a socket | reported ([Tubbutec SH-1oh1](https://tubbutec.de/sh-1oh1/)) |
| U3 | The SH-1oh1 itself takes firmware updates with Tubbutec's updater | reported ([Tubbutec SH-1oh1](https://tubbutec.de/sh-1oh1/)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether every SH-101 carries mask 7301, or later production another |
| Q2 | Whether a stock CPU could be replaced by an 8749 (EPROM) or an 8039 with external ROM carrying the same program |
