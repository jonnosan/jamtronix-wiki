# Korg volca (first generation): volca bass and volca beats

The first-generation volcas run one codebase. This folder describes what the family shares once, and gives the
per-model differences in tables. Models read so far: **volca bass** and **volca beats**.

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Korg |
| I2 | Model(s) covered | volca bass, volca beats. The volca keys uses the same update modulation (with 512-byte packets) and, by its image, the same codebase (not read here). The **volca fm** has its own page, [volca-fm.md](https://wiki.jamtronix.com/volca/volca-fm/index.md): documented MIDI, power-on keys and published work, no firmware read. The volca sample / kick / drum use a different update format and are not covered |
| I3 | Firmware studied | volca bass System Updater **1.02**; volca beats System Updater **1.04**, with 1.02 and 1.03 compared. Addresses are for bass 1.02 and beats 1.04 |
| I4 | Units examined | none for the firmware work, an off-line read: nothing in it has been sent to a unit. "Measured" marks properties of the maker's update files and of the bass's headphone output; the beats' DC polarity and MIDI IN connector were also read off a unit |
| I5 | Findings as of | 16 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | bass 2013, beats 2013 (reported: [Wikipedia](https://en.wikipedia.org/wiki/Korg_Volca)) |
| I8 | Latest official firmware | bass 1.02 (10 Sept 2019), beats 1.04 (3 Oct 2019) (documented: [Korg](https://www.korg.com/us/support/download/product/0/141/)) |
| I9 | Program storage | Microcontroller flash at `0x0`: bass application 64 KB, beats 32 KB (code: [H3](https://wiki.jamtronix.com/volca/hardware/index.md#H3)); on the beats a second bank holds the factory test and factory patterns ([B26](https://wiki.jamtronix.com/volca/boot-and-firmware/index.md#B26)) |
| I10 | Update path | A WAV played into SYNC IN, FUNC + PLAY held at power-on (documented: update guide, code: [B9](https://wiki.jamtronix.com/volca/boot-and-firmware/index.md#B9)); the receiver is in the application, not a separate boot loader ([firmware update](https://wiki.jamtronix.com/volca/boot-and-firmware/index.md#firmware-update), code) |
| I11 | Tools to start with | Ghidra ARM Cortex (Thumb-2), base `0x0` (code: [H1](https://wiki.jamtronix.com/volca/hardware/index.md#H1)); [Emil's decoder and encoder](https://uglyduck.vajn.icu/ep/archive/2018/01/MIDI_Note_Velocity_for_Korg_Volca_FM.html) and [Ludo6431's monotribe decoder](https://gist.github.com/Ludo6431/1431500) handle the update audio (reported); no emulator is known |
| I12 | Hazards | A power cut during an update loses the memories and settings (code: [firmware update](https://wiki.jamtronix.com/volca/boot-and-firmware/index.md#firmware-update)); the receiver overwrites the application it runs in, with no separate loader to fall back on (inferred); SysEx `40` and `4C` overwrite the pattern or a memory ([U10](https://wiki.jamtronix.com/volca/midi-undocumented/index.md#U10), [U11](https://wiki.jamtronix.com/volca/midi-undocumented/index.md#U11)) |
| I13 | How a custom build gets in | a crafted update WAV, as [REWORKD](https://github.com/labestiaroot/vbassreworkd), [BEATROOTS](https://github.com/pauloricca/beatroots) and [a bass velocity and legato patch](https://github.com/mpasserini/volca-bass-custom-firmware) do (reported: [custom firmware](https://wiki.jamtronix.com/volca/boot-and-firmware/index.md#custom-firmware-feasibility-only)); MEMORY + PLAY skips the version check, so the stock update can go back on ([B28](https://wiki.jamtronix.com/volca/boot-and-firmware/index.md#B28), code) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | the maker's charts: receive only, nothing transmitted, no SysEx | [midi-documented.md](https://wiki.jamtronix.com/volca/midi-documented/index.md) |
| S2 | Undocumented MIDI | a transmit path and a SysEx pattern librarian, every accepted message traced | [midi-undocumented.md](https://wiki.jamtronix.com/volca/midi-undocumented/index.md) |
| S3 | Hardware and memory map | from the images; the bass service manual for the part and the jacks | [hardware.md](https://wiki.jamtronix.com/volca/hardware/index.md) |
| S4 | Boot and firmware update | the audio-over-SYNC-IN update format in full; power-on keys; factory test mode | [boot-and-firmware.md](https://wiki.jamtronix.com/volca/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | **both pattern formats decoded, every byte accounted for**; the flash journal and the global-settings record | [file-formats.md](https://wiki.jamtronix.com/volca/file-formats/index.md) |
| S6 | Menu map | both models complete in normal running and at power-on, from the code and the manuals; the bass's factory test too; no remote navigation outside that test | [menu-map.md](https://wiki.jamtronix.com/volca/menu-map/index.md) |
| S7 | volca fm | documented MIDI, power-on keys, the reported CPU and update encoding, and the unofficial firmware 1.08/1.09; no firmware read | [volca-fm.md](https://wiki.jamtronix.com/volca/volca-fm/index.md) |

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
  packets with data, fill and CRC-footer packet types. The receiver is part of the application. (code, from the
  maker's files)
- The SYNC input has exactly three uses (step clock, update receiver, factory self-test), and there is **no remote
  front panel**: no screen read (the display is LEDs) and no key injection, except inside the bass's factory test,
  which takes four step messages ([menu-map.md](https://wiki.jamtronix.com/volca/menu-map/index.md), N4). (code)

## Sources

[sources.md](https://wiki.jamtronix.com/volca/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
