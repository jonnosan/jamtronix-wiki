# Roland MC-50 and MC-50mkII: documented MIDI implementation

What Roland documents, restated in our own words. Nothing was tried on a unit.

## Sources

| ID | Document | Used for |
|---|---|---|
| R1 | Roland, MC-50 owner's manual (Reference), MIDI implementation version 1.00 for Super-MRC and Super-MRP, and the two charts ([Roland](https://static.roland.com/assets/media/pdf/MC-50_MC-50MKII_OM.pdf)) | everything below unless a row says otherwise |
| R2 | Roland, MC-50mkII addendum, 1992 ([Roland](https://static.roland.com/assets/media/pdf/MC-50MKII_AD.pdf)) | the REMOTE sync setting; Standard MIDI Files |

Details in [sources.md](https://wiki.jamtronix.com/mc-50/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Channels | no basic channel: every channel is handled alike. MIDI 1 picks which channels are recorded | documented (R1) |
| N2 | SysEx | the unit has no SysEx of its own and no device ID: SysEx received is recorded (with EX on in MIDI 2) and played back as data. The manual's Roland exclusive pages describe the general Roland format (`F0 41 dev model cmd … sum F7`, one-way RQ1 `11` and DT1 `12`, handshake `40`–`4F`) and its checksum, as a help for typing SysEx events by hand for other Roland gear | documented (R1) |
| N3 | Recording SysEx | short messages only; a bulk dump of several kilobytes overflows the buffer | reported ([Music Technology, Jan 1991](https://www.muzines.co.uk/articles/roland-mc50-micro-composer/761)) |
| N4 | Two outputs | each phrase track is set to MIDI OUT 1 or 2 (FUNC 11) | documented (R1) |

## Messages

### Recorded

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| D1 | Note on, note off | recorded; a note-off is stored as a note-on of velocity 0 | R1 | documented |
| D2 | Poly pressure, control change 0–63 and 64–120, program change, channel pressure, pitch bend | recorded, each when its switch in MIDI 2 (receive status) is on | R1 | documented |
| D3 | System exclusive, Tune Request | recorded when EX is on in MIDI 2 | R1 | documented |
| D4 | Reset All Controllers, All Notes Off, Omni Off, Omni On, Mono, Poly | not recorded; All Notes Off (and the mode messages, which count as All Notes Off) end held notes with note-offs | R1 | documented |
| D5 | Active Sensing | once it has arrived, recording stops if nothing follows within about 420 ms | R1 | documented |

### Sync

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| Y1 | Clock, Start, Continue, Stop | followed when FUNC 1 sync clock is MIDI. mkII adds REMOTE: Start, Continue and Stop obeyed, tempo kept internal | R1, R2 | documented |
| Y2 | Song Position, Song Select | received in standby when sync is MIDI | R1 | documented |
| Y3 | Clock, Start, Continue, Stop, Song Position, Song Select | sent when CLK is on in MIDI 3 (transmit condition) | R1 | documented |
| Y4 | FSK tape sync | FUNC 1 TAPE: follows Tape Sync II; the pilot tone starts it from the top | R1 | documented |
| Y5 | Super-MRP | follows clock, Start, Continue, Stop, Song Position and Song Select (0–98) when REMOTE is on in its configuration | R1 | documented |

### Sent by the unit

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| T1 | Omni Off, Poly | on all 16 channels when a system program starts | R1 | documented |
| T2 | All Notes Off | on a channel whose notes are all turned off | R1 | documented |
| T3 | Active Sensing | with ActS on in MIDI 3 | R1 | documented |
| T4 | Soft thru | with THRU on in MIDI 3, received messages are echoed, except All Notes Off and system common and real-time messages | R1 | documented |
| T5 | UTIL 8 (tune modules) | Tune Request, and note 69 (`45`) on at velocity 64 then off, on every channel | R1 | documented |
| T6 | STOP + MIDI (reset) | on every channel: modulation and hold (CC 1 and 64) to 0, channel pressure 0, pitch bend centred, Reset All Controllers, All Notes Off | R1 | documented |

## Where the unit differs from the documents

Nothing measured. From the code (MC-50 0017 and mkII 0060 ROMs), nothing found that differs from the documents:

| ID | Item | What the code shows | Tag |
|---|---|---|---|
| W1 | No SysEx of its own (N2) | neither ROM holds a Roland (`F0 41`) or universal (`F0 7E`) header anywhere, so no identity reply, bulk dump or remote command is expected; how a received `F0` is buffered for recording was not traced | code (no header bytes); no reply inferred |
| W2 | MIDI ports (N4) | OUT 1 and IN are the HD64180's serial channel 0 and OUT 2 its channel 1, both at 31,250 baud (the ROM's MIDI check; [hardware.md](https://wiki.jamtronix.com/mc-50/hardware/index.md#A6)) | code; baud from the 10 MHz crystal inferred |
| W3 | Sync (Y1–Y3) | the sync and clock handling was not traced; the documented behaviour stands | documented only |
