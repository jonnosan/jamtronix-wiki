# Roland TR-626 and TR-505: file and filesystem formats

What user data the two machines store and how. The SysEx frame is in [midi-documented.md](https://wiki.jamtronix.com/tr-626/midi-documented/index.md#sysex-data-set-tr-626).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Battery-backed RAM: 8 KB (TR-626), 2 KB (TR-505) | patterns, tracks, voice levels and pitches (TR-626), MIDI settings | the panel | documented; TR-505 size reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr505.cpp)) |
| M2 | M-128D RAM card, 16 KB (TR-626) | memory banks 2 and 3, each a full set of patterns, tracks, levels and pitches; formatted on first use; write-protect switch | SHIFT + BANK, card format and copy pages | documented ([TR-626 owner's manual](https://cdn.roland.com/assets/media/pdf/TR-626_OM.pdf); [service notes](https://www.polynominal.com/roland-tr626/roland-tr626-service-manual.pdf)) |
| M3 | Cassette, 600 baud | bank 1 only (TR-626); the patterns and tracks (TR-505) | TR-626: SHIFT + TAPE (main key 16), then save, verify or load | documented |
| M4 | MIDI SysEx (TR-626, later CPU) | bank 1: patterns, tracks, levels, pitches | the `Esc` MIDI page | documented |
| M5 | Sound mask ROM | the samples; not writable | — | documented |

## Formats

### TR-626 bulk data

Addresses `00 20` to `2D 10` in Roland's seven-bit two-byte addressing, sent as DT1 data sets with a checksum. That
span is 5,745 addresses (inferred from the two end addresses). A transfer takes about 5 seconds (documented: owner's
manual). Which address holds what is not published.

### Cassette

600 baud (documented: service notes). The TR-505 version 1.1 test program writes a 1,200 Hz tone where 1.0 writes
2,400 Hz, so the two may write tape differently (inferred). The block layout is not decoded.

### Sound ROMs

Read-only, but their layout is known from owners' dumps (reported: [HKA Design, TR-626](https://hkadesign.org.uk/tr626expansion.html);
[HKA Design, TR-505](https://hkadesign.org.uk/tr505expansion.html); [ostrich-7765's TR-626 analysis](https://github.com/Helge666/ostrich-not-emu/blob/main/instruments/ostrich-7765/analysis/TR-626.md)):

| ID | Item | Value | Tag |
|---|---|---|---|
| R1 | Sample format | 8-bit unsigned linear, centre `0x80`, 25 kHz, no header | reported |
| R2 | Blocks | 8 KB blocks; most sounds one block, some two sounds byte-interleaved in a block (even and odd bytes), the crash four blocks and the ride two, read one byte from each block in turn | reported |
| R3 | TR-626 | 256 KB in two 128 KB banks of 15 sounds each; address lines 6 and 8 swapped as dumped; JEDEC pinout | reported |
| R4 | TR-505 | 128 KB, 16 sounds; non-standard pinout; address line 0 inverted in the cymbal data | reported |
