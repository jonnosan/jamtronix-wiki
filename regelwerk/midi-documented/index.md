# Doepfer Regelwerk: documented MIDI implementation

Doepfer never printed a MIDI implementation chart or a byte-level dump layout for the Regelwerk. What it did publish
is spread over the manual, a page giving the dump header, its download page and the summary of its users' mailing
list. Everything below is restated from those; nothing was tried on a unit.

## Sources

| ID | Document | Date | Tag |
|---|---|---|---|
| R1 | User manual V1.0 for software V1.2 ([Doepfer PDF](https://doepfer.de/pdf/rw_man.pdf)) | first edition 13 Oct 2000 | documented |
| R2 | English online manual, preliminary edition, and its notes on presets, patterns, snapshots and strings ([Doepfer](https://doepfer.de/seq/rwme_0_3.htm)) | May 1998 | documented |
| R3 | SysEx dump header of Schaltwerk and Regelwerk ([Doepfer](https://doepfer.de/pub/rw_sw_sysformat.htm)) | undated | documented |
| R4 | Download page with the version history and the Werkmap tool ([Doepfer](https://doepfer.de/pub/regelwrk/regelwerkdownload.htm)) | 30 Jul 1999 (latest file) | documented |
| R5 | Summary of the Regelwerk mailing list, Doepfer's answers ([Doepfer](https://doepfer.de/faq/rw_faq.htm)) | to autumn 1999 | documented |

Details in [sources.md](https://wiki.jamtronix.com/regelwerk/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Maker ID | `00 20 20` (three-byte ID) | documented (R3) |
| N2 | Device byte | `12`, the same for the Regelwerk and the [Schaltwerk](https://wiki.jamtronix.com/schaltwerk/midi-documented/index.md#conventions) | documented (R3) |
| N3 | Device channel | the byte after `12`; `00`, not used | documented (R3) |
| N4 | Command | `20` single dump; no other command is documented | documented (R3) |
| N5 | Dump type | `01` pattern, `03` chunk, `04` preset | documented (R3) |
| N6 | Number | the slot number minus one, `00`–`3F` (presets and patterns 1–64) | documented (R3) |
| N7 | Chunk number | a chunk carries its number twice: at the number byte and again five bytes after it; both must be changed to move it, and changing other bytes can damage the unit's memory manager | documented (R3) |
| N8 | Checksum | none documented | documented (absent from R1–R5) |
| N9 | Packing | not documented; the bytes in between are shown only as placeholders | documented (R3) |
| N10 | Ports | dumps and remote data are taken at MIDI IN 1 and IN 2; the sequencer's notes leave only from MIDI OUT 1, real-time from either or both | documented (R1, R5) |
| N11 | Data through | the inputs pass nothing to the outputs except where a fader's input mode or the overdub function forwards matching events | documented (R1, R2) |

## Messages

### Dumps

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| D1 | `F0 00 20 20 12 00 20 04 nn …` `F7` | preset `nn`+1: the fixed part of a preset, every fader, key and parameter setting; 1,034 bytes (R5) or 1,035 (R1) | R1, R3, R5 | documented; the size disagreement between the two documents is theirs |
| D2 | `F0 00 20 20 12 00 20 03 nn …` `F7` | chunk: the variable part of preset `nn`+1, the fader and key strings and the fader names; 22 bytes when empty, and not sent at all when the preset never had a string | R3, R5 | documented |
| D3 | `F0 00 20 20 12 00 20 01 nn …` `F7` | pattern `nn`+1: eight tracks of sixteen steps; the Schaltwerk's pattern format | R1, R3 | documented |
| D4 | Send | Preset/Pattern Tools, SysEx Preset or SysEx Pattern, sends the chosen slot; a preset goes as D1 then D2 | R1 | documented |
| D5 | Receive | taken at any time; written to the slot named in the dump, not the one selected. The display shows `ReceivePres`, `Receive Pat.:` or `ReceiveChunk` with the number, or `MIDI Receive Error` / `SysEx Dump` | R1, R5 | documented |
| D6 | Receive errors | a bad format, a chunk too big for the free dynamic memory, or an input overrun while the sequencer is busy; leave short gaps between packets, and free memory and resend if a chunk does not fit | R1 | documented |
| D7 | Before V1.40 | a received preset showed its number 64 too high (`ReceivePres 065` for preset 1); fixed in V1.40 | R4, R5 | documented |
| D8 | Dump request | none documented; dumps start only from the panel | R1–R5 | documented (absent) |
| D9 | Bulk of all slots | the product page says all 64 presets and 64 patterns can be sent and received; the manual describes only one slot at a time | [product page](https://doepfer.de/rw_e.htm), R1 | documented |

The Werkmap tool (Windows) rewrites the numbers of patterns, songs, presets, chunks and tracks inside `.SYX` files of
either unit; at the time of the download page it failed to set a chunk's second number (R4, documented).

### Fader and key events

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| E1 | Note off, note, poly aftertouch, controller, program change, mono aftertouch, pitch bend | the event types a fader or key can send (`NoteOf`, `NoteEv`, `PolAft`, `Contrl`, `PrgChn`, `MonAft`, `PitBen`), on any channel; the fader's value (`Sld`) goes in either data byte | R1 | documented |
| E2 | String | any byte string up to 30 long, the fader's value at a chosen position; sent as written, whether or not it is valid MIDI | R1, R2 | documented |
| E3 | Two-byte events | from V1.70 a two-byte event (program change, mono aftertouch) is sent as two bytes; before, a third byte went with it | R4 | documented |
| E4 | Keys | each of the 24 lower keys has a key-on and a key-off event or string, and mute and demute values that its fader sends | R1 | documented |
| E5 | Outputs | each fader's event goes to OUT 1, OUT 2, both or neither | R1 | documented |
| E6 | Range | lower and upper value 0–127 per fader, reversed if wished; actuation immediate, relative or catch, with a threshold | R1 | documented |
| E7 | Rate | faders are read 8 to 24 times a second, set globally | R1 | documented |
| E8 | Master and slave | a slave fader's value is scaled by its master's; from V1.70 the slave setting survives a preset store and recall | R1, R4 | documented |
| E9 | Snapshot | the Snapshot key sends every fader's current event as ordinary MIDI, not SysEx, and arms storing it in one of up to 128 snapshot slots | R1, R5 | documented |
| E10 | Event strings | a string each for preset recall, START, STOP, CONT, REW and FORW (for example MIDI Machine Control); START, STOP and CONT strings also go out when the matching real-time message arrives | R1 | documented |
| E11 | Meta events | `TrkPat`, `TrkEnd`, `TrkVel`, `TrkNot`, `StpVel`, `StpNot`, `NoStat`, `Extens` (and `TrkRun` named in passing): faders that set sequencer values instead of sending MIDI | R1 | documented |

### Incoming MIDI

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| X1 | Matching rule | an incoming event is offered to faders 1 to 24 in turn; the first whose event matches (and whose input is right) takes it, and the search stops | R1 | documented |
| X2 | `VelOvpOne`, `VelOvpAll` | the fader's value replaces the velocity of one matching event, or of every event of that type on the channel; the result goes to the fader's output | R1 | documented |
| X3 | `VelMulOne`, `VelMulAll` | as X2, but the velocity is scaled by the fader (in software 1.xx only downwards) | R1 | documented |
| X4 | `UpdateFad` | a matching event sets the fader's stored value from outside: total recall from a computer or a second Regelwerk | R1, R2 | documented |
| X5 | `HookOnFad` | with hook mode on, the fader stays silent until a matching incoming value meets its own within the threshold | R1 | documented |
| X6 | `Ovdup/Fad` | with overdub on, matching incoming events pass to the output until the fader is moved | R1 | documented |
| X7 | Learn mode | `Event` keeps the first event received, `Ev>Str` a run of events, `Sx>Str` SysEx only, as the fader's event or string (up to about 30 bytes) | R1 | documented |
| X8 | MIDI lock | MIDI IN 1, IN 2, both or neither can be set to ignore everything but real-time messages | R1 | documented |
| X9 | Note on with velocity 0 | not treated as a note off by the overdub modes (so velocity overdub turns it into a sounding note); Doepfer planned a fix | R2 (FAQ) | documented |
| X10 | Remote control | the manual says the inputs carry remote control of fader parameters and special menus; no message for a menu is given | R1 | documented |

### Sync and real-time

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| T1 | `FA`, `FB`, `FC`, `F8` sent | in internal sync, start, continue, stop and clock go out on OUT 1, OUT 2, both (the power-on default) or neither (`Mcl1`, `Mcl2`, `Mcl1 & Mcl2`, `No Mcl-Out`) | R1 | documented |
| T2 | `FA`, `FB`, `FC`, `F8` received | `Ext. MCL1` or `Ext. MCL2` follows the clock at IN 1 or IN 2 | R1 | documented |
| T3 | Continue | `Start; Cont` resumes from the last step; `Start = Cont` restarts every track | R1 | documented |
| T4 | DIN sync | out in internal and MIDI-sync modes; in when set to `Din Sync` (clock and start/stop at the socket) | R1 | documented |
| T5 | Second STOP | clears the buffer and sends all notes off on all 16 channels | R1 | documented |
| T6 | Sync fixes | V1.10 fixed a slave running at half tempo on external sync and dropouts on the clock output | R4 | documented |
| T7 | Volatile | the sync settings are not kept at power-off | R1 | documented |
| T8 | Sequencer notes | step notes on OUT 1 only, one channel per track; the CV and gate outputs follow them | R1, R5 | documented |

### Firmware update

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| U1 | none | no update over MIDI: Doepfer considered it for the second board and dropped it on cost | R5 | documented |

## Where the unit differs from the documents

Nothing was tried on a unit. The two documents disagree on the preset block's size (D1). The English manual left out
that sequencer notes leave only from OUT 1, which the German manual states (documented: R5).
