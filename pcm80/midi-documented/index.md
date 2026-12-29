# Lexicon PCM 80: documented MIDI implementation

What Lexicon documents, restated in our own words. The last section says where a unit, or the code, adds to or
differs from the documents. The exact SysEx byte layout is in a separate Lexicon document that was not available,
so the SysEx rows describe the surface, not the bytes.

## Sources

| ID | Document | Used for |
|---|---|---|
| D1 | PCM 80 User Guide (Lexicon 070-11263 Rev 1, 1997) | channels, program change, Dynamic MIDI, clock/sync, the dump surface |
| D2 | the User Guide's MIDI Implementation Chart | what is sent and received at a glance |
| D3 | a separate Lexicon "MIDI Implementation Details" document (not available) | the exact SysEx command and dump bytes — described, not reproduced, here |

Details and links in [sources.md](https://wiki.jamtronix.com/pcm80/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | Ports | 5-pin DIN IN, OUT and THRU, 31250 baud | documented |
| C2 | Channels | Receive Off / 1–16 / OMNI; Transmit Off / 1–16 (the chart gives channel 1 as the default both ways) | documented |
| C3 | SysEx manufacturer | Lexicon, `06`; the PCM 80 is product `07`; device ID selectable **0–126** (default 0) | documented; code (the product) |
| C4 | Clock | MIDI clock is both received and sent (selectable); the unit can slave its delays and LFOs to incoming clock | documented |

## Messages

### Channel messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| M1 | Program change | with Pgm Change on, program change 0–49 loads effects 0.0–4.9 of the current bank; 50–127 are ignored. A program change loads one effect, one map entry, or one chain depending on the MIDI map mode | D1 | documented |
| M2 | Bank select | selects the bank a following program change loads: 0–3 = preset banks P0–P3, 4 = the internal register bank, 5–9 reserved, 10–56 = card banks. The User Guide's list of patch sources names both CC 0 and CC 32 as bank select | D1 | documented |
| M3 | Program-change map | two internal 128-entry maps translate incoming program changes to effect numbers; more maps can live on a RAM card | D1 | documented |
| M4 | Chains | a program change can load one of 10 chains of up to 10 effects, stepped by the Pgm+ / Pgm− patch sources | D1 | documented |

### Controllers ("Dynamic MIDI")

| ID | Item | Function | Tag |
|---|---|---|---|
| Y1 | Patch sources | CC 1–119, pitch bend, aftertouch, note velocity, last / low / high note, tempo (40–400 BPM scaled to 0–127) and clock commands can each drive patched parameters; up to 10 patches per effect, each with up to 8 pivot points | documented |
| Y2 | Soft-knob CC | the front-panel ADJUST knob, the foot pedal and the two footswitches can each be assigned a CC to send; once assigned, the unit also responds to that CC as if its own control had moved | documented |
| Y3 | Reset All Controllers | received (patched parameters return to their stored values) and sendable | documented |
| Y4 | All Notes Off | received | documented |

### Sync

| ID | Message | Function | Tag |
|---|---|---|---|
| K1 | Clock | received to drive tempo delays and LFOs; sendable when the internal clock is enabled | documented |
| K2 | Start / Stop / Continue | recognised **only as patch sources** (Start and Continue read as 127, Stop as 0); they do not start or stop anything by themselves | documented |
| K3 | Song Position Pointer | not recognised | documented |

### SysEx

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | Bulk dump | whole-unit dumps of the current effect, banks, maps, chains and setups, at three selectable speeds | documented |
| X2 | SysEx automation | front-panel moves mirrored out as SysEx to another PCM 80 or an editor | documented |
| X3 | Universal Identity Request / Reply | the unit answers a Universal Device Inquiry with its Lexicon identity | documented |

## Where the unit differs from the documents

| ID | Item | Finding | Tag |
|---|---|---|---|
| W1 | Program-change load gap | loading a new effect **mutes the output for about a second** while it loads, so a program change should fall between songs or in a gap, never under a held tail | measured 30 Nov 2026 |
| W2 | Identity reply bytes | a unit answered a Universal Identity Request with `F0 7E 00 06 02 06 00 00 07 00 01 00 00 00 F7` (manufacturer `06` = Lexicon, device 0) | measured 13 Dec 2026 |
| W3 | SysEx bytes | the document with the exact bytes was not available; the frame and commands were read from the code: see [midi-undocumented.md](https://wiki.jamtronix.com/pcm80/midi-undocumented/index.md) | code |
| W4 | Bank-select CC | the User Guide names both CC 0 and CC 32 as bank select (M2); the code acts on **CC 32** only and ignores CC 0 (untried on a unit) | code |
