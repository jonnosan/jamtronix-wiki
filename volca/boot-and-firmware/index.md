# Korg volca bass and volca beats: boot and firmware

## Firmware images

The firmware update is **not** a MIDI file. Each System Updater ships a 16-bit 44.1 kHz mono WAV that is **played
into the SYNC IN jack**. The SYNC IN comparator (see [hardware.md](https://wiki.jamtronix.com/volca/hardware/index.md)) turns the audio into digital
edges, so the receiver reads edge *timing*, not audio samples. Sizes and hashes are in [sources.md](https://wiki.jamtronix.com/volca/sources/index.md).

### Audio modulation (code, from the maker's WAVs, 16 Dec 2026)

A near-square full-scale carrier where **one cycle = one bit**:

All rows: code (the maker's WAVs, 16 Dec 2026).

| ID | Symbol | Cycle length @44.1 kHz | Frequency | Bit |
|---|---|---|---|---|
| B1 | short | 10 samples | 4410 Hz | 1 (mark / idle) |
| B2 | long | 20 samples | 2205 Hz | 0 |

The stream opens with a long all-ones leader and closes with an all-ones trailer; demodulation is exact (bass: no
off-length cycles; beats: every packet checksum good). This is the [Korg monotribe-lineage audio format](https://blog.gg8.se/wordpress/2011/12/04/korg-monotribe-firmware-20-analysis/),
distinct from the QAM format of the volca sample, fm, kick and drum.

### Packet format

Each packet is an idle gap of ones, a single 0 start bit, then payload bytes LSB-first.

| ID | Packet | Layout | Tag |
|---|---|---|---|
| B3 | header | `A9` + `KORG SYSTEM FILE` + fields + checksum (sum of the preceding payload bytes, low 8 bits) | code (from the files) |
| B4 | data | `A9` + 256 data bytes + `55 55 55` + checksum (sum of the 256 data bytes, low 8 bits) | code (from the files) |
| B5 | fill | `4E v ~v`: stands for one 256-byte packet filled with byte v | code (from the files); format from [Emil's decoder source](https://uglyduck.vajn.icu/ep/archive/2018/01/MIDI_Note_Velocity_for_Korg_Volca_FM.html) |
| B6 | footer | the last `A9` packet: one CRC-16 per 1,024-byte block of the image (reflected polynomial `0x8408`, initial value `0xFFFF`), then one byte = the sum of those CRC bytes. The packet closes with `FF FF FF` and has no checksum byte | code (from the files; every CRC matches); format from the same source |

Header fields after the magic, by the struct in that decoder source: a 4-byte device id (`B2 2F 00 FF` bass,
`A8 2F 00 FF` beats: its first two bytes are the product word found in every pattern), a block code, a count,
and the version as two bytes (`01 02`, `01 04`).

All rows: code (the decoded update streams).

| ID | Stream | Data packets | Fill packets | Footer | Image |
|---|---|---|---|---|---|
| B7 | volca bass 1.02 | 208 | 48 (`00` over `0xB800`–`0xDFFF`, `30` over `0xF700`–`0xFEFF`) | 129 bytes | 65,536 bytes |
| B8 | volca beats 1.04 | 128 | none | 65 bytes | 32,768 bytes |

The image is the data and fill packets in order. A decoder must expand the fill packets in place and must not
append the footer: skipping the fills still yields a plausible-looking bass image, correct only below `0xB800`.

## Boot sequence

The application reads the buttons once at power-on and compares them with a table of 13 combinations, on both models
(bass scan `0x000016d2`, table `0x0000a908`; beats scan `0x000040fa`, table `0x00007e4c`). The match is exact: with
any other button down, or a step key touched, the unit starts normally. PLAY + REC alone is in neither table. What
each mode shows and how to leave it: [menu-map.md](https://wiki.jamtronix.com/volca/menu-map/index.md).

| ID | Combination | Mode | Tag |
|---|---|---|---|
| B9 | FUNC + PLAY | firmware update (display `UPdt`), to a newer version only. The update erases the eight memories and the settings while it runs and writes them back at the end: don't cut the power ([menu map](https://wiki.jamtronix.com/volca/menu-map/index.md), H8) | documented (update guide); code |
| B10 | REC | show the versions: system, touch panel and, on the beats, the second flash bank | documented (update guide); code |
| B11 | PLAY + REC + VCO2 | bass: factory test. VCO1, VCO3, FUNC or MEMORY as the third button enter it too, with other inspection lists | documented (service manual: VCO2); code |
| B26 | PLAY + REC + PART <, PART >, MUTE, FUNC or MEMORY | beats: factory test. Its program is in the second flash bank, which no update file carries | code |
| B27 | FUNC; MEMORY; FUNC + MEMORY | global settings; MIDI channel; restore the factory sequences | documented; code |
| B28 | MEMORY + PLAY | firmware update **without the version check** (`UPdt.`). It erases the memories in the same way as B9 | code |
| B29 | FUNC + REC; MEMORY + REC | reprogram the touch controller: if the stored image is newer; always | code |

### SYNC-IN modes

The two SYNC-IN edge interrupt handlers (`0x0000266c`, `0x000026cc`) share a mode byte (sync state struct
`0x20000450`) with exactly three states, so every use of the SYNC input is accounted for (bass addresses; the beats has the
same three modes):

| ID | Mode | Use | Tag |
|---|---|---|---|
| B12 | 0 | advance the sequencer one step (normal running) | code |
| B13 | 2 | capture inter-edge intervals — the firmware-update BFSK demodulation | code |
| B14 | 3 | count edges — the factory SYNC-jack self-test (below) | code |

There is no further SYNC data channel in normal operation.

### Factory test mode

A factory test mode is documented in the service manual and matched in the firmware (a test-function pointer
table around image `0xaea4`). Entry on the bass: B11; the inspection number shows on the 7-segment display.

All rows: documented (the service manual), matched in the code, unless a row says otherwise.

| ID | No. | Inspection |
|---|---|---|
| B15 | 0 | pins, ROM and panel self-check |
| B16 | 1 | LEDs and buttons |
| B17 | 2 | the rotary switch in the service manual; in 1.02 a stub, in no list |
| B18 | 3 | knob ADCs |
| B19 | 4 | SYNC in/out loopback |
| B20 | 5 | audio |
| B21 | 6 | audio board |
| B22 | 7 | battery |
| B23 | 8 | tuner in the service manual; in 1.02 a stub, in no list, as are 9 to 12 |
| B30 | 13 | read-out of the VCO self-tuning table (code; not in the service manual) |
| B24 | 14 | touch-sensor readout |
| B25 | 15 | power-off |

Inspection 4 (`0x000097cc`) uses SYNC mode 3: it drives SYNC OUT and counts the resulting SYNC-IN edges through a
loopback jig, checking one input edge per output pulse. (code; service manual for the entry and inspection list)

## Firmware update

The update receiver is part of the running application on both models (bass `0x0000369c`), not a separate
bootloader. In update mode it:

- switches the SYNC-IN edge interrupts into interval-capture mode (timing the edges is the demodulation);
- matches the incoming header against `KORG SYSTEM FILE` and the header fields;
- runs a **version check**: the new version must be strictly newer, and an equal one is refused. Entering with
  MEMORY + PLAY skips the check;
- **erases the flash bank that holds the saved memories and settings** (bass `0x10000`, beats `0x8000`) and writes
  the received image there in 256-byte blocks, stepping the step LEDs as progress;
- compares the CRC of every 1,024-byte block (64 on the bass, 32 on the beats) with the footer;
- copies the image over the running one at `0x0`, comparing as it goes, and writes the memories and settings back.

So a power cut during reception loses the memories and settings. On the beats, the second flash bank (factory
patterns: code; PCM data: reported) is not in the 1.04 update file, but the receiver also accepts a second kind of
image for it, written straight to `0x10000` with a version check of its own. (code)

The bass application also contains a programmer for its touch controller: it clocks the 8 KB image at `0xE000` into
that chip. The beats calls one in its second flash bank. It ends at `P.End`, or `P.Er.` and a digit. It is entered by B29, and runs by itself if the
controller doesn't answer at power-on. (code)

### Custom firmware (feasibility only)

The WAV format and the receiver's gates (header magic, header fields, a version gate, per-packet checksums, block
CRCs) are known. A crafted image is therefore plausible in principle, and public projects do exactly that: for the bass
[REWORKD](https://github.com/labestiaroot/vbassreworkd) and
[a velocity and legato patch](https://github.com/mpasserini/volca-bass-custom-firmware), for the beats
[BEATROOTS](https://github.com/pauloricca/beatroots). This is a feasibility note, not a method. No image signature was found beyond the CRCs.

## Ghidra quick start

For your own session on your own copy of the bass 1.02 or beats 1.04 update ([FW1, FW2](https://wiki.jamtronix.com/volca/sources/index.md#firmware-builds-read)); we publish no image. The labels files are [ghidra-labels-bass.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/volca/ghidra-labels-bass.csv) and [ghidra-labels-beats.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/volca/ghidra-labels-beats.csv), a
first-pass file naming the anchors below, loaded by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py)
([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | decode the update WAV ([B1](#B1)–[B6](#B6)), expanding the fill packets and dropping the footer ([B7, B8](#B7)): bass 1.02 is 65,536 bytes, SHA-256 `c60221ac1f5bf20aa083e3ce7f9ef6dc6605416426c19dbb3c93924d80b8e628`; beats 1.04 is 32,768 bytes, SHA-256 `f4b2a947e2cd4c650dcf19166c91751bd4f977cfce3e2bf5a7bb9bf4ce445c15` | code |
| J2 | Language | `ARM:LE:32:Cortex` (Cortex-M3, Thumb-2), Ghidra's own, raw binary, base `0x0` ([H1](https://wiki.jamtronix.com/volca/hardware/index.md#H1)) | code |
| J3 | Memory blocks | the image at `0x0`; SRAM `0x20000000`, 8 KB; the MIDI UART at `0x40020000`; the flash journal (bass from `0x10000`, beats `0x8000`–`0xFFFF`) and the beats' second bank from `0x10000` are not in the update ([memory map](https://wiki.jamtronix.com/volca/hardware/index.md#memory-map)) | code |
| J4 | Entry points | the vector table at `0x0`: stack `0x20002000`, reset `0x10d` (Thumb, so the code is at `0x10c`) on both | code |
| J5 | Where to start | the routines table in [hardware.md](https://wiki.jamtronix.com/volca/hardware/index.md#memory-map) (R1–R7): MIDI transmit, the receive parser and the SysEx reply on both; on the bass also the update receiver `0x369c` and the routine at `0x8584` that loads the touch controller's image from `0xE000` | code |
| J6 | Traps | a decoder that skips the fill packets gives a bass image shorter than 64 KB that is right only below `0xB800`; one that keeps the footer adds 65 or 129 bytes at the end. Use the expanded image so the addresses match | code |

## Open questions

- The contents of the beats' second flash bank: its factory test and the touch-controller programming routine.
- Whether older bass firmware opens the factory test on PLAY + REC alone, which the service manual gives at one point.
