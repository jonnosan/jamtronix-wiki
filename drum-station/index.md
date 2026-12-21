# Novation Drum Station (DrumStation, D-Station)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Novation |
| I2 | Model(s) covered | the 1U Drum Station rack module: the "classic" first version (1995/96), the V2 (1997, orange lettering) and the D-Station (2002, a new panel on the same design). One owner's manual covers them all |
| I3 | Firmware studied | **v1.3**, read and disassembled: both EPROMs of one unit read (hashes only, in [sources.md](sources.md)), and the 32 KB program disassembled with a recursive-descent pass over [MAME's MN1880 decoder](https://github.com/mamedev/mame/blob/master/src/devices/cpu/mn1880/mn1880d.cpp). The 1.2 → 1.3 difference is six bytes; the sample ROM did not change |
| I4 | Units examined | one rack unit with OS 1.3, opened to read its chips; nothing was sent to it over MIDI |
| I5 | Findings as of | 20 Dec 2026 |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete: the owner's manual and its 1996 addendum, restated (notes, CC map, program change, SysEx save, clock) | [midi-documented.md](midi-documented.md) |
| S2 | Undocumented MIDI | the MIDI-in path and the SysEx handler read from the program: the receive interrupt and buffer, the running-status parser, and the two SysEx dump commands with their byte values | [midi-undocumented.md](midi-undocumented.md) |
| S3 | Hardware and memory map | chips and the CPU's data-space map from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp); the program-space layout read from the code | [hardware.md](hardware.md) |
| S4 | Boot and firmware update | ROMs and versions; the start-up; the AUDITION power-on branch; the six bytes that changed 1.2 → 1.3; no field update | [boot-and-firmware.md](boot-and-firmware.md) |
| S5 | File and filesystem formats | the stored data and the nibble-split SysEx dump format | [file-formats.md](file-formats.md) |
| S6 | Menu map | complete at the level of modes and utility pages, from the owner's manual; no script can navigate it | [menu-map.md](menu-map.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **MAME emulates the unit** (working since 26 Oct 2026). Its driver gives the main chips: a **Panasonic MN1880-family CPU** (8 MHz), an **Analog Devices ADSP-2181 DSP** whose program the CPU loads over the DSP's IDMA port, a 32 KB program ROM, a 512 KB sample ROM, an **Atmel AT28C64 EEPROM** for user data (a 2 KB Microchip 28C17 on the unit we opened) and four **AD1859 DACs** | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)) |
| F2 | The CPU has **no MMU** (MAME builds it as an MN1880023 with the MMU off), so the program space is a flat 16 bits served by the single 32 KB ROM at `0x0000`–`0x7FFF`; all code and every branch/call target lives in that range. The program space is **big-endian** (confirmed by the reset vector: bytes `0E C0` → reset `0x0EC0`), which is the subtle part when reading the code — a disassembler that treats the 16-bit branch/call operand as little-endian invents targets above the ROM | code (20 Dec 2026) |
| F3 | **MIDI in** is interrupt-driven: the UART-receive interrupt stores each byte in a 32-byte ring buffer, handling System Real-Time bytes (`0xF8`–`0xFF`) at once without buffering; a running-status parser then dispatches by status byte | code (20 Dec 2026) |
| F4 | The **SysEx handler** checks a fixed header `F0 00 20 29 02 01 <command>` (`00 20 29` = Novation's manufacturer ID) and reassembles a **nibble-split** payload (each data byte sent as two MIDI bytes, high nibble first). The command is matched only against **`0x22`** (a single-program dump, 140 data bytes — the 288-byte wire message of the one published dump); **any other command byte is the bulk dump** (2048 data bytes, the byte `0x11` on transmit). That is the whole surface — no further command is looked for. The device **receives** both (storing them on EOX) and **transmits** both, but transmission is triggered only from the panel's dump function, not by any received message, so **there is no dump-request command and the unit does not reply to one** | code (20 Dec 2026) |
| F5 | The **1.2 → 1.3 change is six bytes**: three per-voice parameter-table entries (`1C`→`19`, 28→25), a two-byte immediate on the AUDITION power-on branch that tracks the version number (`0C`→`0D`, 12→13), and one per-voice state byte (`FF`→`FE`). The polyphony fix the V2 is noted for is the parameter and state bytes; the version bytes are cosmetic | code (20 Dec 2026); inferred (which byte does what) |
| F6 | **AUDITION held at power-on** takes a special branch in the code that writes the version digits (`13` on 1.3) straight into the two variables the display reads for the program number — so it shows the OS version, as the manual describes | code (20 Dec 2026); documented |
| F7 | **Both ROMs are socketed EPROMs**, labelled "DRUM V1.3". The 512 KB sample ROM of 1.3 is **byte-identical to MAME's v1.2 `u28`**; the 32 KB 1.3 program differs from MAME's v1.2 `u15`, so 1.2 → 1.3 changed the program only | measured (20 Dec 2026, one unit, two identical reads per chip) |
| F8 | Against the usual targets: **no screen-read and no key-inject over MIDI** were found (the display is two 7-segment digits and eight LEDs), so a remote panel looks absent; **no test or service mode** was found after checking the four places one could live — the power-on key test, the SysEx command set, the key decoder, and the main loop's round-robin task scheduler (whose index is never loaded with a chosen value, so no key can divert it) | code (20 Dec 2026); inferred |

## Sources

[sources.md](sources.md). Provenance tags are explained in the [top-level README](../README.md#provenance).


# Novation Drum Station: documented MIDI implementation

What Novation documents, restated in our own words. Everything here is **documented** unless a row says otherwise;
nothing was tried on a unit for this write-up.

## Sources

The D-Station owner's manual (version 1.1, 2002; its MIDI chart is dated 10 May 1996) and the May 1996 addendum to
the first manual (details in [sources.md](sources.md)). Page numbers are the manual's printed ones.

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | Ports | 5-pin DIN IN, OUT and THRU; DIN Sync out (24 ppqn) | documented |
| C2 | Channels | one receive and one transmit channel, 1–16 each, set from the panel and kept over power-off. Mode 4 (omni off, mono) | documented |
| C3 | Kits | both kits (TR-808 and TR-909) always play from MIDI; the panel's kit buttons only choose which one the knobs edit | documented |
| C4 | SysEx | voice parameters, sent and received; **no format is given** | documented |
| C5 | Polyphony | 8 notes (the addendum, which corrects the first manual's figure) | documented |

## Messages

### Notes

A per-program setting (Utility 5, "Gn") chooses which kit sits on the General MIDI notes 36–51; the other kit
moves to notes 24–34. The 808-only sounds keep their notes. Velocity 1–127 is received; nothing is sent as notes.

| ID | Note | Gn = 808 | Gn = 909 | Tag |
|---|---|---|---|---|
| N1 | 24 | 909 bass drum | 808 bass drum | documented |
| N2 | 25 | 909 rim shot | 808 rim shot | documented |
| N3 | 26 | 909 snare | 808 snare | documented |
| N4 | 27 | 909 hand clap | 808 hand clap | documented |
| N5 | 28 | 909 low tom | 808 low tom | documented |
| N6 | 29 | 909 mid tom | 808 mid tom | documented |
| N7 | 30 | 909 closed hat | 808 closed hat | documented |
| N8 | 31 | 909 high tom | 808 high tom | documented |
| N9 | 32 | 909 crash | 808 crash | documented |
| N10 | 33 | 909 ride | 909 ride | documented |
| N11 | 34 | 909 open hat | 909 open hat as printed; most likely a misprint for the 808 open hat, which otherwise can't be played in this setting | documented; inferred (the misprint) |
| N12 | 36 | 808 bass drum | 909 bass drum | documented |
| N13 | 37 | 808 rim shot | 909 rim shot | documented |
| N14 | 38, 40 | 808 snare | 909 snare | documented |
| N15 | 39 | 808 hand clap | 909 hand clap | documented |
| N16 | 41, 43 | 808 low tom | 909 low tom | documented (the addendum corrects 45 to 41 and 43) |
| N17 | 42, 44 | 808 closed hat | 909 closed hat | documented |
| N18 | 45, 47 | 808 mid tom | 909 mid tom | documented |
| N19 | 46 | 808 open hat | 909 open hat | documented |
| N20 | 48, 50 | 808 high tom | 909 high tom | documented |
| N21 | 49 | 808 crash | 909 crash | documented |
| N22 | 51 | 909 ride (there is no 808 ride) | 909 ride | documented |
| N23 | 56 | 808 cowbell | 808 cowbell | documented |
| N24 | 62, 63, 64 | 808 high, mid, low conga | same | documented |
| N25 | 70 | 808 maracas | same | documented |
| N26 | 75 | 808 claves | same | documented |

| ID | Feature | What it does | Tag |
|---|---|---|---|
| N27 | Assign banks (Utility 7) | four one-octave note ranges, each playing one chosen drum chromatically around the middle of the range: A = notes 12–23, B = 84–95, C = 96–107, D = 108–120 | documented |
| N28 | Note Off (Utility 4) | ignored by default; per drum it can be set to cut the sound when the note ends | documented |
| N29 | Velocity routing (Utility 3) | per drum, velocity can be fixed at 100, or sent to Tune, Tone, Attack, Decay or Snappy in place of that knob's CC; transmitted CCs are unaffected | documented |

### Control change

Every sound-editing knob except the per-drum Level knobs sends and receives a CC on the transmit/receive channel.
Front Cut, Pan and Distortion have no knob and are set by CC (or in Utility mode). CC 7 is master volume and
overrides the VOLUME knob, so a CC 7 of 0 silences the unit; CC 1 is not used.

TR-808 kit:

| ID | Sound | Front cut | Pan | Distortion | Tune | Tone | Decay | Snappy | Tag |
|---|---|---|---|---|---|---|---|---|---|
| K1 | Bass drum | 20 | 21 | 22 | 23 | 24 | 25 | | documented |
| K2 | Snare | 26 | 27 | 28 | 29 | 30 | | 31 | documented |
| K3 | Low tom | 32 | 33 | 34 | 35 | | 36 | | documented |
| K4 | Mid tom | 37 | 38 | 39 | 40 | | 41 | | documented |
| K5 | High tom | 42 | 43 | 44 | 45 | | 46 | | documented |
| K6 | Rim shot | | 47 | | 48 | | | | documented |
| K7 | Hand clap | | 49 | | 50 | | | | documented |
| K8 | Cowbell | | 51 | 52 | 53 | | | | documented |
| K9 | Closed hat | | 54 | | 55 | | 56 | | documented |
| K10 | Open hat | | 57 | | 58 | | 59 | | documented |
| K11 | Crash | | 60 | | | 61 | 62 | | documented |
| K12 | Low conga | | 63 | 64 | 65 | | | | documented |
| K13 | Mid conga | | 66 | 67 | 68 | | | | documented |
| K14 | High conga | | 69 | 70 | 71 | | | | documented |
| K15 | Maracas | | 72 | | 73 | | | | documented |
| K16 | Claves | | 74 | | 75 | | | | documented |

TR-909 kit (the bass drum's second knob is Attack, the snare's is Tone):

| ID | Sound | Front cut | Pan | Distortion | Tune | Attack / Tone | Decay | Snappy | Tag |
|---|---|---|---|---|---|---|---|---|---|
| K17 | Bass drum | 105 | 106 | 107 | 76 | 77 | 78 | | documented |
| K18 | Snare | 108 | 109 | 110 | 79 | 80 | | 81 | documented |
| K19 | Low tom | 82 | 83 | 84 | 85 | | 86 | | documented |
| K20 | Mid tom | 87 | 88 | 89 | 90 | | 91 | | documented |
| K21 | High tom | 92 | 93 | 94 | 95 | | 96 | | documented |
| K22 | Rim shot | | 97 | | 98 | | | | documented |
| K23 | Hand clap | | 99 | | 100 | | | | documented |
| K24 | Closed hat | | 111 | 101 | 102 | | 103 | | documented |
| K25 | Open hat | | 112 | | 104 | | 113 | | documented |
| K26 | Crash | | 114 | | 115 | | 116 | | documented |
| K27 | Ride | | 117 | | 118 | | 119 | | documented |

CCs 105–112 match the filter and envelope CCs of Novation's Bass Station, so a Bass Station's knobs can drive those
909 settings (documented, the manual and the addendum). The addendum also says CCs are fixed to their parameters and
cannot be reassigned. Panel ranges: Front Cut 0–99 ms, Distortion off–15; how a 0–127 CC maps onto them is not
stated.

### Program change, SysEx and system messages

| ID | Message | Function | Tag |
|---|---|---|---|
| P1 | Program change 0–39 | selects programs 00–39, sent and received. 00–24 are factory (read-only), 25–39 user. The manual tells users of 1-based sequencers to send the displayed number plus one | documented |
| P2 | SysEx, single program (`SS`) | sent from Save mode: the program selected, with any unsaved edits | documented |
| P3 | SysEx, all programs (`SA`) | sent from Save mode: every program plus the MIDI receive and transmit channels | documented |
| P4 | SysEx received | with WRITE on Enable, a single program overwrites the selected program and an all-programs dump overwrites everything; with WRITE on Protect a single program lands in the edit buffer (EDIT lit) and an all-programs dump is refused (the display flashes) | documented |
| P5 | Clock, Start, Stop, Continue | received; used only to drive the DIN Sync output. The unit has no sequencer | documented |
| P6 | Clock sent | no (chart) | documented |
| P7 | Not recognised | aftertouch, pitch bend, Local, All Notes Off, Active Sensing, Reset | documented |
| P8 | Demo | the factory demo sends a bass part on MIDI channel 1 from MIDI OUT, meant for a Bass Station | documented |

## Where the unit differs from the documents

Nothing measured on a unit or read from the code yet. Within the documents: the percussion map's note 34 entry
(N11) is most likely a misprint, and the Output Set table lists individual output 4 twice (inferred).


# Novation Drum Station: undocumented MIDI

Read from the v1.3 program with a recursive-descent disassembly over
[MAME's MN1880 decoder](https://github.com/mamedev/mame/blob/master/src/devices/cpu/mn1880/mn1880d.cpp). About a
about 40% of the 32 KB program is reached that way (seeding the main loop's task table as well as the vectors);
the rest is data tables, the ADSP-2181 download image, and code reached only through further indirect jumps. All
code lives in `0x0000`–`0x7FFF` and the program space is big-endian (see [hardware.md](hardware.md)); data
addresses are the CPU's internal/RAM space.

## Summary

- MIDI in is handled by a UART-receive interrupt that fills a 32-byte ring buffer; a running-status parser
  consumes it (code).
- SysEx uses Novation's manufacturer ID `00 20 29` after a fixed `F0 00 20 29 02 01 <command>` header, and a
  nibble-split payload (each image byte sent as two MIDI bytes, high nibble first). Two commands are read from the
  code: `0x22` (single-program dump) and `0x11` (bulk dump). Each is both received and transmitted, but
  transmission is triggered only from the panel's dump function, not by any received message, so there is **no
  dump-request command and the unit does not reply to one** (code).
- Against the usual targets: **test/service mode** — none found, after checking the four places one could live
  (the power-on key test, the SysEx command set, the key decoder, and the main loop's task scheduler — see
  [boot-and-firmware.md](boot-and-firmware.md)); **screen read** — none (the display is two 7-segment digits and
  eight LEDs, multiplexed from RAM); **button-press inject** — none (code).

## Messages

### MIDI receive path (code)

| ID | Item | What | Tag |
|---|---|---|---|
| R1 | Receive interrupt | the UART-receive ISR reads the incoming byte and, if it is `<= 0xF7`, stores it in a **32-byte ring buffer** (separate write and read pointers, power-of-two wrap, an overflow flag) | code (20 Dec 2026) |
| R2 | Real-time bypass | bytes `> 0xF7` (System Real-Time, `0xF8`–`0xFF`) are **not buffered**: they are dispatched immediately from the ISR, so clock and start/stop are handled even inside a SysEx stream | code (20 Dec 2026) |
| R3 | Parser | the main loop pulls one byte at a time and runs a **running-status** state machine, then dispatches on the status byte; `0xF0` and `0xF7` go to the SysEx start and end/commit handlers, and SysEx data bytes are nibble-accumulated | code (20 Dec 2026) |
| R4 | Send one byte | a small routine waits for the UART transmit-ready flag, then writes one byte to the serial data register — the primitive every transmitted dump is built from | code (20 Dec 2026) |

### SysEx handler (code)

A state machine consumes the SysEx bytes two at a time and checks a fixed header before any command byte:

| ID | Header bytes | Meaning | Tag |
|---|---|---|---|
| H1 | `F0` | start of SysEx | documented (MIDI) |
| H2 | `00 20 29` | Novation's manufacturer ID | code (checked byte-by-byte) |
| H3 | `02 01` | fixed bytes after the ID (a model / protocol pair); any other value makes the handler ignore the message | code (20 Dec 2026) |
| H4 | `<command>` | the command byte (below) | code (20 Dec 2026) |

The header is matched in **pairs** — `00 20`, then `29 02`, then `01 <command>` — and anything that fails a check
puts the handler into an "ignore until EOX" state. At the command step only one value is tested, `0x22`; **any
other command byte is treated as the bulk dump**. So the receive side has exactly two shapes (single program and
bulk) and no further command is looked for — there is no hidden or test SysEx command (code).

#### Commands

| ID | Command | Payload | Notes | Tag |
|---|---|---|---|---|
| U1 | `0x22` | **140 data bytes**, nibble-split → a 288-byte wire message (`F0 00 20 29 02 01 22` + 140×2 nibble bytes + `F7`). This is exactly the one published dump. | a single program. On receive it lands in a RAM buffer; at EOX the program number is checked against 25 (`0x19`, the factory/user slot boundary) and stored only into a user slot | code (20 Dec 2026) |
| U2 | `0x11` | **2048 data bytes**, nibble-split | a bulk / all-programs dump (the manual's "SA" save type carries the MIDI channels too). `0x11` is the byte the transmitter sends; on receive, bulk is the "not `0x22`" default | code (20 Dec 2026) |

Each command has both a receive path and a transmit routine, but they are **independent**: the receive path
stores an incoming dump into RAM at EOX, and the transmit routines are each called from exactly one place — the
**panel's dump function** (a save-type flag chooses single vs bulk). No received message reaches a transmitter, so
there is **no dump-request command**, and the unit **does not reply** to one: it sends a dump only when the user
runs a SysEx dump from the panel, as the manual describes (code).

#### Nibble split (code)

Each image byte is carried as **two MIDI bytes, high nibble first**, each in the range `0x00`–`0x0F`. The handler
rebuilds a byte by swapping the nibbles of the first and OR-ing the second (`xch4` then `or`), which is why every
payload byte of a dump file is `0x00`–`0x0F`. The layout is in [file-formats.md](file-formats.md).

## How it was found

By disassembling the v1.3 program ROM (read from one unit's EPROM) from its interrupt and reset vectors with a
recursive-descent pass over MAME's MN1880 decoder, following calls and branches so data between routines does not
throw the listing out of step. Nothing was sent to a unit.

## Open questions

| ID | Question |
|---|---|
| Q1 | The byte layout inside the 140-byte program and the 2048-byte bulk dump |
| Q2 | What the receive path does with the System Real-Time bytes it dispatches immediately (clock / start / stop), given the unit has no sequencer |


# Novation Drum Station: hardware

No schematic or service manual is public. The chip list and the CPU's data-space map below are how
[MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp) models the board; that driver marks the clocks and the DAC wiring as unverified, and its source calls the CPU
"custom silkscreen", so the part number is MAME's identification. Chip markings and the program-space layout were
read from one opened unit and its program ROM.

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | Main CPU | Panasonic MN1880 family (MAME models an MN1880023), 8 MHz (clock unconfirmed) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)) |
| P2 | DSP | Analog Devices ADSP-2181, run at 32 MHz (twice a 16 MHz clock input, unverified) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)); the ADSP-2181 also reported by [polynominal.com](https://www.polynominal.com/novation-drum-station/index.html) |
| P3 | Program memory | 32 KB ROM at CPU program addresses `0x0000`–`0x7FFF` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)) |
| P4 | Sample memory | 512 KB ROM, read by the DSP over its byte-memory DMA | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)) |
| P5 | User memory | Atmel AT28C64 parallel EEPROM (8 KB) in MAME; a **Microchip 28C17AF parallel EEPROM (2 KB)** on the 1.3 unit we opened, which matches the 2 KB MAME maps | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)); measured (20 Dec 2026, chip marking) |
| P6 | Sound | analogue drums modelled in the DSP ("Analogue Sound Modelling"); rim shot, clap, cowbell, 909 cymbals, maracas and claves are samples; 8 voices | documented |
| P7 | Outputs | stereo pair, six individual mono outs, headphones; DIN Sync out | documented |
| P8 | MIDI | IN, OUT, THRU, on the CPU's own serial port | documented (ports); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)) (the CPU's UART) |
| P9 | Power | 9 V DC, 500 mA, centre positive | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | MN1880-family CPU | main controller: panel, MIDI, loading the DSP | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)) |
| C2 | ADSP-2181 | sound engine. Its program and data memory are its own internal RAM (16 K words each); the CPU loads them over the DSP's IDMA port | CPU data `0x8000`/`0x8800` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)) |
| C3 | Program ROM `u15` | 32 KB; on our unit a socketed 28-pin EPROM labelled "DRUM V1.3" | CPU program `0x0000`–`0x7FFF` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)); measured (20 Dec 2026, label and read) |
| C4 | Sample ROM `u28` | 512 KB; on our unit a socketed 32-pin AMD 27C040-class EPROM labelled "DRUM V1.3" | DSP byte memory | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)); measured (20 Dec 2026, label and read) |
| C5 | AT28C64 (MAME); 28C17AF, 2 KB (our unit) | user programs and settings | CPU data `0xB000`–`0xB7FF` (2 KB) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)); measured (20 Dec 2026, chip marking) |
| C6 | AD1859 × 4 | stereo DACs: one for the stereo mix, three for the six individual outputs; fed from the DSP's two serial ports, with DSP flag pins choosing the DAC | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)) |
| C7 | three 8-way analogue multiplexers | the 24 knobs into the CPU's ADC, chosen by the control latch | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)) |

