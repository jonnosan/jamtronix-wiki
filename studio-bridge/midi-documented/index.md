# Studio Bridge: documented MIDI implementation

What TASCAM document, restated in our own words, and where the unit differs.

## Sources

| ID | Document | Covers |
|---|---|---|
| A1 | TASCAM, *Studio Bridge Owner's Manual* (D01441320A) | §10-7 MIDI functions (p. 44), the MIDI chart (p. 58), USB (pp. 13, 50–57) |
| A2 | TASCAM, *Model Series DAW Control Mode Manual* (MA-3932A) | HUI / Mackie Control emulation and its own MIDI chart (p. 20) |

Details and links in [sources.md](https://wiki.jamtronix.com/studio-bridge/sources/index.md).

## Conventions

All rows: documented (the owner's manual), unless a row says otherwise.

| ID | Item | Value |
|---|---|---|
| V1 | Ports | MIDI IN and MIDI OUT (5-pin DIN); USB MIDI to a computer |
| V2 | Role | a sync **master** only: it generates clock, SPP and MTC and receives nothing |
| V3 | Thru | data from the computer leaves MIDI OUT; MIDI IN goes to the computer. MIDI IN never controls the unit |

## Messages

All rows: documented (the owner's manual), unless a row says otherwise.

| ID | Message | Sent | Received | Detail |
|---|---|---|---|---|
| M1 | Clock (F8) | when MIDI CLOCK/SPP is on | no | during play and record only; follows the metronome tempo and time signature |
| M2 | Song Position Pointer | when MIDI CLOCK/SPP is on | no | on locate |
| M3 | Start / Stop / Continue | chart: no (but see D1) | no | |
| M4 | MTC quarter frames | when MIDI TIMECODE is on | no | 30 fps non-drop, during play and record |
| M5 | MTC full message | when MIDI TIMECODE is on | no | on locate |
| M6 | Notes, CC, PC, other | no | no | passed through only |
| M7 | Generated clock and MTC | to MIDI OUT and to the computer over USB at the same time | | |

**DAW control mode** (MENU > DAW CONTROLLER) [documented]: the unit becomes a HUI or Mackie Control surface for a
computer DAW; its transport drives the DAW, and its own recorder transport is out of use. In that mode it sends
key, fader (pitch bend), encoder (CC) and SysEx messages, and recognises only LED, switch and display feedback: no
transport, clock, SPP or MTC. The mode survives a power cycle.

## Where the unit differs from the documents

| ID | Topic | What the unit does | Tag |
|---|---|---|---|
| D1 | **Start / Stop** | **sent**, despite the chart: a drum machine on its MIDI OUT starts when PLAY is pressed. Which exact messages (Start vs Continue after a locate) is not yet logged | measured 26 Nov 2026 |
| D2 | Clock while stopped | none: clocked gear free-runs or holds when the recorder stops | measured 28 Nov 2026 |
| D3 | **USB MIDI cables** | the USB MIDI interface declares 16 jacks: **four cables**, named "Studio Bridge MIDI IN/OUT" and "DAW Control IN/OUT 1–3". **Cable 0 is the real MIDI port** (clock, SPP, transport, the DIN thru); 1–3 carry DAW control only (one HUI/Mackie surface each). A clock listener must open cable 0 | measured 14 Dec 2026 (descriptors) |
| D4 | STOP | one press only **pauses** (PLAY flashes); a second press stops. What a pause sends on MIDI is not yet logged | measured 14 Dec 2026 |
| D5 | REC | pressing REC alone **starts recording** (the manual says so; it is easy to miss) | documented; measured 14 Dec 2026 |
| D6 | Slaving | none at all: no sync input of any kind | documented |
