# Yamaha QX5FD: documented MIDI implementation

What Yamaha documents, restated in our own words. Nothing was tried on a unit.

## Sources

| ID | Document | Used for |
|---|---|---|
| R1 | Yamaha, QX5FD owner's manual, pages 50–84 (the copy read; [polynominal](https://www.polynominal.com/yamaha-qx5fd/assets/files/yamaha-qx5fd-manual.pdf), also listed in [Yamaha's manual library](https://usa.yamaha.com/support/manuals/)): MIDI Transmit and Receive (p. 55–56), MIDI 1 and MIDI 2 (p. 60–64), the SysEx data format (p. 78–79), the MIDI implementation chart of 1 Mar 1988, version 1.0 (p. 84) | everything here |
| R2 | Yamaha, QX5 owner's manual ([polynominal](https://www.polynominal.com/YAMAHA-Qx5/assets/files/yamaha-qx5-manual.pdf)) | clock source and step-record controllers, shared with the QX5 |

Details in [sources.md](https://wiki.jamtronix.com/qx5fd/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Channels | the unit has no basic channel: it records each event with its own channel. INPUT ASSIGN (MIDI 1) maps or blocks each incoming channel; OUTPUT ASSIGN maps or mutes each channel on playback | documented (R1) |
| N2 | Device number | MIDI 2 job 4: off or 1–16. Sequence bulk data and dump requests are taken only on a matching number; when off, every SysEx is recorded as data | documented (R1) |
| N3 | SysEx header | `F0 43`, then a sub-status in the high nibble and the device number (0–F) in the low: `0n` bulk data, `2n` dump request; format byte `0A` for sequence data | documented (R1) |
| N4 | Own messages | SysEx with sub-status 0, 1 or 2 and a matching device number is for the unit itself and is not recorded or echoed; only bulk data (0) and the dump request (2) are described | documented (R1) |
| N5 | Packing | each byte of memory goes as two MIDI bytes, its high nibble then its low nibble | documented (R1) |
| N6 | Blocks | a dump is split into blocks of at most 4,096 bytes; each is: count high, count low (7 bits each; header plus data), the header, the data, a checksum of header plus data. One `F0 43 0n 0A` opens the dump and one `F7` closes it after the last block. The sender waits 100 ms after each block | documented (R1) |
| N7 | Block header | the ten ASCII characters `LM  NSEQ1 `: L, M, two spaces, NSEQ1 and a trailing space. The spacing is read from a scan, and the trailing space is inferred from Yamaha's usual ten-byte header | documented; the spacing inferred |
| N8 | Checksum | the manual does not give the method; on Yamaha's other bulk formats it is the two's complement of the low 7 bits of the sum | inferred |

## Messages

### Channel messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| C1 | Note on, note off | recorded and played back, notes 0–111 on the chart; velocity recorded unless VELOCITY (MIDI 1 job 3) is off, when every note is stored at 64. Note off is sent as note on with velocity 0 | R1 | documented |
| C2 | Polyphonic and channel aftertouch | recorded when AFTERTOUCH (job 4) is on | R1 | documented |
| C3 | Pitch bend | recorded when PITCH BEND (job 5) is on | R1 | documented |
| C4 | Control change 0–63 | recorded when CONTROL CHNG (job 6) is on | R1 | documented |
| C5 | Control change 64–121 | always recorded (switches such as sustain) | R1 | documented |
| C6 | Program change 0–127 | recorded and played back | R1 | documented |
| C7 | Local on/off, All Notes Off (123) | Local recorded as data; All Notes Off received: with ECHO on Direct the unit sends note-offs for every note it is holding | R1 | documented |
| C8 | Active sensing | sent and received | R1 | documented (chart) |

### System messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| Y1 | Timing clock | sent when CLOCK OUT is on (SHIFT + CLOCK); followed when the clock source is MIDI. Sources: internal, MIDI or tape (FSK) | R1, R2 | documented |
| Y2 | Start, Continue, Stop | received when REMOTE IN (MIDI 2 job 1) is on, sent when REMOTE OUT (job 2) is on. A received Start always plays from measure 1, Locate or not | R1 | documented |
| Y3 | Song Position Pointer | received with REMOTE IN; sent with REMOTE OUT when playing from the Locate point or moving during playback, followed by Continue after LOCATE DELAY (100–390 ms, Setup job 6) | R1 | documented |
| Y4 | Song Select | received with REMOTE IN, sent with REMOTE OUT; the chart's note says it resets the song position and is sent only when received | R1 | documented (chart) |
| Y5 | Tune request, System Reset | ignored and not sent | R1 | documented (chart) |
| Y6 | Other SysEx | recorded as sequence data when SYS. EXCLUSIVE (MIDI 1 job 7) is on; the manual suggests this for keeping voice dumps on disk | R1 | documented |

### SysEx

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| S1 | `F0 43 0n 0A` blocks… `F7` | **sequence bulk data**: tracks 1–8 and macros 1–32. Sent by MIDI TRANSMIT (Load/Save job 8) on its own channel setting, which starts equal to the device number, and in answer to S2. On receipt, records arriving fill their own tracks and macros and the others are kept. A full memory takes about 50 seconds | R1 | documented |
| S2 | `F0 43 2n 0A F7` | **dump request**: the unit answers with all of tracks 1–8 and macros 1–32. MIDI RECEIVE (job 9) sends one and waits for the data | R1 | documented |
| S3 | either, during play, record or edit | ignored | R1 | documented |
| S4 | from a QX7 or QX21 | the QX5FD accepts their sequence data but cannot send to them; QX5 and QX5FD exchange data both ways | R1 | documented |

### Echo

| ID | Setting | What MIDI OUT carries | Source | Tag |
|---|---|---|---|---|
| E1 | Off | playback only | R1 | documented |
| E2 | Direct | everything received, as received, apart from the unit's own SysEx and system common and real-time messages; notes pass the 32-note key table | R1 | documented |
| E3 | Rec Monitor | what is received after INPUT ASSIGN, OUTPUT ASSIGN and the recording filters: what would be recorded | R1 | documented |

## Where the unit differs from the documents

Nothing measured or read from code.
