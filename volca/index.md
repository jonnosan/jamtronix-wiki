# Korg volca (first generation): volca bass and volca beats

The first-generation volcas run one codebase. This folder describes what the family shares once, and gives the
per-model differences in tables. Models read so far: **volca bass** and **volca beats**.

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Korg |
| I2 | Model(s) covered | volca bass, volca beats. The volca keys uses the same update modulation (with 512-byte packets) and, by its image, the same codebase (not read here). The **volca fm** has its own page, [volca-fm.md](volca-fm.md): documented MIDI, power-on keys and published work, no firmware read. The volca sample / kick / drum use a different update format and are not covered |
| I3 | Firmware studied | volca bass System Updater **1.02**; volca beats System Updater **1.04**, with 1.02 and 1.03 compared. Addresses are for bass 1.02 and beats 1.04 |
| I4 | Units examined | none: an off-line firmware read. Nothing here has been sent to a unit, so nothing is tagged "measured" except properties of the maker's update files |
| I5 | Findings as of | 16 Dec 2026 |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | the maker's charts: receive only, nothing transmitted, no SysEx | [midi-documented.md](midi-documented.md) |
| S2 | Undocumented MIDI | a transmit path and a SysEx pattern librarian, every accepted message traced | [midi-undocumented.md](midi-undocumented.md) |
| S3 | Hardware and memory map | from the images; the bass service manual for the part and the jacks | [hardware.md](hardware.md) |
| S4 | Boot and firmware update | the audio-over-SYNC-IN update format in full; power-on keys; factory test mode | [boot-and-firmware.md](boot-and-firmware.md) |
| S5 | File and filesystem formats | **both pattern formats decoded, every byte accounted for**; the flash journal and the global-settings record | [file-formats.md](file-formats.md) |
| S6 | Menu map | both models complete in normal running and at power-on, from the code and the manuals; the bass's factory test too; no remote navigation outside that test | [menu-map.md](menu-map.md) |
| S7 | volca fm | documented MIDI, power-on keys, the reported CPU and update encoding, and the unofficial firmware 1.08/1.09; no firmware read | [volca-fm.md](volca-fm.md) |

## What differs between the models