## Memory map

The CPU's data space, as MAME's driver maps it (found by the driver's authors; not from a schematic):

| ID | Address | Contents | Tag |
|---|---|---|---|
| A1 | `0x8000` | write: IDMA high byte latch | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)) |
| A2 | `0x8800` | write: IDMA low byte; with the control latch's top two bits `00` it writes a DSP data word, with `11` it sets the IDMA address | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)) |
| A3 | `0x9000` | write: control latch: bits 0–2 the knob channel, bits 3–5 the multiplexer enables (active low), bits 6–7 the IDMA mode | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)) |
| A4 | `0x9800` | write: row select: bits 0–3 the switch rows, bits 4–7 the key rows (active low) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)) |
| A5 | `0xA000` | write: the eight LEDs (active low) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)) |
| A6 | `0xA800` | write: 7-segment segments; CPU port 3 bit 5 picks the digit | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)) |
| A7 | `0xB000`–`0xB7FF` | the EEPROM | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)) |
| A8 | `0xB800` | written, purpose unknown (MAME's guess: a watchdog) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)) |

CPU ports: keys on port 9 (four rows: digits 0–9, the −/COMPARE/SAVE TYPE and +/WRITE/SAVE buttons, MODE, and the
two kit buttons), switches on port 8 (each section's Select switch and the WRITE switch), AUDITION on port 2 (reported
([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp))).

## Program space — no MMU, flat 16-bit, big-endian

MAME builds this CPU as an **MN1880023 with the MMU disabled**, so the program space is a **flat 16-bit space**
and the register file at data `0x00`–`0x5F` is ordinary registers, not bank registers. There is one 32 KB program
ROM at `0x0000`–`0x7FFF`, and **all code and every branch/call target lives in that range** — there is no high
half and no ROM mirror.

The program space is **big-endian**: the reset vector is bytes `0E C0` at `0x0000`, read as `0x0EC0`, and that is
a valid instruction start. This matters when reading the code, because the 16-bit operand of an absolute `br`/`call`
is big-endian too; decoding it little-endian invents targets above the ROM (e.g. an operand `50 E0` reads as the
real `0x50E0`, not `0xE050`). Read correctly, the start-up's absolute calls all land inside `0x0000`–`0x7FFF`.

### Program-space landmarks (code, 20 Dec 2026)

| ID | Address | What |
|---|---|---|
| G1 | `0x0000`–`0x003F` | interrupt/reset vector table (big-endian words, two CPU contexts); reset → `0x0EC0` |
| G2 | `0x0EC0` | reset start-up: stack, device init, then the AUDITION power-on test |
| G3 | `0x3252` | SIO-receive interrupt (MIDI in): byte at data `0x1B` → 32-byte ring buffer at data `0x0200` |
| G4 | `0x33AE` | System Real-Time handler (`0xF8`–`0xFF`), called from the receive interrupt |
| G5 | `0x3289` | MIDI running-status parser; status dispatched at `0x2FAA` (`0xF0`/`0xF7` to the SysEx handlers) |
| G6 | `0x584C` | send one MIDI byte: wait for UART transmit-ready, then write the byte to the SIO data register (data `0x1A`) |
| G7 | `0x58B5` / `0x585C` | transmit the single-program dump / the bulk dump (each called only from the panel dump function) |
| G8 | `0x0DB3` | display multiplex: segment patterns from data `0x3702`/`0x3802`, digit select and LEDs at data `0x00A0` |
| G9 | `0x0493` | the main loop (`0x2F60`) is a round-robin task scheduler: an index at data `0xBF` (cleared at boot, stepped `+2` each loop, byte-wrapped) reads a big-endian handler pointer from this table and calls it, so one task runs per loop. Frequent tasks (key scan, display) are listed several times; unused slots hold a bare `ret` | code (20 Dec 2026) |

Interrupts vector through the big-endian word at `0x0004 + 2n` for level n (second context at `+0x20`); the MIDI
receive is level 9 (vector `0x0016` → `0x3252`).

## Sources

The MAME driver source and the owner's manual (details in [sources.md](sources.md)). No schematic, parts list or
service manual was available.


# Novation Drum Station: boot and firmware

## Firmware images

| ID | Item | Value | Tag |
|---|---|---|---|
| B1 | Program | one 32 KB ROM (`u15`) for the CPU; the DSP's program is in it too and is copied into the DSP at start-up | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)); inferred (that the DSP code lives in `u15`, since the DSP has only internal RAM in MAME's model) |
| B2 | Samples | one 512 KB ROM (`u28`) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)) |
| B3 | Versions | MAME's set is labelled **v1.2** (both ROMs). The final production version is **1.3** (documented). The 1.3 sample ROM is byte-identical to MAME's v1.2 one; only the program changed, by **six bytes** (measured + code, 20 Dec 2026, one unit; see below); the V2 model shipped with 1.3, which fixed a polyphony bug that glitched some sampled sounds (reported, [polynominal.com](https://polynominal.com/novation-drum-station-v2/index.html)) | reported; documented; code |
| B4 | Distribution | none: Novation never issued firmware files; an upgrade meant a new chip from the dealer | documented |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| S1 | At power-on the unit starts in Program mode on the last program used | documented |
| S2 | Start-up (`0x0EC0`) sets the stack, clears RAM, initialises the ports, timers and UART, then at `0x0F7C` tests **AUDITION** (CPU port 2): if it is held, it takes a special branch (`0x0F85`) that writes the version-tracking bytes (below). The manual describes holding **AUDITION at power-on** as showing the OS version on the display | code (20 Dec 2026); documented |
| S3 | The CPU loads the DSP's program over IDMA before sound can play | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)) |
| S4 | No other power-on key test is in the reset path; AUDITION is the only key wired to a CPU port pin, so no other boot combo is possible before the UI starts. A **service / test mode was looked for and not found**: the SysEx handler accepts only the two dump shapes, the key decoder dispatches one key at a time (no multi-key combo), and the main loop is a **round-robin task scheduler** whose index is only ever cleared at boot and stepped forward — never loaded with a chosen value — so no key can divert it to a hidden task | code (20 Dec 2026) |

## Firmware update

Not possible in the field: the firmware is in ROM, not flash, and the manual says so (documented). Replacing the
program ROM is the only route (1.2 → 1.3 needs the program only; the sample ROMs are identical). Both ROMs are
socketed EPROMs on the 1.3 unit we opened (measured). A custom firmware would be a new 32 KB program image: the
boot path shows no image checksum or signature, so a rebuilt image is feasible (code; inferred).

## Difference 1.2 → 1.3 (six bytes, code)

The 1.3 program differs from MAME's v1.2 `u15` in exactly six bytes; nothing moved, both end at `0x7FD8`, and the
sample ROM is unchanged. What each byte is was read from the disassembly:

| ID | Offset(s) | 1.2 → 1.3 | What it is | Tag |
|---|---|---|---|---|
| X1 | `0x00DA`, `0x00E5`, `0x00EF` | `1C` → `19` (28 → 25) | one entry in each of three per-voice parameter sub-tables in low ROM (the sub-tables start at the pointer bytes at `0x00F0`) | code; inferred (the parameter's exact meaning) |
| X2 | `0x0F89`, `0x0F8E` | `0C` → `0D` (12 → 13) | the immediate written on the **AUDITION power-on branch** (`0x0F85`) into the variables that otherwise hold the current program number; it tracks the version number | code; inferred (that this is the version shown) |
| X3 | `0x3677` | `FF` → `FE` (bit 0 cleared) | the immediate in a `mov (xp), imm` that writes a **per-voice state byte** in the voice-allocation code | code |

The V2's polyphony fix is **X1 and X3** — the per-voice parameter and the voice-state marker; **X2** is the
version number (cosmetic). The sample ROM did not change, so the fix is entirely in these program bytes (code;
inferred which byte does what).

## Open questions

| ID | Question |
|---|---|
| Q2 | Any power-on key combination or SysEx that reaches a test/initialise mode (nothing in the reset path; a jump table is unfollowed) |
| Q3 | Are the ROMs socketed EPROMs on every version (seen on one 1.3 unit)? |
| Q4 | The exact per-voice parameter that X1 lowers from 28 to 25 |


# Novation Drum Station: file and filesystem formats

What user data the device stores. The firmware is in [boot-and-firmware.md](boot-and-firmware.md); the SysEx dump
is in [midi-documented.md](midi-documented.md) and [midi-undocumented.md](midi-undocumented.md).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | AT28C64 EEPROM (8 KB) | the 15 user programs, the MIDI channels and the auto-trigger tempo | the panel's WRITE; SysEx dumps | documented (what is kept); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)) (the chip) |
| M2 | Program ROM | the 25 factory programs | read-only | inferred |

There is no card or disk. Programs leave the unit only as SysEx (documented).

## Formats

| ID | Item | What is known | Tag |
|---|---|---|---|
| F1 | Program | every knob of both kits plus the per-program utility settings (front cut, velocity routing, note off, GM kit, output set, assign banks, distortion). Byte layout not decoded | documented (contents) |
| F2 | Globals | MIDI receive and transmit channels, auto-trigger tempo (global, not per program). MAME's hand-made defaults put a MIDI channel (10) at EEPROM offsets `0x07FB` and `0x07FE` and the auto-trigger tempo at `0x07FC`; the factory EEPROM is not dumped, so these are MAME's guesses | documented (contents); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)) (offsets) |
| F3 | SysEx program dump | `F0 00 20 29 02 01 22` + **140 data bytes** + `F7`, each data byte sent as **two MIDI bytes, high nibble first** (so the 140 bytes occupy 280 wire bytes and the whole message is 288 bytes — the size of the one published dump). The 140-byte byte layout is not decoded | code (20 Dec 2026) |
| F4 | SysEx bulk dump | command `0x11`, the same nibble split, **2048 data bytes**; carries the MIDI channels too (the manual's "SA" save) | code (20 Dec 2026) |


# Novation Drum Station: menu map

The front panel's modes and utility pages. The rows come from the owner's manual (version 1.1); **nothing was
watched on a unit and no firmware was read.** The map is complete at the level of modes and pages. The panel has a
2-digit LED display, five mode LEDs and EDIT, WRITE and SAVE LEDs; a utility page shows its two-letter code and its
value in turn. The knobs and Select switches edit sounds, not pages, so they are listed under Panel only.

The format is explained in [the template](../TEMPLATE/menu-map.md); `python3 menumap.py route drum-station STATE`
prints a route.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | POWER (the adaptor) | power | none | documented |
| C2 | MODE | steps through the five modes: Program, MIDI RX Ch, MIDI TX Ch, Utility, Save, then back to Program | none | documented |
| C3 | 0–9 | two digits enter a number (program, channel); in Utility mode, buttons 1–9 open the nine utility pages | none | documented |
| C4 | − / COMPARE / SAVE TYPE, + / WRITE / SAVE | step a value down or up; while editing with WRITE enabled, compare and write; in Save mode, choose the save type and send | none | documented |
| C5 | AUDITION | plays the sound last touched; with 0, starts or stops the auto trigger; with − or +, its tempo; held at power-on, the version | none | documented |
| C6 | DRUM KIT 808, 909 | which kit the knobs and Utility mode edit | none | documented |
| C7 | WRITE switch | Protect or Enable; must be on Enable to store a program or take in a SysEx dump | none | documented |
| C8 | Knobs and Select switches | edit the sounds; each knob also sends its CC | each knob's CC ([midi-documented.md](midi-documented.md)) | documented |
| C9 | VOLUME | master and headphone level | CC 7 | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> program: power
    off --> version: AUDITION held
    version --> program
    program --> midi_rx: MODE
    midi_rx --> midi_tx: MODE
    midi_tx --> utility: MODE
    utility --> save: MODE
    save --> program: MODE
    program --> program_compare: COMPARE
    program_compare --> program: COMPARE
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `program` | the program number, PROGRAM LED; EDIT flashes once a knob has moved | (home) | the program (digits or −/+); sounds by knob; with WRITE on Enable, a number then WRITE stores to 25–39 | documented |
| S2 | `program-compare` | EDIT flashing faster | WRITE=ENABLE, COMPARE | nothing: the stored program plays for comparison | documented |
| S3 | `version` | the OS version | power-on: AUDITION | nothing | documented |
| S4 | `midi-rx` | the channel, MIDI RX CH LED | MODE | receive channel 01–16 | documented |
| S5 | `midi-tx` | the channel, MIDI TX CH LED | MODE x2 | transmit channel 01–16 | documented |
| S6 | `utility.drum-select` | the drum's code (`bd`, `Sd`, `t1`…) with a kit LED | MODE x3, 1 | the drum the other utility pages edit; starts on the drum last touched | documented |
| S7 | `utility.front-cut` | `FC` and the value | MODE x3, 2 | 00–99 ms off the start of the drum | documented |
| S8 | `utility.velocity` | `tu`, `to`, `At`, `dE`, `Sn` or `UL` and `OF`/`On` | MODE x3, 3 | per knob, CC or velocity; `UL` = fixed level 100 or velocity; button 3 again steps to the next knob | documented |
| S9 | `utility.note-off` | `nO` and `rE`/`IG` | MODE x3, 4 | note off recognised or ignored | documented |
| S10 | `utility.gm-kit` | `Gn` and `80`/`90` | MODE x3, 5 | which kit sits on the General MIDI notes | documented |
| S11 | `utility.output` | the drum's code and `01`–`06` or `L4`–`R4`, `Ct` | MODE x3, 6 | an individual output or a stereo position | documented |
| S12 | `utility.assign-bank` | `AA`, `Ab`, `AC` or `Ad` and a drum code | MODE x3, 7 | the drum each assign bank plays; button 7 again steps to the next bank | documented |
| S13 | `utility.distortion` | `dS` and `0F`–`15` | MODE x3, 8 | distortion for the drum | documented |
| S14 | `utility.demo` | `dE` and the program the demo is playing | MODE x3, 9 | nothing: the demo loops until 9 again | documented |
| S15 | `save.single` | `SS`, SAVE LED | MODE x4 | + sends the selected program | documented |
| S16 | `save.all` | `SA`, SAVE LED | MODE x4, − | + sends every program and the channels | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `program` | | none | documented |
| M2 | `off` | power-on: AUDITION | `version` | | none | documented |
| M3 | `version` | AUDITION released | `program` | | none | inferred |
| M4 | `program` | MODE | `midi-rx` | | none | documented |
| M5 | `midi-rx` | MODE | `midi-tx` | | none | documented |
| M6 | `midi-tx` | MODE | `utility.drum-select` | | none | documented; inferred (which page shows first) |
| M7 | `utility.*` | MODE | `save.single` | | none | documented; inferred (that Save opens on single) |
| M8 | `save.*` | MODE | `program` | | none | documented |
| M9 | `utility.*` | 1 | `utility.drum-select` | | none | documented |
| M10 | `utility.*` | 2 | `utility.front-cut` | | none | documented |
| M11 | `utility.*` | 3 | `utility.velocity` | | none | documented |
| M12 | `utility.*` | 4 | `utility.note-off` | | none | documented |
| M13 | `utility.*` | 5 | `utility.gm-kit` | | none | documented |
| M14 | `utility.*` | 6 | `utility.output` | | none | documented |
| M15 | `utility.*` | 7 | `utility.assign-bank` | | none | documented |
| M16 | `utility.*` | 8 | `utility.distortion` | | none | documented |
| M17 | `utility.*` | 9 | `utility.demo` | refused while the auto trigger runs | none | documented |
| M18 | `save.single` | − | `save.all` | | none | documented |
| M19 | `save.all` | − | `save.single` | | none | inferred |
| M20 | `program` | COMPARE | `program-compare` | after an edit, with WRITE on Enable | none | documented |
| M24 | `program` | WRITE=ENABLE | same | the WRITE LED flashes while enabled | none | documented |
| M21 | `program-compare` | COMPARE | `program` | the edit plays again | none | documented |
| M22 | `program` | AUDITION+0 | same | starts or stops the auto trigger | none | documented |
| M23 | `program` | a program number | same | selects it; an unsaved edit is lost | program change 0–39 | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | See the OS version | `version` | | documented |
| T2 | Set the receive channel | `midi-rx` | two digits | documented |
| T3 | Back up every program | `save.all` | + | documented |
| T4 | Store an edited program | `program` | WRITE=ENABLE, two digits 25–39, WRITE, then WRITE=PROTECT | documented |
| T5 | Put a drum on its own output | `utility.drum-select` | choose the drum, 6, −/+ to `01`–`06` | documented |
| T6 | Load a SysEx program | `program` | WRITE=ENABLE, select the target 25–39, send the dump | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `program`, WRITE on Enable | a received all-programs dump replaces every program | documented |
| K2 | `program`, WRITE on Enable | a received single program replaces the selected one | documented |
| K3 | M23 | selecting another program drops an unsaved edit | documented |

## Remote navigation

No. MIDI selects programs and sets sound parameters, but no message is documented that changes mode, opens a page or
reads the display, and nothing about the panel state is sent back. Pressing MODE until the PROGRAM LED lights always
returns to `program`, but only by hand.

## Open questions

| ID | Question |
|---|---|
| Q1 | Which utility page shows first on entering Utility mode, and which save type on entering Save |
| Q2 | How the version display ends (on release of AUDITION, or after a time) |
| Q3 | Whether any hidden page or test mode exists: no firmware was read |


# Novation Drum Station: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | D-Station user guide (owner's manual) | version 1.1, © 2002; MIDI chart version 1.0, 10 May 1996 | [Novation's legacy downloads](https://downloads.focusrite.com/novation/synthesisers-legacy/drumd-station) ([the PDF](https://fael-downloads-prod.focusrite.com/customer/prod/downloads/D-Station%20User%20Guide%20-%20EN.pdf); the same file is on [archive.org](https://archive.org/download/synthmanual-novation-drum-station-owners-manual/novationdrumstationownersmanual.pdf)) | all documented MIDI, the panel and modes, the version display, specifications |
| D2 | DrumStation Rack owner's manual, first version | 1996 (a scan) | [Zoe Blade's notebook](https://notebook.zoeblade.com/Downloads/Documentation/Novation/DrumStation_Rack_V1_owners_manual.pdf) | the first version's text |
| D3 | Addendum to the first manual | 21 May 1996 | [Zoe Blade's notebook](https://notebook.zoeblade.com/Downloads/Documentation/Novation/DrumStation_Rack_V1_amendments.pdf) | 8-voice polyphony, fixed CC map, the Bass Station CC sharing, percussion-map corrections |

Facts are paraphrased from these documents, not quoted. Although D1 is titled D-Station, it calls the unit
DrumStation throughout and its MIDI chart is the 1996 one, so it fits the first version too (inferred).

## Firmware builds read

Our own reads of one unit's EPROMs (20 Dec 2026, two identical reads each; not published):

| ID | ROM | Size | CRC32 | SHA-1 | SHA-256 |
|---|---|---|---|---|---|
| R3 | v1.3 program (28-pin EPROM) | 32,768 bytes | `37fae871` | `abffd483dc24fe2c5a92d56513488d6633d9aee3` | `3b5f864fd2138f09d5a0e890387760eddea7bed9336a2786b20335b5cc67a992` |
| R4 | v1.3 samples (32-pin EPROM) | 524,288 bytes | `dbbc9cfe` | `61474c0bc6cfff3efe95527c57e4891f886b02aa` | `990e8e617df09793b98502f568490340659792f0036210bd4e3ed9722d10b90a` |

R4 is byte-identical to R2 below. For reference, the dump that
[MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp) uses (not read by us, not linked):

| ID | ROM | Size | CRC32 | SHA-1 |
|---|---|---|---|---|
| R1 | `v1.2.u15` (program) | 32,768 bytes | `ab9a8654` | `1914254c714d35031a456c71b1f9f9191df9126d` |
| R2 | `v1.2.u28` (samples) | 524,288 bytes | `dbbc9cfe` | `61474c0bc6cfff3efe95527c57e4891f886b02aa` |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | [MAME](https://github.com/mamedev/mame)'s `drumsta.cpp` driver source | the hardware and data-space memory map (read, not run) |
| T2 | [MAME](https://github.com/mamedev/mame)'s [MN1880 CPU core](https://github.com/mamedev/mame/blob/master/src/devices/cpu/mn1880/mn1880.cpp) and [disassembler](https://github.com/mamedev/mame/blob/master/src/devices/cpu/mn1880/mn1880d.cpp) | the CPU variant (no MMU) and decoding instructions; there is no Ghidra processor module for the MN1880 |
| T3 | a recursive-descent disassembler built on T2's decoder | following the program from its vectors through calls and branches (reading the big-endian program space), so data between routines does not derail the listing |
| T4 | a GQ-4X EPROM programmer | reading the two EPROMs (read only) |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME's `drumsta.cpp` driver](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp) (R. Belmont, AJR) | a working emulation since [26 Oct 2026](https://github.com/mamedev/mame/commit/6ec57cdad9): chips, data-space map, keys, knobs, DSP loading, DACs, the v1.2 ROMs |
| A2 | [polynominal.com: Drum Station](https://www.polynominal.com/novation-drum-station/index.html) and [Drum Station V2](https://polynominal.com/novation-drum-station-v2/index.html) | the versions, OS 1.3 in the V2, ADSP-2181 and AD1859; both pages list the service manual as wanted, and the first-version page an EPROM dump (no version given) |
| A3 | [Zoe Blade's notebook: DrumStation](https://notebook.zoeblade.com/DrumStation.html) and [her guide](https://notebook.zoeblade.com/DrumStation_guide.html) | the first manual and addendum, a program dump file and how to load it |
| A4 | [Sonicstate: Novation Drumstation](https://sonicstate.com/synth/novation_drumstation/) | owners' notes (an undersized early power supply, voice stealing) and a Windows SysEx editor, whose link is dead |
| A5 | [Sound On Sound's review](https://www.soundonsound.com/reviews/novation-drumstation) (1996) | the original unit and its polyphony |

We found no SysEx specification, firmware disassembly, service manual or test-mode report.
