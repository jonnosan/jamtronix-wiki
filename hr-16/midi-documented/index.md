# Alesis HR-16 and HR-16B: documented MIDI implementation

What Alesis documents, restated in our own words. Nothing was tried on a unit.

## Sources

| ID | Document | Used for |
|---|---|---|
| R1 | Alesis, HR-16 instructions (copy titled HR-16:B), MIDI/UTIL functions and the MIDI implementation chart ([ManualsDir](https://www.manualsdir.com/manuals/724207/alesis-hr-16b-mmt-8.html?page=24)) | channel, note, clock and program-change settings |
| R2 | Alesis, HR-16/HR-16B service manual 1.00, section 11, MIDI implementation ([ManualsDir](https://www.manualsdir.com/manuals/46570/alesis-hr-16.html?page=29)) | the SysEx header, the eleven commands, the dump packing and memory layout |

Details in [sources.md](https://wiki.jamtronix.com/hr-16/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Channel | MIDI/UTIL 01: 01–16, or 00 for omni (sends on channel 1, receives on all). Default omni | documented (R1) |
| N2 | SysEx header | `F0 00 00 0E 01` then a command byte `00`–`0A`, data, `F7`. `00 00 0E` is Alesis, `01` the HR-16 (the MMT-8 is `00`, by [redconfetti's copy of the MMT-8 SysEx document](https://gist.github.com/redconfetti/e10078eaf437b59d5c876bb1cd75deed)) | documented (R2) |
| N3 | SysEx enable | MIDI/UTIL page 15, SYSEX ENABLE, must be on for any command to be sent or received | documented (R2) |
| N4 | Packing | 7 bytes of memory go as 8 MIDI bytes: the 56 bits are cut into eight 7-bit groups, most significant bit first | documented (R2) |
| N5 | Addresses | pointers inside the dump are CPU addresses: subtract `8200` to find the place in the decoded dump | documented (R2) |

## Messages

### Channel and system messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| D1 | Note on | in: plays a drum when RECEIVE MIDI DRUMS (02) is on; out: pads and playback when TRANSMIT (03) is on. Each drum's note set on page 04; defaults include kick 35, snare 38, closed hat 42, mid hat 44, open hat 46, claps 39, toms 48, 45, 41, ride 51, crash 49 | R1 | documented; the default list read from a poor scan |
| D2 | Note off | neither sent nor recognised | R1 chart | documented |
| D3 | Program change | in, with MIDI/UTIL 06 on: 0–99 select patterns 00–99, 100–127 patterns 00–27 | R1 | documented |
| D4 | Clock, Start, Stop, Continue | in and out. Clock source on page 07: MIDI and internal (default), internal only, or tape sync; clock out on page 08; AUTO START (09) decides whether MIDI Start or tape sync starts playback | R1 | documented |
| D5 | Song position | used: the software history fixes a wrong song position after a tempo step in a song (1.03) and after tempo-change steps (1.09) | R2, software history | documented |
| D6 | MIDI echo | MIDI/UTIL 05 copies MIDI In to MIDI Out (default on), except SysEx. There is no Thru socket | R1; reported ([Sound On Sound, Jan 1988](https://www.muzines.co.uk/articles/alesis-hr-16-drum-machine/3449)) | documented |
| D7 | Aftertouch, pitch bend, control change, mode messages | not used | R1 chart | documented |

### SysEx commands

All start `F0 00 00 0E 01` (N2). Most data bytes are bit fields; `b` = binary.

| ID | Command | Data after the command byte | Function | Tag |
|---|---|---|---|---|
| S0 | `00` complete memory dump | the whole memory, packed (N4) | sent from the panel: hold TAPE, press ← once, then RECORD ([menu-map.md](https://wiki.jamtronix.com/hr-16/menu-map/index.md#states)); received at any time | documented |
| S1 | `01` select pattern or song | `0000000x` (0 pattern, 1 song), `0nnnnnnn` number 0–99 | selects it, as the panel would | documented (the table prints `7F` for the end byte, very probably a misprint for `F7`: inferred) |
| S2 | `02` RECORD button | `0000000x` (0 released, 1 pressed) | decides whether a received MIDI Start enters play or record; panel PLAY is unchanged | documented |
| S3 | `03` quantize and swing | `0000qqqq` (0 = 1/4, 1 = 1/6, 2 = 1/8, 3 = 1/12, 4 = 1/16, 5 = 1/24, 6 = 1/32, 7 = 1/48, 8 = 1/64, 9 = 1/384), `000sssss` swing 0–24 (0 = 50 %) | sets both | documented (the table repeats 7 for 1/64; 8 inferred from the order) |
| S4 | `04` pattern length | `0t0ccccb`, `0bbbaaaa`: t = 0 changes the end, 1 the top; length in beats as three BCD digits c b a | changes the current pattern's length | documented |
| S5 | `05` copy pattern, drum or song | a 2-byte count of unpacked bytes, a mode byte (0 pattern, 1–16 drum, 17 song), the packed pattern or song, one `00`, `F7` | appends the data to the current pattern or song; a drum copy lands on the pad hit within 3 s. Leave a second between the mode byte and the data, and wait several seconds after it | documented |
| S6 | `06` step edit | `000000xx`: 0 enter, 1 exit, 2 next beat, 3 next drum | ignored in song mode; on entering, the unit sends its quantize and swing (as `03`) | documented |
| S7 | `07` request dump | none | the unit sends `00`; ignored while playing | documented |
| S8 | `08` voice, tune, mix | 48 bytes (bytes `04`–`33` of a pattern: [file-formats.md](https://wiki.jamtronix.com/hr-16/file-formats/index.md#pattern)), sent as 55 MIDI bytes | received only: changes the current pattern's voice settings, even while it plays; ignored in song mode | documented |
| S9 | `09` communications test | `00` asks, `01` answers | the unit answers `F0 00 00 0E 01 09 01 F7` only with MIDI echo off; with echo on the asker sees its own message come back. Alesis advises sending it after `05` and waiting for the answer | documented |
| S10 | `0A` erase | none | erases the current pattern or song; ignored while playing | documented |

## Where the unit differs from the documents

Nothing was tried on a unit. Where the documents disagree with each other:

| ID | Point | Tag |
|---|---|---|
| W1 | The owner's manual read says program changes are ignored while a pattern or song plays; version 1.07 added choosing the next pattern by program change during playback, and song selection in song mode when stopped | documented (R1; [software history](https://www.manualsdir.com/manuals/46570/alesis-hr-16.html?page=26)) |
| W2 | The chart read marks Song Select as not used, and its Song Position row is not legible; the software history (D5) shows song position is used | documented |
| W3 | The owner's manual read lists MIDI/UTIL pages up to 14 (song loop); SYSEX ENABLE is page 15 in the service manual, so it probably arrived with a later version, very likely 2.00 | inferred |
| W4 | Version 2.03 fixed garbled SysEx loading when real-time messages arrived during a dump, seen with MPU-401 interfaces | documented ([service manual](https://www.manualsdir.com/manuals/46570/alesis-hr-16.html?page=28)) |
| W5 | The [SR-16 reference manual](https://www.alesis.com/rscdn/920/documents/SR16%20Reference%20Rev%20C.pdf) says the HR-16 always follows song position, with no setting | documented |