| ID | Item | volca bass | volca beats |
|---|---|---|---|
| V1 | SysEx model byte (`F0 42 3g 00 01 xx`) | `1F` | `1E` |
| V2 | Product word in patterns and in the update header | `B2 2F` | `A8 2F` |
| V3 | Pattern size | 256 bytes | 512 bytes |
| V4 | Pattern SysEx message length | 301 (current) / 302 (one memory) | 594 / 595 |
| V5 | Pattern tail | the magic repeated | active-step bitmap + `AA 55` |
| V6 | Application image | 65,536 bytes (includes a touch-controller image) | 32,768 bytes |
| V7 | Factory patterns | in the application image | in a second flash bank, in no update file |
| V8 | Channel of a unit with no saved global settings | 1 | 10 |
| V9 | Pattern journal in flash | from `0x10000`, one page per pattern | `0x8000`–`0xFFFF`, two pages per pattern |
| V10 | Sent on the unpopulated MIDI OUT besides clock and transport | a note per sounding step, CC 40–48 from the knobs | a note per trigger and knob CCs (code, a single read, not re-checked; notes also [reported](http://blog.utopianlabs.com/2013/09/korg-volca-beats-midi-out/)) |

## Main findings

- Against charts that mark **every Transmitted column ✕ and System Exclusive ✕ / ✕**, both models carry a **MIDI
  transmitter** (clock, Start, Stop, Song Position, Active Sensing; on the bass also notes and knob CCs) wired to
  an **unpopulated MIDI OUT**, and a **Korg SysEx pattern librarian**. (transmitter and librarian: code; the
  unpopulated OUT: documented for the bass, reported for the beats)
- The librarian is four functions: request the current pattern, request one memory, load the current pattern,
  load one memory. **The two loads need no MIDI OUT, so a host should be able to write patterns into a stock unit
  through MIDI IN.** There is no message for the global settings. (code; untried)
- A load is not validated: only the channel, the memory number and the byte count are tested. Framing errors show
  up at the next power-on, when the memory comes back as its last saved contents or the factory pattern. (code)
- **Both pattern formats are decoded in full.** The bass pattern is three 16-step sequences (note, slide time and
  key-LED index per step; step-on, active-step and slide bitmaps) plus one velocity row. The beats pattern is ten
  parts of sixteen step bytes (step-on in bit 7, stutter time below it), stutter-depth nibbles, and four PCM-speed
  motion lanes. The bass layout decodes the eight factory patterns in its image; the beats layout was exercised
  by running the firmware's own routines in a CPU emulator. (code)
- Firmware is delivered as **audio played into SYNC IN**: one square-wave cycle per bit, `KORG SYSTEM FILE`
  packets with data, fill and CRC-footer packet types. The receiver is part of the application. (measured from the
  maker's files; code)
- The SYNC input has exactly three uses (step clock, update receiver, factory self-test), and there is **no remote
  front panel**: no screen read (the display is LEDs) and no key injection, except inside the bass's factory test,
  which takes four step messages ([menu-map.md](menu-map.md), N4). (code)

## Sources

[sources.md](sources.md). Provenance tags are explained in the [top-level README](../README.md#provenance).


# Korg volca bass and volca beats: documented MIDI implementation

## Sources

Each model's owner's manual, Korg's MIDI implementation chart and Korg's MIDI implementation text. All describe
**receive only**: they state that nothing is transmitted and that there is no MIDI OUT jack. Details in
[sources.md](sources.md).

## Conventions

- **MIDI IN only**. (documented)
- One receive channel, 1–16, memorised; set by holding MEMORY at power-on and pressing a step key. (documented)
- Channel messages are received only when the global parameter **MIDI RX ShortMessage** is On; clock and
  transport only when **MIDI Clock Src** is Auto. (documented)
- A cable in SYNC IN replaces the internal step clock. (documented)

## Messages

### volca bass

| ID | Message | Function | Tag |
|---|---|---|---|
| M1 | Note On / Off | notes 0–127, velocity 1–127 | documented |
| M2 | Pitch Bend | received | documented |
| M3 | CC 5 | slide time (MIDI only) | documented |
| M4 | CC 11 | expression (MIDI only) | documented |
| M5 | CC 40 | octave | documented |
| M6 | CC 41 / 42 | LFO rate / LFO intensity | documented |
| M7 | CC 43 / 44 / 45 | VCO 1 / 2 / 3 pitch | documented |
| M8 | CC 46 / 47 | EG attack / EG decay-release | documented |
| M9 | CC 48 | cutoff EG intensity | documented |
| M10 | CC 49 | gate time (MIDI only) | documented |
| M11 | Song Position Pointer | selects a step 1–16 | documented |
| M12 | Clock / Start / Stop / Continue | followed when Clock Src = Auto | documented |
| M13 | Active Sensing, All Notes Off | received | documented |

### volca beats

| ID | Message | Function | Tag |
|---|---|---|---|
| M14 | Note On | one note per part: kick 36, snare 38, lo tom 43, hi tom 50, closed hat 42, open hat 46, clap 39, claves 75, agogo 67, crash 49 | documented |
| M15 | CC 40–49 | part level, in the part order of M14 | documented |
| M16 | CC 50–53 | PCM speed: clap, claves, agogo, crash | documented |
| M17 | CC 54 / 55 | stutter time / depth | documented |
| M18 | CC 56 / 57 / 58 | decay: tom / closed hat / open hat | documented |
| M19 | CC 59 | hat grain | documented |
| M20 | Song Position Pointer | selects a step 1–16 | documented |
| M21 | Clock / Start / Stop / Continue | followed when Clock Src = Auto | documented |

Both charts mark **every Transmitted column ✕** and **System Exclusive ✕ / ✕**.

## Where the unit differs from the documents

| ID | Document says | The firmware | Tag |
|---|---|---|---|
| X1 | nothing is transmitted | a transmit queue drives the MIDI UART with clock, Start, Stop, Song Position and Active Sensing; the bass also sends a Note On per sounding step and CC 40–48 from its knobs. The output goes to an unpopulated MIDI OUT, so a stock unit shows none of it | code |
| X2 | no System Exclusive | Identity Request and Korg Search Device are answered, and four pattern functions are handled; see [midi-undocumented.md](midi-undocumented.md) | code |
| X3 | bass: velocity 1–127 received | the note-on velocity is also **recorded per step** when recording from MIDI and played back, scaling the envelope level | code |
| X4 | bass: slide time CC 5 | recorded per step as 0–72, but playback only tests it for zero; a live CC 5 value of 0 suppresses every glide | code |
| X5 | the channel is memorised | a unit that has never saved its global settings starts on channel 1 (bass) or channel 10 (beats) | code |


# Korg volca bass and volca beats: undocumented MIDI

## Summary

Korg's charts for both models mark every Transmitted column ✕ and System Exclusive ✕ / ✕. The firmware of both
has:

- a **MIDI transmitter** feeding an unpopulated MIDI OUT;
- answers to the **Identity Request** and Korg's **Search Device** request;
- a **pattern librarian** of four SysEx functions: request or load the current pattern, request or load one of
  the eight memories.

Everything here is read from the firmware; on the beats the SysEx path was also run in a CPU emulator. Nothing was
sent to a unit. The two loads are receive-only, so they should work on a stock unit through MIDI IN; every dump
and reply needs a MIDI OUT fitted.

`g` below is the unit's MIDI channel minus 1. `mm` is the model byte: `1F` volca bass, `1E` volca beats.

## Messages

### Transmitted

| ID | Message | When | Model | Tag |
|---|---|---|---|---|
| U1 | `F8` Timing Clock | from the internal clock | both | code |
| U2 | `FA` Start, `FC` Stop | transport | both | code |
| U3 | `F2` Song Position | position (beats: behind a flag) | both | code |
| U4 | `FE` Active Sensing | sent by the application | both | code |
| U5 | `9g nn 7F` Note On, `8g nn 00` Note Off | every sequencer step that sounds | bass | code |
| U6 | `Bg cc vv`, cc 40–48 | knob movements | bass | code |
| U7 | SysEx replies and dumps | below | both | code |

Clock and SysEx share one transmit queue, so a dump captured while the clock runs can have `F8` or `FE` bytes
inside it: strip bytes of `F8` and above before unpacking.

### SysEx

Header `F0 42 3g 00 01 mm`. A message whose `g` is not the unit's own channel is ignored with no reply. After the
header exactly four function bytes are accepted. (The bass's factory test, once entered by hand, listens for
`F0 42 22 22 03 nn F7` instead; see [menu-map.md](menu-map.md), N4.)

| ID | Message | Length | What the unit does | Tag |
|---|---|---|---|---|
| U8 | `… 10 F7` | 8 | sends U10 from the working pattern | code |
| U9 | `… 1C nn F7`, nn 0–7 | 9 | sends U11 from memory nn | code |
| U10 | `… 40 <data> F7` | bass 301, beats 594 | as a load: stops the sequencer when `40` arrives, writes the bytes into the working pattern as they come, replies U12, then applies the pattern. No memory is written | code |
| U11 | `… 4C nn <data> F7` | bass 302, beats 595 | as a load: writes the bytes into memory nn (RAM) as they come, replies U12. The working pattern is not refreshed, even if nn is the selected memory, and playback continues | code |
| U12 | `… 23 F7` | 8 | reply: data load completed | code |
| U13 | `… 26 F7` | 8 | reply: data format error. Sent for any other function byte, nn above 7, `F7` before the last data byte, or a data byte after the last | code |
| U14 | `F0 7E <g or 7F> 06 01 F7` | 6 | Identity Reply `F0 7E 0g 06 02 42 mm 01 00 00 01 00 vv 00 F7` (vv = `02` on bass 1.02, `04` on beats 1.04) | code |
| U15 | `F0 42 50 00 ee F7` | 6 | Search Device reply `F0 42 50 01 0g ee mm 01 00 00 01 00 vv 00 F7` | code |

`<data>` is one pattern (bass 256 bytes, beats 512; layouts in [file-formats.md](file-formats.md)) in Korg's usual
7-bit packing: each group of up to seven data bytes is preceded by one byte holding their top bits, bit 0 for the
first. The last group is short, not padded: 256 bytes become 293, 512 become 586. There is no checksum.

The function bytes are the ones Korg documents for other products (`10` / `40` current pattern, `1C` / `4C` one
pattern: [volca fm2 MIDI implementation](https://www.korg.com/us/support/download/manual/0/892/4952/)). The
status replies (`23` load completed, `26` format error) and the 7-bit packing are also in the
[volca sample2 MIDI implementation](https://www.korg.com/us/support/download/manual/0/867/4951/).

### What a load does and does not check

| ID | Point | Behaviour | Tag |
|---|---|---|---|
| U16 | Validation | none beyond the channel, nn and the byte count. No magic, range or checksum test | code |
| U17 | Staging | none: bytes land as they arrive, so a message cut short leaves a partly written pattern (and gets U13) | code |
| U18 | Cut before any data | `40 F7` gets no reply on either model and has already stopped the sequencer; on the beats `4C F7` and `1C F7` also get none (bass: not read) | code |
| U19 | Other status bytes inside a message | real-time bytes pass through; any other status byte below `F0` ends the message silently | code |
| U20 | `40` while the sequencer is started again during the transfer | U12 is sent and the bytes are stored, but the derived state (active steps, flags, group) is not refreshed | code |
| U21 | Persistence | memories are written to flash only in the power-off sequence. At the next power-on a stored pattern is accepted only with correct framing; otherwise that memory returns to its previous contents or the factory pattern | code |
| U22 | A `10` dump | carries a few fields as they were at the last select, write or load, not as currently edited (bass: VCO group and active steps; beats: flags, stored PCM speeds, active steps) | code |

There is no message for the global settings, and no "all data" message.

## How it was found

The receive state machine of each image was read in full, from the header match (`42` then `50` or `3g`; `7E …
06 01`) to the `F7` dispatch that builds each reply, and the transmit side from the queue routine and each status
byte it is called with. For the pattern functions two readers worked independently, one from the sequencer's
reads and one from the edit, save and load writes, and a third re-read every claim in a fresh disassembly. On the
beats the receive and reply routines were also run in a CPU emulator with crafted messages (peripherals as plain
memory, no interrupts).

Pitfall worth knowing: the update stream has "fill" packets (see [boot-and-firmware.md](boot-and-firmware.md)). A
decoder that skips them produces a bass image that is correct only below `0xB800`.

## Open questions

- Whether a stock unit acts on U10 / U11 as the code reads, including at full MIDI speed (the receiver takes one
  byte per main-loop pass from a 256-byte ring).
- Byte-exact dumps from a unit with the MIDI OUT fitted, stopped and playing.
- What the beats sends besides clock and transport. A single read of its image found a Note On per trigger and
  CCs from the level and PCM-speed knobs; that read was not re-checked. Notes are also reported in the comments of
  a [MIDI OUT modification write-up](http://blog.utopianlabs.com/2013/09/korg-volca-beats-midi-out/).
- A Gearspace thread ([Volca (sample) firmware hack?](https://gearspace.com/threads/volca-sample-firmware-hack.1232112/))
  is reported to say that the fm, sample, kick and beats have undocumented SysEx pattern dumps needing a MIDI OUT
  modification. (reported; known here from search excerpts only, the thread itself was not read)


# Korg volca bass and volca beats: hardware

The CPU, memory map and peripheral addresses are read from the two firmware images, which have the same shape.
The part number, the unpopulated MIDI OUT and the sync input circuit are from the volca bass service manual; no
beats service manual was found.

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | CPU core | ARM Cortex-M3, Thumb-2 | code |
| H2 | Microcontroller | bass: Korg house-marked `XV09211YNPV25U` (about 100 pins), 10.000 MHz crystal. [REWORKD](https://github.com/labestiaroot/vbassreworkd) names it a Toshiba TMPM330 | documented (service manual); reported |
| H3 | Program memory | flash at `0x0`. Bass application 65,536 bytes; beats 32,768 bytes | code |
| H4 | RAM | 8 KB at `0x20000000`; initial stack pointer `0x20002000` | code |
| H5 | Build | release builds: no symbols, asserts or source paths | code |
| H6 | MIDI | MIDI IN fitted. Bass: a MIDI OUT footprint with the transmit line routed to the MCU, unpopulated. Beats: a transmit pad on the board | documented (bass service manual); [reported](http://blog.utopianlabs.com/2013/09/korg-volca-beats-midi-out/) (beats) |
| H7 | Display | LEDs: a 7-segment display and 16 step LEDs. No framebuffer | documented |

## Chips

| ID | Part / block | Role | Tag |
|---|---|---|---|
| C1 | MIDI UART | base `0x40020000`; transmit data register `0x400200c4`; receive by interrupt into a 256-byte ring | code |
| C2 | NVIC | `0xE000E100` | code |
| C3 | SYNC IN comparator | the jack feeds a transistor comparator that gives the MCU a digital edge, not an audio ADC. This is why the update audio is read as edge timing | documented (bass service manual) |
| C4 | Touch controller (bass) | a separate controller for the touch keyboard. The application image carries an 8 KB programming image for it at `0xE000` and a routine that clocks it into the chip. [REWORKD](https://github.com/labestiaroot/vbassreworkd) identifies a PSoC 1 on I2C | code; reported |

## Memory map

| ID | Address | Contents | Tag |
|---|---|---|---|
| M1 | `0x0` | vector table: stack `0x20002000`, reset `0x10d` on both models | code |
| M2 | bass `0xAF48` | the eight factory patterns, 256 bytes each | code |
| M3 | bass `0xE000` | touch-controller programming image | code |
| M4 | bass flash `0x10000` up | append journal: pattern pages and the global-settings page | code |
| M5 | beats flash `0x8000`–`0xFFFF` | append journal, 128 pages | code |
| M6 | beats flash `0x10000` up | second bank: factory patterns (found through a pointer at `0x10010`); not part of the system update | code |
| M7 | bass RAM `0x200012b4` | eight pattern memories, 256 bytes each; working pattern at `0x20001ab4`; sequencer run state at `0x200008bc` | code |
| M8 | beats RAM `0x20000000` | the 512-byte working pattern; eight memories at `0x200005f8`, 512 bytes each | code |
| M9 | `0x40020000` | MIDI UART | code |

Key routines, for anyone reading the same builds:

| ID | Routine | bass 1.02 | beats 1.04 |
|---|---|---|---|
| R1 | MIDI transmit enqueue | `0x00001bcc` | `0x00004654` |
| R2 | MIDI receive parser | `0x00001df8` | `0x0000488c` |
| R3 | SysEx reply header | `0x00001c66` | `0x000046f0` |
| R4 | Pattern address for memory n | `0x00006680` | `0x00002ed8` |
| R5 | Update receiver | `0x0000369c` | — |
| R6 | SYNC edge interrupts | `0x0000266c`, `0x000026cc` | — |
| R7 | SYNC self-test | `0x000097cc` | — |

## Sources

The two firmware images and the volca bass service manual. See [sources.md](sources.md).


# Korg volca bass and volca beats: boot and firmware

## Firmware images

The firmware update is **not** a MIDI file. Each System Updater ships a 16-bit 44.1 kHz mono WAV that is **played
into the SYNC IN jack**. The SYNC IN comparator (see [hardware.md](hardware.md)) turns the audio into digital
edges, so the receiver reads edge *timing*, not audio samples. Sizes and hashes are in [sources.md](sources.md).

### Audio modulation (measured from the maker's WAVs, 16 Dec 2026)

A near-square full-scale carrier where **one cycle = one bit**:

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
| B3 | header | `A9` + `KORG SYSTEM FILE` + fields + checksum (sum of the preceding payload bytes, low 8 bits) | measured from the files |
| B4 | data | `A9` + 256 data bytes + `55 55 55` + checksum (sum of the 256 data bytes, low 8 bits) | measured from the files |
| B5 | fill | `4E v ~v`: stands for one 256-byte packet filled with byte v | measured from the files; format from [Emil's decoder source](https://uglyduck.vajn.icu/ep/archive/2018/01/MIDI_Note_Velocity_for_Korg_Volca_FM.html) |
| B6 | footer | the last `A9` packet: one CRC-16 per 1,024-byte block of the image (reflected polynomial `0x8408`, initial value `0xFFFF`), then one byte = the sum of those CRC bytes. The packet closes with `FF FF FF` and has no checksum byte | measured from the files (every CRC matches); format from the same source |

Header fields after the magic, by the struct in that decoder source: a 4-byte device id (`B2 2F 00 FF` bass,
`A8 2F 00 FF` beats: its first two bytes are the product word found in every pattern), a block code, a count,
and the version as two bytes (`01 02`, `01 04`).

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
each mode shows and how to leave it: [menu-map.md](menu-map.md).

| ID | Combination | Mode | Tag |
|---|---|---|---|
| B9 | FUNC + PLAY | firmware update (display `UPdt`), to a newer version only | documented (update guide); code |
| B10 | REC | show the versions: system, touch panel and, on the beats, the second flash bank | documented (update guide); code |
| B11 | PLAY + REC + VCO2 | bass: factory test. VCO1, VCO3, FUNC or MEMORY as the third button enter it too, with other inspection lists | documented (service manual: VCO2); code |
| B26 | PLAY + REC + PART <, PART >, MUTE, FUNC or MEMORY | beats: factory test. Its program is in the second flash bank, which no update file carries | code |
| B27 | FUNC; MEMORY; FUNC + MEMORY | global settings; MIDI channel; restore the factory sequences | documented; code |
| B28 | MEMORY + PLAY | firmware update **without the version check** (`UPdt.`) | code |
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

## Open questions

- The contents of the beats' second flash bank: its factory test and the touch-controller programming routine.
- Whether older bass firmware opens the factory test on PLAY + REC alone, which the service manual gives at one point.


# Korg volca bass and volca beats: file and filesystem formats

Neither model has removable media. The stored user data is the **pattern** (eight memories and a working copy)
and one **global-settings record**. Patterns travel over MIDI as described in
[midi-undocumented.md](midi-undocumented.md); the same bytes are what sits in RAM and in flash.

All of it is read from the firmware. The bass layout was checked against the eight factory patterns in the bass
image: all 146 sounding steps decode to notes between A0 and C6 and the patterns read as music, where shifted
layouts do not. The beats image holds no factory patterns, so its layout rests on the code and on running the
firmware's own init, write, select and dump routines in a CPU emulator. Neither has been tried on a unit.

## Storage

| ID | Item | volca bass | volca beats | Tag |
|---|---|---|---|---|
| F1 | Pattern size | 256 bytes | 512 bytes | code |
| F2 | Memories in RAM | 8, at `0x200012b4` | 8, at `0x200005f8` | code |
| F3 | Working pattern (played and edited in place) | `0x20001ab4` | `0x20000000` | code |
| F4 | Flash | append journal from `0x10000`, one 256-byte page per pattern; the newest page for a memory wins | append journal `0x8000`–`0xFFFF`, two pages per pattern | code |
| F5 | When flash is written | only in the power-off sequence | the same | code |
| F6 | Factory patterns | eight, in the application image at `0xAF48` | in a second flash bank, in no update file | code |

At power-on each memory is filled from its newest valid journal record, else its factory pattern, else a blank
pattern. A journal record is valid only with the magic, the product word, the tail and a slot byte below 8.

## Formats

Multi-byte values are little-endian. In every step bitmap **bit 0 is step 1**.

### volca bass pattern (256 bytes)

`B` = `0x10 + 0x40 × q` for sequence q = 0, 1, 2 (VCO 1, 2, 3). `s` = step 0–15.

| ID | Offset | Size | Field | Encoding | Tag |
|---|---|---|---|---|---|
| F7 | `0x00` | 4 | magic | `53 45 01 00` | code |
| F8 | `0x04` | 2 | product word | `B2 2F` | code |
| F9 | `0x06` | 1 | slot byte | written by the unit: `FF` in the working pattern, the memory number in a flash page | code |
| F10 | `0x07` | 1 | VCO group | 0 = three separate sequences; 1 = VCO 1 and 2 play sequence 1, VCO 3 its own; 2 = all three play sequence 1 | code |
| F11 | `0x08` | 8 | unused | `FF` | code |
| F12 | `B+0x00` | 2 | step-on bitmap | bit set = the step sounds | code |
| F13 | `B+0x02` | 2 | active-step bitmap | bit set = the step is in the loop; 0 plays all sixteen | code |
| F14 | `B+0x04` | 2 | slide bitmap | bit set = the step is held for its full length and the next sounding step is not re-triggered | code |
| F15 | `B+0x06` | 10 | unused | `FF` in a blank pattern (factory patterns hold `FF 24` pairs here in unplayed sequences) | code |
| F16 | `B+0x10+3s` | 1 | note | MIDI note number; `FF` = nothing recorded, a rest whatever F12 says | code |
| F17 | `B+0x11+3s` | 1 | slide time | 0–72 (36 until a CC 5 has been received). Only zero / non-zero acts, and on the step being slid into | code |
| F18 | `B+0x12+3s` | 1 | key-LED index | 0–15: which keyboard key lights, 0 = leftmost. Display only | code |
| F19 | `0xD0+s` | 1 | velocity, one row shared by the three sequences | 1–127; `FF` plays as 127. Panel keys record 127 | code |
| F20 | `0xE0` | 28 | unused | `FF` | code |
| F21 | `0xFC` | 4 | magic again | `53 45 01 00` | code |

4 + 2 + 1 + 1 + 8 + 3 × 64 + 16 + 28 + 4 = 256.

- A step sounds only if its note is not `FF` and its step-on bit is set.
- In group 1 or 2 the grouped VCOs play the leader's block; their own blocks are kept but not played.
- A slide bit on a step that does not sound does nothing.
- Not in the pattern: tempo, octave, knob positions, VCO mutes, gate time, and the FUNC settings (LFO target and
  wave, VCO waveforms, sustain, amp EG), which are a RAM word set to the same value at every power-on.
- A writer should send F7, F8 and F21 exactly, F9 = `FF`, F10 in 0–2, unused bytes `FF`, non-zero active
  bitmaps, and for each sounding step a note, slide time `24` (36) and key index `(note − 21) mod 12`; velocity `7F`.

[REWORKD](https://github.com/labestiaroot/vbassreworkd), a custom-firmware project for the bass, publishes a
partial struct for this pattern. Against the code its magic, product word, slot byte and velocity row are right;
it marks `0x07` reserved, starts the parts at `0x08` and takes the step-on word for the active-step mask.

### volca beats pattern (512 bytes)

Parts 0–9 = kick, snare, lo tom, hi tom, closed hat, open hat, clap, claves, agogo, crash.

| ID | Offset | Size | Field | Encoding | Tag |
|---|---|---|---|---|---|
| F22 | `0x000` | 4 | magic | `53 45 01 00` | code |
| F23 | `0x004` | 2 | product word | `A8 2F` | code |
| F24 | `0x006` | 1 | slot byte | as F9 | code |
| F25 | `0x007` | 1 | flags | bit 0 = stutter motion on; bit 1 = PCM-speed motion on; bit 2 = global stutter (the stutter knobs act on all parts) | code |
| F26 | `0x008` | 4 | stored PCM speed: clap, claves, agogo, crash | `00`–`FE`; `FF` = none stored | code |
| F27 | `0x00C` | 160 | step bytes, `0x0C + part × 16 + step` | bit 7 = step on; bits 0–6 = stutter time recorded on the step, `7F` = none | code |
| F28 | `0x0AC` | 80 | stutter depth nibbles, `0xAC + part × 8 + step ÷ 2` | even step index in the low nibble, odd in the high; 0–14, with `F` the filler the firmware writes. Read only when the step's stutter time is not `7F` | code |
| F29 | `0x0FC` | 256 | PCM-speed motion, `0xFC + lane × 64 + step × 4 + point`; lanes = clap, claves, agogo, crash | four points per step, at ticks 0, 24, 48 and 72 of a 72-tick step, `00`–`FE`, linear between. Point 0 = `FF` means no motion on the step | code |
| F30 | `0x1FC` | 2 | active-step bitmap | bit set = the step is in the loop; 0 plays all sixteen | code |
| F31 | `0x1FE` | 2 | end marker | `AA 55` | code |

4 + 2 + 1 + 1 + 4 + 160 + 80 + 256 + 2 + 2 = 512.

- A block whose last two bytes are `01 00` is treated as an older layout: on select the unit overwrites the last
  four bytes with all-steps-active and the end marker. `01 00` is how the bass's closing magic ends, so the older
  layout most likely closed with the magic. (code; the identification is inferred) Beats 1.02 and 1.03 behave the
  same way.
- Stutter time t is a repeat period in ticks: t + 3 up to 106, steeper above. Stutter depth indexes a 16-entry
  table of per-repeat level multipliers. PCM speed is a three-segment curve; `80` is taken as normal speed
  (inferred).
- Not in the pattern: tempo, part levels, mutes, step jump, the analogue voice knobs.
- A writer should send F22, F23 and F31 exactly, F24 = `FF`, stutter time `7F` and motion `FF FF FF FF` where
  there is none, and F30 = `FF FF`.
- The blank pattern the firmware builds has kick on steps 1, 5, 9 and 13 and nothing else.

### Global-settings record (flash only)

One 256-byte journal page, the same on both models (bass: code; beats: inferred from the same default and scan).

| ID | Offset | Field | Tag |
|---|---|---|---|
| F32 | `0x00`, `0xFC` | `47 4C 4F 42` ("GLOB") | code |
| F33 | `0x08` | u16 flags, bit n−1 = the LED of step n in the power-on global editor: auto power-off, battery type, sync-out polarity, sync-in polarity, tempo range, MIDI clock source, MIDI short-message receive, sync unit. Default `0x61` | code |
| F34 | `0x0A` | MIDI channel − 1 | code |

This record is in no MIDI message.

### What is not yet decoded

- The purpose of the bytes the bass firmware never accesses (F11, F15, F20), and of the `01 00` after `53 45` in
  the magic.
- The volca beats factory patterns: not in any update file, so they need a dump from a unit.


# Korg volca bass and volca beats: menu map

Neither unit has menus. The panel has **modes**, chosen by a button or by FUNC + a button, and the four-character
display names the mode. A second set of modes is reached only by **holding keys at power-on**. States starting `bass.`
are the volca bass, states starting `beats.` the volca beats.

For bass 1.02 and beats 1.04, from the owner's manuals, the bass service manual and the firmware. No unit was examined.
Every mode the key handlers know is here; the beats' factory test is one closed box, because its program is in no
update file. "Code" for the display text means the text the firmware writes, not a photograph of it. Sound knobs don't
change the state and are left out. The format is explained in [the template](../TEMPLATE/menu-map.md).

## What the two share

- **FUNC and MEMORY are held, not toggled**, and so is MUTE on the beats. The mode lasts while the button is down.
  Below, `hold FUNC` and `release FUNC` are steps of their own; `FUNC` alone is a press. [code; the manuals describe
  holding FUNC, but MEMORY and MUTE as presses]
- **The transport is separate from the mode.** PLAY and REC work in every mode except step recording, and the mode
  stays on. So `bass.transport.*` and `beats.transport.*` are listed as seen from the start mode. [code]
- **Three modes stay on until FUNC is pressed**: active step, step recording, and slide edit (bass) or step jump
  (beats). The button used to enter blinks together with FUNC. Pressing FUNC ends the mode at once, so pressing the
  same chord again enters it afresh instead of switching it off. [documented (FUNC leaves); code (the rest)]
- **STEP MODE is remembered** under FUNC, MEMORY, active step and step recording: leaving them puts you back in step
  mode if it was on. Slide edit and step jump switch it off. [code]
- **Memories, MIDI channel and global settings are kept in RAM** and reach flash only when the unit is switched off
  with its switch, or by auto power-off. Pulling the power loses them. [code]
- Neither unit has the mode other volcas call flux. [documented; code]
- **Each step key has two lights**: the key itself, and an LED below it. Modes light the keys. The running light, the
  FUNC settings, the selected part (beats) and the battery use the LEDs below. [documented; code]
- **Two modes look like transport states**: PLAY blinking means active step, not a pause, and REC blinking
  **with** FUNC means step recording, not record-ready. The display settles it. [code]

Keys held at power-on are the same on both. The match is exact: with any other key down as well, or a step key touched,
the unit starts normally.

| ID | Held at power-on | What it does | Tag |
|---|---|---|---|
| K1 | REC | shows the versions | documented (update guide); code |
| K2 | FUNC | global settings | documented; code |
| K3 | MEMORY | MIDI channel | documented; code |
| K4 | FUNC+MEMORY | offers to restore the factory sequences | documented; code |
| K5 | FUNC+PLAY | firmware update, only to a **newer** version | documented (the keys); code (an equal version is refused) |
| K6 | MEMORY+PLAY | firmware update **without the version check** | code |
| K7 | FUNC+REC | reprograms the touch-panel controller if the stored image is newer than what it runs | code |
| K8 | MEMORY+REC | reprograms the touch-panel controller **always**. The unit also does this by itself if the panel doesn't answer at power-on | code |
| K9 | PLAY+REC and one of five other keys | factory test: VCO1, VCO2, VCO3, FUNC or MEMORY on the bass; PART <, PART >, MUTE, FUNC or MEMORY on the beats | documented (PLAY+REC+VCO2 on the bass); code (all ten) |

## Panel

Notes and the sound knobs can be worked over MIDI; see [midi-documented.md](midi-documented.md). No button can in normal running.

### Both

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | power switch | hold about 1 s until `OFF` shows (the code waits about 0.4 s). In normal running **this writes the memories and settings to flash**, with REC lit meanwhile | none | documented; code (the write, the time) |
| C2 | PLAY, REC, FUNC, MEMORY, STEP MODE | the modes: see Moves | none | documented |

### volca bass

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C3 | STEP 1–16 | keyboard, or the 16 steps, or a setting while FUNC or MEMORY is down | as a keyboard: notes | documented |
| C4 | OCTAVE | a knob: the keyboard's octave | CC 40 | documented |
| C5 | VCO1, VCO2, VCO3 | choose the oscillator to play and edit; a grouped one brings its whole group | none | documented; code (the group) |
| C6 | FUNC+VCO1, FUNC+VCO2, FUNC+VCO3 | mute or unmute it; with FUNC down the lit buttons are the unmuted ones | none | documented; code |
| C7 | FUNC+STEP 1–3 | group: three separate, 1+2 and 3, all three. Kept in the sequence | none | documented; code (kept) |
| C8 | FUNC+STEP 4–6 | LFO to amp, pitch, cutoff | none | documented |
| C9 | FUNC+STEP 7 | LFO wave: lit square, unlit triangle | none | documented |
| C10 | FUNC+STEP 8–10 | wave of VCO1, 2, 3: lit square, unlit saw | none | documented |
| C11 | FUNC+STEP 11, 12 | sustain; EG to amp | none | documented |
| C12 | FUNC+STEP 13 | clears the slides of the selected VCO; `S.LId` shows for about 1 s | none | documented; code |
| C13 | FUNC+STEP 14 | resets the active steps; `A.StP`. The manual says it turns them **off**, for the selected VCO; the code turns every step **on**, for all three | none | documented and code disagree |
| C14 | FUNC+STEP 15 | erases the selected VCO's sequence and its slides; `PArt` | none | documented; code |
| C15 | FUNC+STEP 16 | erases all three and their slides, and sets all active steps on; `ALL` | none | documented; code |
| C26 | FUNC + LFO RATE | a rate locked to the tempo, in nine doublings; `r` and the value show for about 1 s. Not in the manual | none | code |

C8–C11 are **not stored** anywhere: each power-on starts with settings 6 and 10 lit, and 1 for the group unless
the sequence says otherwise [code].

### volca beats

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C16 | STEP 1–10 | the parts: kick, snare, lo tom, hi tom, closed hat, open hat, clap, claves, agogo, crash. Playing one also **selects** it | notes | documented (the parts); code (it selects) |
| C17 | STEP 1–16 | in step mode, the steps of the selected part | none | documented |
| C18 | PART <, PART > | select the part, going round from 1 to 10. In step recording: back and forward | none | documented; code (round) |
| C19 | FUNC+STEP 1–10 | select a part without playing it | none | documented |
| C20 | FUNC+STEP 11, 12 | arm motion recording of STUTTER TIME and DEPTH; of PCM SPEED. Each switches itself off after one pass | none | documented |
| C21 | FUNC+STEP 13 | stutter on all parts instead of the selected one. Kept in the sequence | none | documented; code (kept) |
| C22 | FUNC+STEP 14 | all active steps on; `A.StP` shows for about 1 s | none | documented; code |
| C23 | FUNC+STEP 15 | erases the selected part; `PArt` | none | documented; code |
| C24 | FUNC+STEP 16 | erases all parts, sets all active steps on, switches stutter on all parts (C21) on and motion recording off; `ALL` | none | documented; code |
| C25 | PART LEVEL, PCM SPEED | act on the selected part; after a part change the level waits until the knob is turned. PCM SPEED does nothing unless the part is clap, claves, agogo or crash | CC 40–49, 50–53 | documented |
| C27 | FUNC + STUTTER TIME | one of eleven times locked to the tempo; `St.` and the value show for about 1 s. Not in the manual | none | code |

On both units, repeating a clear (C12–C15, C22–C24) straight away brings the old contents back [documented (bass);
code].

## Overview

```mermaid
stateDiagram-v2
    off --> bass_mode_keyboard: power on
    off --> bass_boot: power on, keys held
    off --> bass_test: PLAY, REC and a third key held
    bass_mode_keyboard --> bass_transport: PLAY or REC
    bass_mode_keyboard --> bass_mode_func: hold FUNC
    bass_mode_keyboard --> bass_mode_step: STEP MODE
    bass_mode_keyboard --> bass_mode_slide: FUNC+STEP MODE
    bass_mode_keyboard --> bass_mode_active_step: FUNC+PLAY
    bass_mode_keyboard --> bass_mode_step_rec: FUNC+REC
    bass_mode_keyboard --> bass_mode_load: hold MEMORY
    bass_mode_keyboard --> bass_mode_save: FUNC+MEMORY
    off --> beats_mode_live: power on
    off --> beats_boot: power on, keys held
    off --> beats_test: PLAY, REC and a third key held
    beats_mode_live --> beats_transport: PLAY or REC
    beats_mode_live --> beats_mode_func: hold FUNC
    beats_mode_live --> beats_mode_mute: hold MUTE
    beats_mode_func --> beats_mode_solo: hold MUTE
    beats_mode_live --> beats_mode_step: STEP MODE
    beats_mode_live --> beats_mode_step_jump: FUNC+STEP MODE
    beats_mode_live --> beats_mode_active_step: FUNC+PLAY
    beats_mode_live --> beats_mode_step_rec: FUNC+REC
    beats_mode_live --> beats_mode_load: hold MEMORY
    beats_mode_live --> beats_mode_save: FUNC+MEMORY
```

## States

### volca bass

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `bass.mode.keyboard` | `notE`; STEP MODE and FUNC dark; the VCO LEDs show what is selected | (home) | nothing; the steps play notes | documented; code (text) |
| S2 | `bass.mode.step` | `StEP`; STEP MODE lit; a key is lit where the selected VCO plays | STEP MODE | steps on and off. An empty step can't be switched on | documented; code (text) |
| S3 | `bass.mode.func` | `Func`; FUNC lit; the LEDs below steps 1–12 show the settings, the VCO buttons the **unmuted** VCOs | hold FUNC | C6–C15 | documented; code (text) |
| S4 | `bass.mode.slide` | `SLId`; STEP MODE and FUNC blink; a lit key slides into the next step | FUNC+STEP MODE | slide per step | documented; code (text) |
| S5 | `bass.mode.active-step` | `A.StP`; PLAY and FUNC blink, **even when stopped**; a lit key is played, a dark one skipped | FUNC+PLAY | active steps | documented; code (text) |
| S6 | `bass.mode.step-rec` | `S.rEc`; REC and FUNC blink; the LED below the current step, starting at 1 | FUNC+REC | the note of each step | documented; code (text) |
| S7 | `bass.mode.load` | `LoAd`; MEMORY lit; keys 1–8 lit, the last memory used **blinks**. After a load only the loaded one is lit | hold MEMORY | nothing | documented; code (text, keys, and that it is a hold) |
| S8 | `bass.mode.save` | `SAVE`; keys 1–8 lit, the last memory used blinks; once MEMORY is let go, MEMORY and FUNC blink too | FUNC+MEMORY | nothing | documented; code (text, LEDs) |
| S9 | `bass.transport.playing` | PLAY lit; a light runs along the LEDs below the steps | PLAY | as the mode | documented; code |
| S10 | `bass.transport.rec-ready` | REC blinks **and FUNC does not**; stopped | REC | nothing | documented; code |
| S11 | `bass.transport.recording` | PLAY and REC lit; the light runs | REC, PLAY | what you play is written | documented; code |
| S12 | `bass.boot.version` | PLAY blinks; the display alternates every 3 s: system version, then `P` and the panel's version | power-on: REC | nothing | documented (update guide); code |
| S13 | `bass.boot.global` | `GLob.`; PLAY and REC blink; keys 1–8 show the settings | power-on: FUNC | the eight global settings (below) | documented; code (text) |
| S14 | `bass.boot.midi-channel` | `Ch` and the number; its key lit; PLAY and REC blink | power-on: MEMORY | the MIDI channel, steps 1–16 | documented; code (text) |
| S15 | `bass.boot.factory-reset` | `Ld.Pr`; PLAY and REC blink | power-on: FUNC+MEMORY | nothing | documented; code |
| S16 | `bass.boot.update` | `UPdt`; waits for the update audio at SYNC IN; the steps then show progress. `End` when done: switch off. An error blinks the knobs and alternates `Err` with a reason | power-on: FUNC+PLAY | nothing | documented; code |
| S17 | `bass.boot.update-any` | `UPdt.`, with a last dot: the only sign that the version check is off | power-on: MEMORY+PLAY | nothing | code |
| S18 | `bass.boot.panel-update` | `P.LSt` and PLAY blinking if the panel is up to date, else as `bass.boot.panel-force` | power-on: FUNC+REC | nothing | code |
| S19 | `bass.boot.panel-force` | ends with `P.End`, or `P.Er.` and a digit, and stays there | power-on: MEMORY+REC | nothing | code |
| S20 | `bass.test.main.internal` | `tESt`, then `0.n` (inspection, step). Moves on by itself if it passes | power-on: PLAY+REC+VCO2 | nothing | documented; code |
| S21 | `bass.test.main.leds` | the versions, all LEDs together, the buttons, a slide along the touch strip, the key LEDs one by one, then the display's segments | power-on: PLAY+REC+VCO2, VCO1+FUNC | nothing | documented; code |
| S22 | `bass.test.main.knobs` | `3.n` | power-on: PLAY+REC+VCO2, VCO1+FUNC x2 | nothing | documented; code |
| S23 | `bass.test.main.sync` | `4.n`; SYNC OUT to SYNC IN: the cable must be **out** at 4.1 and **in** from 4.2 | power-on: PLAY+REC+VCO2, VCO1+FUNC x3 | nothing | documented; code |
| S24 | `bass.test.main.audio` | `5.n` | power-on: PLAY+REC+VCO2, VCO1+FUNC x4 | nothing | documented; code |
| S25 | `bass.test.main.power-off` | `15.n`; the last one | power-on: PLAY+REC+VCO2, VCO1+FUNC x5 | nothing | documented; code |
| S26 | `bass.test.standby` | **all LEDs blink**; the inspection number. Entered by hand, or by itself after an error | power-on: PLAY+REC+VCO2, VCO1+VCO2 | nothing | documented; code |
| S27 | `bass.test.choose` | `tESt`; VCO1–VCO3 and FUNC blink: waits for one of them | power-on: PLAY+REC+MEMORY | which inspections to run | code |
| S28 | `bass.test.other` | as `bass.test.main.internal`, with another list of inspections (below) | power-on: PLAY+REC+VCO3 | nothing | code |

### volca beats

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S29 | `beats.mode.live` | `LIVE`; STEP MODE, FUNC and MUTE dark | (home) | nothing; steps 1–10 play the parts | documented; code (text) |
| S30 | `beats.mode.step` | `StEP`; STEP MODE lit; a key is lit where the selected part plays | STEP MODE | steps on and off | documented; code (text) |
| S31 | `beats.mode.func` | `Func`; FUNC lit (the manual also says it blinks); the LEDs below the steps show the selected part and settings 11–13 | hold FUNC | C19–C24 | documented; code (text) |
| S32 | `beats.mode.mute` | `MutE`; MUTE lit; a lit key is a part that **sounds** | hold MUTE | mutes, steps 1–10 | documented; code (text, and that it is a hold) |
| S33 | `beats.mode.solo` | `SoLo`; MUTE lit; the keys as in mute | hold FUNC, hold MUTE | the one part that sounds, steps 1–10 | code |
| S34 | `beats.mode.step-jump` | `StP.J`; STEP MODE and FUNC blink | FUNC+STEP MODE | which step plays next | documented; code (text) |
| S35 | `beats.mode.active-step` | `A.StP`; PLAY and FUNC blink, **even when stopped**; a lit key is played, a dark one skipped | FUNC+PLAY | active steps | documented; code (text) |
| S36 | `beats.mode.step-rec` | `S.rEc`; REC and FUNC blink; the LED below the current step, starting at 1; lit keys are the parts on it | FUNC+REC | the parts on each step | documented; code (text) |
| S37 | `beats.mode.load` | `LoAd`; MEMORY lit; keys 1–8 lit, the last memory used **blinks**. After a load only the loaded one is lit | hold MEMORY | nothing | documented; code (text, keys, and that it is a hold) |
| S38 | `beats.mode.save` | `SAvE`; keys 1–8 lit, the last memory used blinks; once MEMORY is let go, MEMORY and FUNC blink too | FUNC+MEMORY | nothing | documented; code (text, LEDs) |
| S39 | `beats.transport.playing` | PLAY lit; a light runs along the LEDs below the steps | PLAY | as the mode | documented; code |
| S40 | `beats.transport.rec-ready` | REC blinks **and FUNC does not**; stopped | REC | nothing | documented; code |
| S41 | `beats.transport.recording` | PLAY and REC lit; the light runs | REC, PLAY | what you play is written | documented; code |
| S42 | `beats.boot.version` | as the bass, with a third number, `E` and the version of the second flash bank (`----` if it has none) | power-on: REC | nothing | documented (update guide); code (the third number) |
| S43 | `beats.boot.global` | `GLob`; PLAY and REC blink; keys 1–8 show the settings | power-on: FUNC | the eight global settings (below) | documented; code (text) |
| S44 | `beats.boot.midi-channel` | `Ch` and the number; its key lit; PLAY and REC blink | power-on: MEMORY | the MIDI channel, steps 1–16 | documented; code (text) |
| S45 | `beats.boot.factory-reset` | `Ld.Pr`; PLAY and REC blink | power-on: FUNC+MEMORY | nothing | documented; code |
| S46 | `beats.boot.update` | `UPdt`; as the bass | power-on: FUNC+PLAY | nothing | documented; code |
| S47 | `beats.boot.update-any` | `UPdt.`, with a last dot | power-on: MEMORY+PLAY | nothing | code |
| S48 | `beats.boot.panel-update` | `P.LSt` if the panel is up to date, else as `beats.boot.panel-force` | power-on: FUNC+REC | nothing | code |
| S49 | `beats.boot.panel-force` | as the bass | power-on: MEMORY+REC | nothing | code |
| S50 | `beats.test` | unknown: the program is in the second flash bank, which no update file carries | power-on: PLAY+REC+PART > | unknown | code (that it is entered) |

### Global settings

Steps 1–8 in `bass.boot.global` and `beats.boot.global`. The display shows the new value for a moment. (documented;
code for the display text, which differs from the manual's only in dots and capitals)

| ID | Step | Setting | Key lit | Key unlit | From the factory |
|---|---|---|---|---|---|
| G1 | 1 | auto power-off after 4 hours | on, `AP.on` | off, `AP.oF` | on |
| G2 | 2 | battery type | NiMH, `bt.nH` | alkaline, `bt.AL` | alkaline |
| G3 | 3 | SYNC OUT polarity | fall, `So.Lo` | rise, `So.HI` | rise |
| G4 | 4 | SYNC IN polarity | fall, `SI.Lo` | rise, `SI.HI` | rise |
| G5 | 5 | tempo range | full, 10–600, `tP.FL` | narrow, 56–240, `tP.nr` | narrow |
| G6 | 6 | MIDI Clock Src | Auto, `CL.At` | Internal, `CL.In` | Auto |
| G7 | 7 | MIDI RX ShortMessage (notes, CCs) | on, `St.on` | off, `St.oF` | on |
| G8 | 8 | steps per sync pulse | 1, `StP.1` | 2, `StP.2` | 2 |

### Which inspections the bass test runs

The third key picks the list (code; the second row is also the service manual's order). In `bass.test.choose` the key
is pressed after `tESt` appears. What each number tests is in [boot-and-firmware.md](boot-and-firmware.md).

| ID | Held with PLAY and REC | Pressed in `bass.test.choose` | Inspections |
|---|---|---|---|
| L1 | VCO1 | | 0, 7, 15 |
| L2 | VCO2, or FUNC | VCO3 | 0, 1, 3, 4, 5, 15 |
| L3 | VCO3 | | 0, 1, 3, 4, 15 |
| L4 | | VCO1 | 0, 1, 3, 4, 6, 7, 15 |
| L5 | | VCO2 | 0, 1, 15 |
| L6 | | FUNC | 0, 13, 15 (13 reads out the VCO self-tuning table: VCO, reference point, value in per cent; FUNC steps through all twelve) |
| L7 | | no key; only the message in N5 | 0, 14, 15 |

Inspections 2 and 8 of the service manual are empty in 1.02 and in no list. 13 isn't in the manual.

## Moves

### volca bass

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `bass.mode.keyboard` | the name scrolls past and the LEDs below the steps show the battery while the VCOs tune themselves; wait for `notE` | none | documented; code |
| M2 | `bass.mode.keyboard`, `bass.transport.*`, `bass.mode.slide`, `bass.mode.active-step` | STEP MODE | `bass.mode.step` | from slide or active step it ends that mode first; if step mode was on before active step, you land in the keyboard instead | none | documented; code |
| M3 | `bass.mode.step` | STEP MODE | `bass.mode.keyboard` | | none | documented |
| M4 | `bass.mode.*`, `bass.transport.*` | hold FUNC | `bass.mode.func` | ends slide, active step, step recording and a waiting save. If MEMORY was down first, its mode ends | none | documented; code |
| M5 | `bass.mode.func` | release FUNC | `bass.mode.keyboard` | or step mode if it was on | none | documented; code |
| M6 | `bass.mode.slide`, `bass.mode.active-step`, `bass.mode.step-rec` | FUNC | `bass.mode.keyboard` | or step mode, if it was on before active step or step recording | none | documented; code |
| M7 | `bass.mode.keyboard`, `bass.mode.step`, `bass.mode.active-step`, `bass.mode.step-rec`, `bass.transport.*` | FUNC+STEP MODE | `bass.mode.slide` | step mode is switched off for good | none | documented; code |
| M8 | `bass.mode.keyboard`, `bass.mode.step`, `bass.mode.slide`, `bass.mode.step-rec`, `bass.transport.*` | FUNC+PLAY | `bass.mode.active-step` | doesn't start or stop playback | none | documented; code |
| M9 | `bass.mode.keyboard`, `bass.mode.step`, `bass.mode.slide`, `bass.mode.active-step`, `bass.transport.*` | FUNC+REC | `bass.mode.step-rec` | stops playback and recording | none | documented; code |
| M10 | `bass.mode.keyboard`, `bass.mode.step`, `bass.mode.slide`, `bass.mode.active-step`, `bass.transport.*` | hold MEMORY | `bass.mode.load` | ignored in step recording. From a waiting save it goes to load | none | documented; code |
| M11 | `bass.mode.load` | release MEMORY | `bass.mode.keyboard` | or the mode it was pressed in | none | code |
| M12 | `bass.mode.load` | STEP 1–8 | same | loads that memory; `Mry n` shows for about 4 s. Keep MEMORY down. Playing: from the next step, without losing its place, and recording ends. Steps 9–16 do nothing | none; see N3 | documented; code |
| M13 | `bass.mode.keyboard`, `bass.mode.step`, `bass.mode.slide`, `bass.mode.active-step`, `bass.transport.*` | FUNC+MEMORY | `bass.mode.save` | **FUNC first.** Both may then be let go: it waits for a step. From step recording too, since FUNC ends that first | none | documented; code |
| M14 | `bass.mode.save` | STEP 1–8 | `bass.mode.keyboard` | saves there; `SAVE` shows for about 1 s. Leaves once MEMORY and FUNC are up. Playing: saved at the next step | none | documented; code |
| M15 | `bass.mode.save` | FUNC | `bass.mode.keyboard` | without saving, while it waits with both buttons up | none | code |
| M16 | `bass.mode.keyboard`, `bass.mode.step`, `bass.mode.slide`, `bass.mode.active-step` | PLAY | `bass.transport.playing` | always from the first step; the mode stays on | Start FA and a running clock, see N2 | documented; code |
| M17 | `bass.transport.playing`, `bass.transport.recording` | PLAY | `bass.mode.keyboard` | stops, and ends recording too | Stop FC, see N2 | documented; code |
| M18 | `bass.mode.keyboard`, `bass.mode.step`, `bass.mode.slide`, `bass.mode.active-step` | REC | `bass.transport.rec-ready` | | none | documented |
| M19 | `bass.transport.rec-ready` | REC | `bass.mode.keyboard` | | none | code |
| M20 | `bass.transport.rec-ready` | PLAY | `bass.transport.recording` | | none | documented |
| M21 | `bass.transport.rec-ready` | STEP 1–16 | `bass.transport.recording` | **the first note played starts it too** (from the keyboard, not step mode) | any note on the unit's channel, in any mode | code |
| M22 | `bass.transport.playing` | REC | `bass.transport.recording` | from the current step | none | documented |
| M23 | `bass.transport.recording` | REC | `bass.transport.playing` | plays on | none | documented |
| M24 | `bass.mode.step-rec` | STEP 1–16 | same | writes the note; letting go moves to the next step | a note on the unit's channel; note off moves on | documented; code |
| M25 | `bass.mode.step-rec` | PLAY | same | plays the step, moves on | none | documented; code |
| M26 | `bass.mode.step-rec` | REC | same | **clears** the step, moves on | none | documented; code |
| M27 | `bass.mode.func` | STEP 13–16 | same | clears (C12–C15) | none | documented; code |
| M28 | `off` | power-on: REC | `bass.boot.version` | | none | documented (update guide); code |
| M29 | `off` | power-on: FUNC | `bass.boot.global` | | none | documented; code |
| M30 | `off` | power-on: MEMORY | `bass.boot.midi-channel` | | none | documented; code |
| M31 | `off` | power-on: FUNC+MEMORY | `bass.boot.factory-reset` | | none | documented; code |
| M32 | `off` | power-on: FUNC+PLAY | `bass.boot.update` | | none | documented; code |
| M33 | `off` | power-on: MEMORY+PLAY | `bass.boot.update-any` | | none | code |
| M34 | `off` | power-on: FUNC+REC | `bass.boot.panel-update` | | none | code |
| M35 | `off` | power-on: MEMORY+REC | `bass.boot.panel-force` | | none | code |
| M36 | `bass.boot.global`, `bass.boot.midi-channel` | REC | `bass.mode.keyboard` | keeps the changes and starts. The manual calls it a restart | none | documented; code (the MIDI channel) |
| M37 | `bass.boot.global`, `bass.boot.midi-channel`, `bass.boot.factory-reset` | PLAY | `bass.mode.keyboard` | drops the changes and starts | none | documented; code (the MIDI channel) |
| M38 | `bass.boot.factory-reset` | REC | `bass.mode.keyboard` | **replaces all 8 memories** | none | documented; code |
| M39 | `bass.boot.version` | PLAY | `bass.mode.keyboard` | | none | code |
| M40 | `bass.boot.panel-update` | PLAY | `bass.mode.keyboard` | only if it shows `P.LSt` | none | code |
| M41 | `off` | power-on: PLAY+REC+VCO2 | `bass.test.main.internal` | let go when `tESt` shows. FUNC instead of VCO2 does the same | none | documented; code |
| M42 | `off` | power-on: PLAY+REC+VCO1 | `bass.test.other` | list L1 | none | code |
| M43 | `off` | power-on: PLAY+REC+VCO3 | `bass.test.other` | list L3 | none | code |
| M44 | `off` | power-on: PLAY+REC+MEMORY | `bass.test.choose` | | none | code |
| M45 | `bass.test.choose` | VCO3 | `bass.test.main.internal` | list L2 | none | code |
| M46 | `bass.test.choose` | VCO1 | `bass.test.other` | list L4 | none | code |
| M47 | `bass.test.choose` | VCO2 | `bass.test.other` | list L5 | none | code |
| M48 | `bass.test.choose` | FUNC | `bass.test.other` | list L6 | none | code |
| M49 | `bass.test.choose` | remote: step key | `bass.test.other` | list L7, the touch-sensor readout: no key gives it. 01 to 03 give list L4 | `F0 42 22 22 03 00 F7` | code |
| M50 | `bass.test.main.*` | VCO1+FUNC | next | leaves the inspection unfinished | `F0 42 22 22 03 02 F7` | documented; code |
| M51 | `bass.test.main.*` | VCO1+VCO3 | prev | | `F0 42 22 22 03 03 F7` | documented; code |
| M52 | `bass.test.main.*`, `bass.test.other` | FUNC | same | the next step; after the last one, the next inspection. In inspection 3, and at 4.2, straight to the next inspection; at 4.3 and 4.5 only VCO2 goes on (or this message) | `F0 42 22 22 03 00 F7` | documented; code |
| M53 | `bass.test.main.*`, `bass.test.other` | VCO3 | same | the step before; in inspection 3, and at 4.2, the inspection before; ignored at 4.3 and 4.5 | `F0 42 22 22 03 01 F7` | documented; code |
| M54 | `bass.test.main.*`, `bass.test.other` | VCO1+VCO2 | `bass.test.standby` | | none | documented; code |
| M55 | `bass.test.standby` | VCO2 | `bass.test.main.*` | runs the inspection shown, in whichever list was chosen | `F0 42 22 22 03 00 F7` | documented; code |
| M56 | `bass.test.standby` | VCO1+FUNC | same | shows the next inspection, VCO1+VCO3 the one before. The manual gives FUNC and VCO3 **alone**; the code ignores those here | `F0 42 22 22 03 02 F7` | documented and code disagree |
| M57 | `bass.test.standby` | VCO1+VCO2 | same | after an error: the inspection, then the two error values. One line of the manual gives MEMORY+STEP MODE instead, which the code doesn't have | `F0 42 22 22 03 01 F7` | documented; code |

### volca beats

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M58 | `off` | power-on | `beats.mode.live` | the name scrolls past and the LEDs below the steps show the battery; wait for `LIVE` | none | documented; code |
| M59 | `beats.mode.live`, `beats.transport.*`, `beats.mode.step-jump`, `beats.mode.active-step` | STEP MODE | `beats.mode.step` | from step jump or active step it ends that mode first; if step mode was on before active step, you land in live instead. While MUTE or MEMORY is held it ends that hold too | none | documented; code |
| M60 | `beats.mode.step` | STEP MODE | `beats.mode.live` | | none | documented |
| M61 | `beats.mode.*`, `beats.transport.*` | hold FUNC | `beats.mode.func` | ends step jump, active step, step recording and a waiting save. If MEMORY or MUTE was down first, its mode ends | none | documented; code |
| M62 | `beats.mode.func` | release FUNC | `beats.mode.live` | or step mode if it was on | none | documented; code |
| M63 | `beats.mode.step-jump`, `beats.mode.active-step`, `beats.mode.step-rec` | FUNC | `beats.mode.live` | or step mode, if it was on before active step or step recording | none | documented; code |
| M64 | `beats.mode.live`, `beats.mode.step`, `beats.mode.active-step`, `beats.mode.step-rec`, `beats.transport.*` | FUNC+STEP MODE | `beats.mode.step-jump` | step mode is switched off for good | none | documented; code |
| M65 | `beats.mode.live`, `beats.mode.step`, `beats.mode.step-jump`, `beats.mode.step-rec`, `beats.transport.*` | FUNC+PLAY | `beats.mode.active-step` | doesn't start or stop playback | none | documented; code |
| M66 | `beats.mode.live`, `beats.mode.step`, `beats.mode.step-jump`, `beats.mode.active-step`, `beats.transport.*` | FUNC+REC | `beats.mode.step-rec` | stops playback and recording | none | documented; code |
| M67 | `beats.mode.live`, `beats.mode.step`, `beats.mode.step-jump`, `beats.mode.active-step`, `beats.transport.*` | hold MUTE | `beats.mode.mute` | ignored in step recording | none | documented; code |
| M68 | `beats.mode.mute`, `beats.mode.solo` | release MUTE | `beats.mode.live` | or the mode it was pressed in. The mutes stay | none | code |
| M69 | `beats.mode.func` | hold MUTE | `beats.mode.solo` | **FUNC first**, the other way round gives FUNC. FUNC may then be let go | none | code |
| M70 | `beats.mode.mute` | STEP 1–10 | same | mutes or unmutes that part | none | documented |
| M71 | `beats.mode.solo` | STEP 1–10 | same | only that part sounds; the same step again unmutes all | none | code |
| M72 | `beats.mode.mute`, `beats.mode.solo` | STEP 16 | same | unmutes all; again: the earlier mutes return | none | documented (unmutes); code |
| M73 | `beats.mode.live`, `beats.mode.step`, `beats.mode.step-jump`, `beats.mode.active-step`, `beats.transport.*` | hold MEMORY | `beats.mode.load` | ignored in step recording. From a waiting save it goes to load | none | documented; code |
| M74 | `beats.mode.load` | release MEMORY | `beats.mode.live` | or the mode it was pressed in | none | code |
| M75 | `beats.mode.load` | STEP 1–8 | same | loads that memory; `Mry n` shows for about 4 s. Keep MEMORY down. Playing: at the next step, and recording ends | none; see N3 | documented; code |
| M76 | `beats.mode.live`, `beats.mode.step`, `beats.mode.step-jump`, `beats.mode.active-step`, `beats.transport.*` | FUNC+MEMORY | `beats.mode.save` | **FUNC first.** Both may then be let go: it waits for a step. From step recording too, since FUNC ends that first | none | documented; code |
| M77 | `beats.mode.save` | STEP 1–8 | `beats.mode.live` | saves there; `SAvE` shows for about 1 s. Leaves once MEMORY and FUNC are up. Playing: at the next step, and recording ends | none | documented; code |
| M78 | `beats.mode.save` | FUNC | `beats.mode.live` | without saving, while it waits with both buttons up | none | code |
| M79 | `beats.mode.live`, `beats.mode.step`, `beats.mode.step-jump`, `beats.mode.active-step` | PLAY | `beats.transport.playing` | the mode stays on | Start FA and a running clock, see N2 | documented; code |
| M80 | `beats.transport.playing`, `beats.transport.recording` | PLAY | `beats.mode.live` | stops, and ends recording too | Stop FC, see N2 | documented; code |
| M81 | `beats.mode.step-jump` | STEP 1–16 | same | playing: jumps to that step; **held**, it repeats, and several held steps are played in turn. Stopped: the manual says playback starts there; in the code it only chooses the step, and PLAY starts it | none | documented and code disagree (stopped); code (held) |
| M82 | `beats.mode.live`, `beats.mode.step`, `beats.mode.step-jump`, `beats.mode.active-step` | REC | `beats.transport.rec-ready` | | none | documented |
| M83 | `beats.transport.rec-ready` | REC | `beats.mode.live` | | none | code |
| M84 | `beats.transport.rec-ready` | PLAY | `beats.transport.recording` | | none | documented |
| M85 | `beats.transport.rec-ready` | STEP 1–10 | `beats.transport.recording` | **the first part played starts it too** (from live, not from step mode) | a part's note on the unit's channel, in any mode; it doesn't select the part | code |
| M86 | `beats.transport.playing` | REC | `beats.transport.recording` | from the current step | none | documented |
| M87 | `beats.transport.recording` | REC | `beats.transport.playing` | plays on | none | code |
| M88 | `beats.mode.step-rec` | STEP 1–10 | same | writes the parts pressed together; moves on when all are up | none | documented; code |
| M89 | `beats.mode.step-rec` | PART > | same | plays the step, moves on; PLAY does the same, PART < moves back | none | documented; code |
| M90 | `beats.mode.step-rec` | REC | same | **clears** the step, moves on | none | documented; code |
| M91 | `beats.mode.func` | STEP 14–16 | same | clears (C22–C24) | none | documented; code |
| M92 | `off` | power-on: REC | `beats.boot.version` | | none | documented (update guide); code |
| M93 | `off` | power-on: FUNC | `beats.boot.global` | | none | documented; code |
| M94 | `off` | power-on: MEMORY | `beats.boot.midi-channel` | | none | documented; code |
| M95 | `off` | power-on: FUNC+MEMORY | `beats.boot.factory-reset` | | none | documented; code |
| M96 | `off` | power-on: FUNC+PLAY | `beats.boot.update` | | none | documented; code |
| M97 | `off` | power-on: MEMORY+PLAY | `beats.boot.update-any` | | none | code |
| M98 | `off` | power-on: FUNC+REC | `beats.boot.panel-update` | | none | code |
| M99 | `off` | power-on: MEMORY+REC | `beats.boot.panel-force` | | none | code |
| M100 | `beats.boot.global`, `beats.boot.midi-channel` | REC | `beats.mode.live` | keeps the changes and starts. The manual calls it a restart | none | documented; code (the MIDI channel) |
| M101 | `beats.boot.global`, `beats.boot.midi-channel`, `beats.boot.factory-reset` | PLAY | `beats.mode.live` | drops the changes and starts | none | documented; code (the MIDI channel) |
| M102 | `beats.boot.factory-reset` | REC | `beats.mode.live` | **replaces all 8 memories** | none | documented; code |
| M103 | `beats.boot.version` | PLAY | `beats.mode.live` | | none | code |
| M104 | `beats.boot.panel-update` | PLAY | `beats.mode.live` | only if it shows `P.LSt` | none | code |
| M105 | `off` | power-on: PLAY+REC+PART > | `beats.test` | also with PART <, MUTE, FUNC or MEMORY as the third key | none | code |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Load a sequence | `bass.mode.load`, `beats.mode.load` | **keep MEMORY down**, press STEP 1–8 | documented; code |
| T2 | Save a sequence | `bass.mode.save`, `beats.mode.save` | press STEP 1–8, then at the end switch off with the switch, not at the plug | documented; code |
| T3 | Record while playing along | `bass.transport.rec-ready`, `beats.transport.rec-ready` | press PLAY, or just play | documented; code |
| T4 | Enter notes step by step | `bass.mode.step-rec`, `beats.mode.step-rec` | a key per step; FUNC when done | documented |
| T5 | Shorten or thin the loop | `bass.mode.active-step`, `beats.mode.active-step` | switch steps off; FUNC when done | documented |
| T6 | Solo a drum | `beats.mode.solo` | press the part; STEP 16 for all | code |
| T7 | Set the MIDI channel | `bass.boot.midi-channel`, `beats.boot.midi-channel` | a step 1–16, REC, later switch off with the switch | documented; code |
| T8 | Follow MIDI clock, or ignore it | `bass.boot.global`, `beats.boot.global` | STEP 6: lit follows, unlit doesn't; REC, later switch off with the switch | documented; code |
| T9 | See the firmware version | `bass.boot.version`, `beats.boot.version` | read; PLAY to start | documented (update guide); code |
| T10 | Get the factory sequences back | `bass.boot.factory-reset`, `beats.boot.factory-reset` | REC; see H2 | documented; code |
| T11 | Run the factory test (bass) | `bass.test.main.internal` | FUNC for each next step, VCO2 at 4.3 and 4.5. SYNC wants a cable (S23), and the manual sets VOLUME and CUTOFF to maximum and PEAK to minimum first | documented; code |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | M14, M77 | overwrites that memory, with no question | documented; code |
| H2 | M38, M102 | replaces all eight memories. Flash still holds the old ones until the unit is switched off with its switch, so pulling the power before that should bring them back | documented; code (flash); inferred (pulling the power) |
| H3 | M12, M75 | the sequence being edited is replaced; it is gone unless saved | code |
| H4 | M27, M91 | clears at one press. The same press again undoes it, but only before anything else is written | documented (bass); code |
| H5 | M26, M90 | in step recording REC means "clear this step" | documented; code |
| H6 | `bass.boot.panel-force`, `beats.boot.panel-force` | rewrites the touch-panel controller at once, with no question. If it is cut off, the step keys may be dead until it has been run again | code; inferred (the last part) |
| H7 | `bass.boot.panel-update`, `beats.boot.panel-update` | the same, when the stored image is newer | code |
| H8 | The two update modes | harmless until audio is fed to SYNC IN. **As soon as a valid file starts, the flash that holds the eight memories and the settings is erased** and used for the new image; they are written back at the end, or after an error. Cut the power in between and they are lost. Cutting it during the last copy, over the running firmware, leaves no working copy. Every 1 KB block is checked before the new one is taken. The one without the version check also takes older or equal versions | documented (don't switch off); code; inferred (the last part) |
| H9 | Pulling the power | everything saved, set or reset since the last proper switch-off is lost. Switching off **inside** a power-on editor doesn't store it either: leave with REC first. In the bass factory test the switch works and stores nothing; in the updater it works only while waiting or after an error | code |
| H10 | MEMORY first, then FUNC | in this order FUNC wins and a step key then changes a setting or, at 13–16, clears. For saving, FUNC goes down first | code |
| H11 | Battery reading at power-on | all LEDs lit means full, but with a mains adaptor the number means nothing | documented |
| H12 | Low battery | `bt.Lo` blinks, then the unit switches itself off; in normal running that stores the memories as the switch does. Auto power-off counts down for its last 30 s | documented; code |

## Remote navigation

**Not in normal running, on either unit.** No message presses a button, and nothing reports the display or the LEDs
[code]. MIDI can play, set the sound knobs and run the transport; the mode has to be set by hand.

**The bass factory test is the exception.** Once it has been entered by hand, it can be stepped through by SysEx on
MIDI IN. Nothing comes back, so a person has to read the display. [code; untried]

| ID | Rule for a script | Tag |
|---|---|---|
| N1 | The modes can't be read back. Start from a power-on, or have someone press FUNC once: that ends every mode that stays on except step mode, which needs STEP MODE if that button is lit | code |
| N2 | Start `FA`, Stop `FC`, Continue `FB` and Song Position work the transport if MIDI Clock Src is Auto (G6). The steps then follow the incoming clock, so send `F8` too. On the beats Start and Continue also end step recording | documented; inferred (the last part) |
| N3 | A memory can't be *selected* by MIDI, but a sequence can be sent: one SysEx writes the sequence being edited (and stops the unit), another writes a memory. See [midi-undocumented.md](midi-undocumented.md) | code |
| N4 | In the bass test: `F0 42 22 22 03 nn F7`, nn 00 next step, 01 previous step, 02 next inspection, 03 previous inspection. In standby 00 starts the inspection. There is no message for going to standby | code |
| N5 | `F0 42 22 22 03 00 F7` at `bass.test.choose` picks the touch-sensor list (L7), which no key does | code |
| N6 | `F0 42 22 22 03 11 05 xx F7` goes to step xx of inspection 5, and only works while that one is running | code |
| N7 | The test can't be entered by MIDI, and outside it these messages are ignored | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Nothing here has been seen on a unit. Most worth a look: that MEMORY and MUTE only work while held, SOLO on the beats, the first note starting a recording, and FUNC+STEP 14 on the bass |
| Q2 | What the beats shows and runs in its factory test, and what its five entries do differently: each passes the program its own code. The program can't be read from an update |
| Q3 | Whether PLAY+REC alone, which the service manual gives at one point, opened the test on older bass firmware. In 1.02 it doesn't |
| Q4 | Which unit the tempo-locked values of C26 and C27 count in |
| Q5 | How long each knob's value stays on the display before the mode name returns |


# Korg volca (first generation): sources

## Documents

| ID | Title | Version / date | Where from | Used for |
|---|---|---|---|---|
| D1 | volca bass owner's manual | 2013 | korg.com support | sync jacks, global parameters, sequencer functions, MIDI channel |
| D2 | volca bass MIDI implementation chart | v1.01, 2013 | korg.com support | the documented receive set; the "nothing transmitted / no SysEx" rows |
| D3 | volca bass MIDI implementation (text) | rev 0.01, 2013 | korg.com support | CC numbers, Song Position scope |
| D4 | volca bass service manual | 2013 | hardware-project archive (community-hosted) | the main part number, 10 MHz crystal, the SYNC comparator, the unpopulated MIDI OUT, the test-mode entry and inspection list |
| D5 | volca beats owner's manual | 2024 edition | korg.com support | parts, FUNC key functions, global parameters |
| D6 | volca beats MIDI implementation chart and text | v1.00 / rev 0.01, 2013 | korg.com support | notes per part, CC numbers, the "nothing transmitted / no SysEx" rows |
| D7 | [volca sample2 MIDI implementation](https://www.korg.com/us/support/download/manual/0/867/4951/) | Korg | korg.com support | status replies and the 7-bit packing (its own function bytes differ) |
| D8 | [volca fm2 MIDI implementation](https://www.korg.com/us/support/download/manual/0/892/4952/) | Korg | korg.com support | the same four function bytes as these two models, documented |
| D9 | [volca fm MIDI implementation](https://www.korg.com/us/support/download/manual/0/558/2963) (text) and [chart](https://www.korg.com/us/support/download/manual/0/558/2974) | 8 Apr 2016 | korg.com support | the fm's receive set ([volca-fm.md](volca-fm.md)) |
| D10 | volca fm owner's manual ([third-party copy](https://www.manualslib.com/manual/1423127/Korg-Volca-Fm.html)) | 2016 | korg.com support | the fm's power-on keys |
| D11 | [volca fm System Updater 1.07](https://www.korg.com/us/support/download/software/0/558/3012/) | 10 Sep 2019 | korg.com support | the maker's latest fm firmware (not read) |

## Firmware builds read

| ID | File | Size | SHA-256 | Where from |
|---|---|---|---|---|
| FW1 | `volcabass_sys_0102.wav` (volca bass System Updater 1.02) | 16,001,884 bytes | `a2bea4d82ec7d65d585e9fcc8d9f3df4445f9a3b68cad91a718b8462ef35610f` | Korg's System Updater, korg.com support → volca bass |
| FW2 | `volcabeats_sys_0104.wav` (volca beats System Updater 1.04) | 9,782,264 bytes | `20b965026f95ca8781254489bd5e9de1c41385862c8ffd58bed3bedb9b716e44` | Korg's System Updater, korg.com support → volca beats |
| FW3 | `volcabeats_sys_0103.wav` (1.03) | 9,780,224 bytes | `6596d66e43205039cd6262ed5dcc08cd6b457b6797b881a0acea5d85825de72b` | the same page |
| FW4 | `volcabeats_sys_0102.wav` (1.02) | 9,825,464 bytes | `95f0d3a20a3d153931e9ffd4d0b655335f96fb15d363f43d1a61ec6b76ea1348` | the same page |

These are maker-issued update files; the hashes are of the WAVs so you can check your own download. The decoded
flash images are **never** stored in this repo. Decoding is: demodulate the audio to bits, strip the packet
framing, expand the fill packets, drop the CRC footer (see [boot-and-firmware.md](boot-and-firmware.md)). A
correct decode gives 65,536 bytes for the bass and 32,768 for the beats, with every block CRC matching.

## Tools

- Ghidra's built-in ARM Cortex module on the raw image at base `0x0`, and capstone for per-function Thumb-2
  listings (literal pools resolved by hand).
- A short Python demodulator (cycle timing → bits → packets, checksums and CRCs verified).
- Unicorn, to run the beats firmware's own pattern and SysEx routines against crafted input.
- A decoder and encoder for each pattern format, checked by round trip on the bass factory patterns and on blocks
  written by the beats firmware in the emulator.

## Prior art

| ID | Project / write-up | Covers |
|---|---|---|
| P1 | [nitro2k01, "Korg monotribe firmware analysis"](https://blog.gg8.se/wordpress/2011/12/04/korg-monotribe-firmware-20-analysis/) | the monotribe's audio-firmware packet format and checksum: the lineage of the volca's |
| P2 | [Ludo6431, monotribe decoder (gist)](https://gist.github.com/Ludo6431/1431500) | a Python decoder: the two tones, the LSB-first framing, the packet checksum |
| P3 | [sowbug/TribeDuino](https://github.com/sowbug/TribeDuino) | a real-time Arduino decoder for the monotribe stream |
| P4 | [Emil's volca firmware decoder and encoder](https://uglyduck.vajn.icu/ep/archive/2018/01/MIDI_Note_Velocity_for_Korg_Volca_FM.html) | C source that decodes and encodes the update audio of the whole volca range (both modulation families): the header struct, the fill packet, the CRC footer |
| P5 | [labestiaroot/vbassreworkd](https://github.com/labestiaroot/vbassreworkd) (REWORKD) | a C patch set for volca bass 1.02: hook addresses, a RAM map that agrees with the one read here, a partial pattern struct, the MCU and touch-controller identification. No SysEx |
| P6 | [mpasserini/volca-bass-custom-firmware](https://github.com/mpasserini/volca-bass-custom-firmware) | a modified bass 1.02 that sends each step's stored velocity on the MIDI OUT and fixes legato there |
| P7 | [pauloricca/beatroots](https://github.com/pauloricca/beatroots) | a byte patcher for volca beats 1.04 turning the PCM parts into synth voices; the image footer check |
| P8 | [MicheleDataBeat/volcastudio-xl](https://github.com/MicheleDataBeat/volcastudio-xl) | an editor for the volca sample using the same Korg grammar (request `10` / `1C`, dump `40` / `4C`, 7-bit packed) with a different model byte and payload |
| P9 | [korginc/volcasample](https://github.com/korginc/volcasample) | Korg's own SDK for the volca sample: a pattern struct framed by a magic and a product code, the family convention seen here |
| P10 | [Utopian Labs, "Korg volca beats MIDI out"](http://blog.utopianlabs.com/2013/09/korg-volca-beats-midi-out/) | the beats' transmit pad and what a fitted MIDI OUT sends |
| P11 | [mosynthkey/volca-seq-editor](https://github.com/mosynthkey/volca-seq-editor) | a sequence editor for volca keys and bass that works by playing notes into real-time record, on the stated basis that they have no SysEx |
| P12 | [Gearspace, "Volca (sample) firmware hack?"](https://gearspace.com/threads/volca-sample-firmware-hack.1232112/) | reported to mention undocumented SysEx pattern dumps on several volcas; known here from search excerpts only |
| P13 | [Emil's Projects, January 2018](https://uglyduck.vajn.icu/ep/archive/2018/01/) | the volca fm's CPU (MB9BF164L) and flash layout from a J-Link session; the fm update files decoded and re-encoded |
| P14 | [Unofficial volca fm firmware 1.08/1.09](https://www.reddit.com/r/volcas/comments/dj7f7v/volca_fm_firmware_108_unofficial_velocity_on_note/) ([altstrument](https://altstrument.org/firmware/korg-volca-fm/pajen-volca-fm)) | a modified fm firmware: velocity, DX7/Dexed SysEx, CC program and pattern load |
| P15 | [pajen/volcafmpatchdecoder](https://github.com/pajen/volcafmpatchdecoder) | the fm's audio program export decoded to DX7 SysEx |
| P16 | [hj-oja/vdcf](https://github.com/hj-oja/vdcf) | custom firmware for the volca drum; its update boot loader is separate and never overwritten |
| P17 | [altstrument: volca fm](https://altstrument.org/devices/korg-volca-fm) | the catalogue of the fm's unofficial firmware and tools |

No published description of the SysEx pattern functions on these two models, of the beats pattern layout, or of
the per-step bass layout was found; neither was a transcription of either model's factory patterns. Several forum
threads that may hold more could not be read while this was written.
