# Korg SQ-1: documented MIDI implementation

## Sources

Korg's SQ-1 MIDI Implementation, revision 1.00 (27 Feb 2015), the MIDI implementation chart (dated 7 Oct 2014) and
the FAQ / tips sheet ([sources.md](https://wiki.jamtronix.com/sq-1/sources/index.md) D2–D4). The owner's manual (D1) adds the ports and the global
settings.

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Ports | MIDI OUT on a 3.5 mm stereo jack (a mini-plug-to-DIN adapter cable comes with the unit; the jack's wiring standard is not stated, so use Korg's cable); USB-MIDI, both directions. **No DIN MIDI IN**: everything received comes over USB | documented |
| N2 | Channels | the global MIDI channel is set at power-on ([menu-map.md](https://wiki.jamtronix.com/sq-1/menu-map/index.md), `global`). Channel A sends on that channel, channel B on the next one up (16 wraps to 1) | documented |
| N3 | Device ID | the SysEx replies carry the global channel as `g` (0–F) | documented |
| N4 | Korg IDs | manufacturer `42`; SQ-1 family `31 01`, member `00 00` (both LSB first) | documented |
| N5 | When it sends | notes, clock, Start and Stop are sent **only while the SQ-1 is the clock master** (running from its own clock). Active Sensing and SysEx replies are sent regardless | documented |

## Messages

### Sent

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| T1 | `9n kk 40` | Note On, fixed velocity 64; `kk` 48–108. Channel A on the global channel, B on the next | D2 | documented |
| T2 | `9n kk 00` | Note Off (as Note On, velocity 0) | D2 | documented |
| T3 | `F8`, `FA`, `FC` | Timing Clock, Start, Stop | D2 | documented |
| T4 | `FE` | Active Sensing | D2 | documented |
| T5 | `F0 7E 0g 06 02 42 31 01 00 00 mm mm MM MM F7` | Identity Reply, answering R6: minor version then major version, two bytes each, LSB first | D2 | documented |
| T6 | `F0 42 50 01 0g dd 31 01 00 00 mm mm MM MM F7` | Korg Search Device Reply, answering R7; `dd` is echoed from the request | D2 | documented |

No controller, pitch bend or program change is sent. The CV-only features (LINEAR behaviour, SLIDE) don't reach MIDI:
over MIDI every channel behaves as if quantised chromatically, and slides are not sent (D4).

### Received (USB only)

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| R1 | `8n kk vv`; `9n kk 00`; `9n kk vv` | Note Off / On. Drive the **MIDI-to-CV converter**: the note sets the CV and opens the gate of the channel it arrives on (A or B). A running sequence takes priority | D2, D4 | documented |
| R2 | `Bn 78 00` | All Sound Off | D2 | documented |
| R3 | `Bn 7B 00` | All Notes Off | D2 | documented |
| R4 | `F8`, `FA`, `FC` | Timing Clock, Start, Stop; **only while nothing is plugged into SYNC IN** (SYNC IN wins, and carries clock only) | D2, D4 | documented |
| R5 | `FE` | Active Sensing | D2 | documented |
| R6 | `F0 7E gg 06 01 F7` | Identity Request; `gg` = the global channel or `7F` (any) | D2 | documented |
| R7 | `F0 42 50 00 dd F7` | Korg Search Device Request | D2 | documented |

Nothing else is received: no SysEx for settings or patterns, no program change, no Song Position Pointer.

## Where the unit differs from the documents

On one unit, firmware 1.03:

| ID | Point | Tag |
|---|---|---|
| W1 | both identification queries (R6 with the channel as `7F` or 1, and R7) are answered; the version bytes are `03 00 01 00` = 1.03 | measured 24 Dec 2026 |
| W2 | under Windows the queries are answered only when sent to the second MIDI output port (`MIDIOUT2 (SQ-1)`); its clock arrives on the single input port | measured 24 Dec 2026 |

Two points still to check:

| ID | Point | Tag |
|---|---|---|
| U1 | A tutorial reports that the SQ-1 also sends notes when clocked from SYNC IN, though not when it follows USB clock ([betterfirmware's SQ-1 note](https://github.com/ericdahl-dev/betterfirmware/blob/main/research/devices/korg-sq1.md), citing a Cycling '74 tutorial). The document says notes go out only when it is clock master | reported |
| U2 | Whether R1 uses the note's velocity anywhere (the gate output is fixed at about 10 V, so probably not) | inferred |
