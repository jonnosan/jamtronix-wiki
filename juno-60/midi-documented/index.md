# Roland Juno-60: documented MIDI implementation

**None: the Juno-60 has no MIDI.** It came out in 1982, before MIDI; its digital port is Roland's **DCB** (Digital
Communication Bus), which carries key information only on this model (documented: owner's manual, service notes).
MIDI comes by an outside converter, Roland's MD-8 or the [Kenton Pro-DCB](https://kentonuk.com/product/pro-dcb-mk3/),
or by an internal kit such as the [Miditec MK-60](https://archive.org/details/Miditec_MK-60_Roland_Juno-60_MIDI_Retrofit_1989)
or the [Tubbutec Juno-66](https://tubbutec.de/juno-66/) (reported; [P1](#P1)–[P4](#P4)). This page restates what
Roland documents for the DCB.

Facts are paraphrased, not quoted. See [sources.md](https://wiki.jamtronix.com/juno-60/sources/index.md).

## Sources

- JUNO-60 Service Notes (Roland, 10 Apr 1983): the DCB interface circuit, data format, key code and connector.
- JUNO-60 owner's manual (1983): the DCB paragraph on the remote controls page, and its warning to use the port only
  with the OP-8.
- MD-8 owner's manual (Roland): what an MD-8 passes to and from the Juno-60.

## Conventions

All rows: documented (service notes), unless a row says otherwise.

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Line | asynchronous serial from an 8251A USART: 31,250 bit/s (2 MHz / 64), 8 data bits, odd parity, 2 stop bits | documented; code (`-238`: mode byte `DD` written to the 8251 at `0x0612`) |
| N2 | Handshake | separate BUSY, DATA and CLOCK lines in each direction; a receiver's busy line holds off the sender | documented |
| N3 | Connector | pins 1–3 BUSY, DATA, CLOCK in; 4 ground; 5–7 BUSY, DATA, CLOCK out; 8 unregulated supply. Ground (pin 4) must stay connected | documented |
| N4 | Block | an identifier byte, data bytes, and an end mark; sent again continuously or every 10–100 ms, always whole | documented |
| N5 | Identifiers | `F1`–`FE`; `FD` patch code (one byte), `FE` key code; the rest undefined. Data bytes stay within `00`–`F0` | documented |
| N6 | End mark | `FF`, unless the length is fixed by the identifier or the next identifier ends the block | documented |
| N7 | Cables | a one-way DCB cable (the arrow points to the unit being played) and a two-way one, which echoes a unit's own output back to it | documented |

## Messages

### Key code

All rows: documented (service notes), unless a row says otherwise.

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| K1 | `FE c1 c2 c3 c4 c5 c6 FF` | the key code: one byte a channel, bit 7 the gate (1 on), bits 0–6 the key number from the service notes' key table; the Juno-60 sends six channels, continuously; a released channel stays in the block with its gate off | service notes | documented |
| K2 | `FE` + any number of channels, from another unit | received: the Juno-60 assigns its six voices to the channels as if they were played on its own keyboard; when more than six gates are on, the voice whose gate came on first is taken | service notes | documented |
| K3 | the same note on both keyboards | the first gate wins while it is on; both must be released before it sounds again | service notes | documented |
| K4 | `FD p` (patch code) | sent by the JP-8 and OP-8; **ignored** by the Juno-60, which goes back to its main loop on any identifier but `FE` | service notes | documented; code (`-238`: the check for `FE` at `0x0048`) |

### Through outside interfaces

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| P1 | MIDI notes via an MD-8 | key information both ways; with the Juno-60, program changes are not passed | MD-8 owner's manual | documented |
| P2 | MIDI notes via a [Kenton Pro-DCB](https://kentonuk.com/product/pro-dcb-mk3/) | notes both ways, outputs for filter control and arpeggio clock, a programmable LFO | Kenton's page | reported |
| P3 | MIDI via the [Miditec MK-60](https://archive.org/details/Miditec_MK-60_Roland_Juno-60_MIDI_Retrofit_1989) | an internal kit on the DCB harness: notes in and out on a DIP-switched channel, program changes received; it also wires to IC14 and IC16 on panel board B | its instructions (1989) | reported |
| P4 | MIDI via the [Tubbutec Juno-66](https://tubbutec.de/juno-66/) | replaces the CPU: MIDI in and out, clock, pitch bend and filter by MIDI; the DCB no longer works | Tubbutec's page | reported |

## Where the unit differs from the documents

Nothing measured or read from the code. The owner's manual says to connect the DCB only to an OP-8, while the
service notes and the MD-8 manual describe links to the JP-8 and MD-8 as well (documented).
