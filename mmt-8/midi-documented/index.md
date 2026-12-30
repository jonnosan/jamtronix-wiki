# Alesis MMT-8: documented MIDI implementation

What Alesis documents, restated in our own words, then how the 1.11 code handles it. Nothing was tried on a unit.

## Sources

| ID | Document | Used for |
|---|---|---|
| R1 | Alesis, MMT-8 instruction manual, MIDI chapters and implementation chart ([ManualsLib](https://www.manualslib.com/manual/207506/Alesis-Mmt-8.html)) | echo, filter, clock, click, tape, dump |
| R2 | Alesis, MMT-8 service manual 1.00, section 11, MIDI implementation ([ManualsLib](https://www.manualslib.com/manual/1846272/Alesis-Mmt-8.html?page=14)) | the dump header, packing and memory layout |

The same dump document is transcribed in [redconfetti's gist](https://gist.github.com/redconfetti/e10078eaf437b59d5c876bb1cd75deed),
from a file once offered on an owners' site. Details in [sources.md](https://wiki.jamtronix.com/mmt-8/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Channels | each track plays on the channels it was recorded on, or on a channel set for that track in that part (0 means unchanged, 1–16) | documented (R1, R2) |
| N2 | SysEx header | `F0 00 00 0E 00`: `00 00 0E` is Alesis, `00` the MMT-8 (the [HR-16](https://wiki.jamtronix.com/hr-16/midi-documented/index.md#conventions) is `01`). No command byte follows: the memory block comes straight after | documented (R2) |
| N3 | Packing | 7 bytes of memory go as 8 MIDI bytes: the 56 bits cut into eight 7-bit groups, most significant bit first | documented (R2) |
| N4 | Addresses | pointers in the dump are CPU addresses: subtract `0400` to find the place in the decoded block | documented (R2) |
| N5 | Timing | event times and durations count clocks of 1/384 note, four times MIDI clock's resolution: 96 clocks a beat | documented (R2); 96 a beat also reported ([Music Technology, Feb 1988](https://www.muzines.co.uk/articles/alesis-mmt8-sequencer/2238)) |

## Messages

### Channel messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| D1 | Note on and off, with velocity | recorded with their duration; release velocity not kept | R1 | documented; release velocity reported ([Music Technology, Feb 1988](https://www.muzines.co.uk/articles/alesis-mmt8-sequencer/2238)) |
| D2 | Pitch bend | recorded and played | R1, R2 | documented |
| D3 | Control change 0–121 | recorded and played; CC 64 = 0 sent on every channel at stop (1.03 on) | R2 | documented |
| D4 | Program change | recorded and played as an event; doesn't select parts on stock software | R2 | documented; the part selection inferred (it is what [SLOP-8](https://github.com/ewanuno/SLOP-8) adds) |
| D5 | Channel pressure | recorded when the filter lets it in (off by default) | R1, R2 | documented |
| D6 | Polyphonic pressure | not recorded and not echoed | R1 | documented |

### Echo and filter

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| E1 | MIDI ECHO | sends MIDI In to MIDI Out: on the incoming channels with the record channel at ALL, else on that channel. SysEx and polyphonic pressure are not echoed; clock is echoed only when the MMT-8 is clocked by MIDI | R1 | documented; the channel rule reported ([Music Technology, Feb 1988](https://www.muzines.co.uk/articles/alesis-mmt8-sequencer/2238)) |
| E2 | MIDI FILTER | one page per kind: notes, pitch bend, aftertouch, controllers, program change, SysEx, then the channel to record (ALL or 1–16). A kind turned off is neither recorded nor echoed. Default all on but aftertouch and SysEx | R1 | documented; the page list reported ([Music Technology, Feb 1988](https://www.muzines.co.uk/articles/alesis-mmt8-sequencer/2238)) |

### System messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| Y1 | Clock | CLOCK page 1: MIDI & INTERNAL (default: whichever starts first, MIDI Start or PLAY), INTERNAL ONLY, TAPE SYNC. Page 2: MIDI clock out, on by default | R1 | documented |
| Y2 | Start, Stop, Continue | followed with clock source MIDI & INTERNAL; AUTO START (on by default) decides what PLAY and a received Start do | R1 | documented; the outcome table is garbled in the scan |
| Y3 | Song position pointer | recognised | — | reported ([Sound On Sound, Jan 1988](https://www.muzines.co.uk/articles/alesis-mmt-8-midi-recorder/3459)); [audiodestrukt/mmt8](https://github.com/audiodestrukt/mmt8)'s disassembly names a routine that sends song position (reported); the 1.11 code receives it at `0E8F` and sends it at `30BD`, followed by a Continue (code) |
| Y4 | SysEx events | recorded into tracks as events and played back (filter off by default) | R1, R2 | documented |

### SysEx: memory dump

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| D10 | `F0 00 00 0E 00` + packed memory + `F7`, received | loaded whenever it arrives, with no page selected; **replaces everything in memory**; the unit then shows song 99 | R1, R2 | documented |
| D11 | the same, sent | TAPE held, PAGE DOWN once, RECORD: the whole used memory in one message. A Yamaha MDF-1 holds it below 85 % memory used, a DX7IIFD below 25 % | R1, R2 | documented |
| D12 | dump request | none: a dump is started only from the panel | R2 | documented (only the dump is described) |

The layout of the block is in [file-formats.md](https://wiki.jamtronix.com/mmt-8/file-formats/index.md#memory-layout).

## Where the unit differs from the documents

| ID | Behaviour | Tag |
|---|---|---|
| W1 | Right after memory is cleared, the first dump sent in is ignored and a second one is needed | reported ([SLOP-8 manual](https://github.com/ewanuno/SLOP-8/blob/7b2d16f5cfdf81c4e2e2f4c073dfe0eaaf56643b/SLOP-8_2.09_manual.md#saving-and-loading-songs), of the original as well) |
| W2 | In 1.11, too much incoming MIDI at once can stop MIDI In until the unit itself sends something; a one-digit channel then + or − can set an impossible channel | reported ([SLOP-8](https://github.com/ewanuno/SLOP-8), which fixes both) |
| W3 | The MIDI implementation chart in the scanned owner's manual is too garbled to read row by row; rows above come from the text | documented (scan quality) |
| W4 | 1.11 sorts incoming status bytes with two jump tables: by the top bits at `0B47` (note off, note on, polyphonic pressure, control change, program change, channel pressure, pitch bend, system) and system messages by the low four bits at `0DBB`. Polyphonic pressure goes to the drop path, as [D6](#D6) says | code |
| W5 | Of the system messages, 1.11 acts on SysEx (`F0`), Song Position (`F2`), the end of SysEx (`F7`), Clock (`F8`), Start (`FA`), Continue (`FB`) and Stop (`FC`); `F1`, Song Select (`F3`), `F4`–`F6`, `F9` and `FD`–`FF` are dropped | code |
| W6 | Each Clock adds 4 to the tick counter, so 24 clocks a beat become the 96 of [N5](#N5) | code |
| W7 | Start, Continue and Stop are acted on only when two variables (`FF0E` and `FF1A`) both read 1; that these are the clock-source and AUTO START settings of [Y1](#Y1) and [Y2](#Y2) is not shown | code; the meaning not traced |
| W8 | The dump receiver at `0DE6` compares the four bytes after `F0` with `00 00 0E 00` one at a time; on any mismatch it skips data bytes until the next status byte, so no other SysEx has an effect. On a match it shows RECEIVING DATA FROM MIDI and unpacks into memory from `0400` | code; the header documented ([N2](#N2)) |
| W9 | The dump sender at `748B` writes `F0 00 00 0E 00`, then the memory from `0400` packed seven bytes into eight, then `F7`; the TAPE page shows SENDING OUT DATA TO MIDI | code; documented ([D11](#D11)) |
| W10 | A recorded SysEx event plays back with `F0` added before its first data byte and `F7` after its last (`1470`–`14E9`) | code |
