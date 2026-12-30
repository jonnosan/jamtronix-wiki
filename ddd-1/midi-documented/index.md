# Korg DDD-1: documented MIDI implementation

What Korg documents, restated in our own words. Nothing was tried on a unit.

## Sources

Korg, DDD-1 owner's manual: MIDI implementation (transmitted data, recognised data, SysEx use) and the MIDI
implementation chart, with the data-transfer pages ([Korg download](https://www.korg.com/us/support/download/manual/1/345/3700/),
a 2017 scan of the original). The [service manual](https://www.polynominal.com/Korg-DDD-1/korg-ddd1-service-manual.pdf)'s MIDI section repeats the same
SysEx formats. Details in [sources.md](https://wiki.jamtronix.com/ddd-1/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Channels | received on one channel, 1–16, with omni on or off (MIDI RECEIVE). Sent on a channel set for each instrument key (MIDI TRANSMIT). Both remembered | documented |
| N2 | Mode | power-up mode 1; omni on and off recognised; mono and poly ignored | documented |
| N3 | SysEx header | `F0 42 30 12`: Korg, format `30`, DDD-1 `12`. The format byte carries no channel | documented |
| N4 | SysEx switch | SysEx goes out only from DATA TRANSFER, function f-3 MIDI | documented |

## Messages

### Channel messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| D1 | Note on 25–71 | in and out: the instrument keys, velocity 1–127. Out with an immediate note off (velocity 0) | chart | documented |
| D2 | Note on 9–24 | in: sequence decay, which then applies to notes 25–71 | recognised data | documented; reported as 0–24 ([Music Technology, Nov 1986](https://www.muzines.co.uk/articles/korg-ddd1/970)) |
| D3 | Note on 72–96 | in: sequence tune, which then applies to notes 25–71 | recognised data | documented |
| D4 | Note off | in: as `8n` or as `9n` with velocity 0; notes 25–71 ignored | recognised data | documented |
| D5 | Program change 0–5 | in, only in the INST SETTING function: picks instrument setting 0–5, and may change the settings; others ignored | chart | documented |
| D6 | Omni off, omni on (CC 124, 125) | in | recognised data | documented |
| D7 | Aftertouch, pitch bend, other control changes | not used | chart | documented |

### System messages

| ID | Message | Function | Tag |
|---|---|---|---|
| Y1 | Song position | out when a bar is chosen in SONG SELECT, stopped (not beyond `3FFF`); in only while stopped in SONG SELECT | documented |
| Y2 | Song select 0–9 | out when a song is chosen in SONG SELECT, stopped; in only then | documented |
| Y3 | Clock | out with the clock INTERNAL or TAPE; in with the clock set to MIDI. Never sent while stopped | documented |
| Y4 | Start, Continue, Stop | in and out | documented |
| Y5 | Local, all notes off, active sensing, reset | not used | documented |

### SysEx

All start `F0 42 30` (N3) and end `F7`.

| ID | Message | Bytes after `F0 42 30` | Direction | Function | Tag |
|---|---|---|---|---|---|
| S1 | Sequence data | `12 48`, up to 56 data bytes (57 in the first block) | out, in | patterns, songs and instrument settings, in a series of 64-byte blocks | documented |
| S2 | Data end block | `12 4F` | out, in | ends a transfer; also sent when CANCEL is pressed | documented |
| S3 | Data dump request | `12 10` | in | the DDD-1 answers with S1 blocks and S2 | documented |
| S4 | Data dump error | `12 20` | in | the receiver failed; the DDD-1 shows an error when the transfer ends | documented |
| S5 | Device ID | `12` | out | the answer to S6, sent while in DATA TRANSFER MIDI | documented |
| S6 | Device ID request | (`F0 42 40 F7`: format `40`, no model) | in | asks for S5 | documented |
| S7 | To an SQD-1 | as S1 and S2 with `07` in place of `12` | out | sent when SAVE is run in DATA TRANSFER MIDI, for an SQD-1 sequencer's Quick Disk | documented |

## Where the unit differs from the documents

Nothing was tried on a unit. W1 and W2 are where sources differ; W3 to W8 are what the DDD-1 program does with the
documented messages (code, from the image read; [sources.md](https://wiki.jamtronix.com/ddd-1/sources/index.md#R1)).

| ID | Point | Tag |
|---|---|---|
| W1 | The decay notes start at 9 in Korg's tables and at 0 in a contemporary review | documented; reported ([Music Technology, Nov 1986](https://www.muzines.co.uk/articles/korg-ddd1/970)) |
| W2 | The same review wanted a channel for each sound; Korg's chart gives one for each instrument key on transmit only | documented; reported ([Music Technology, Nov 1986](https://www.muzines.co.uk/articles/korg-ddd1/970)) |
| W3 | The format byte carries no channel, as N3 says: the device-ID reply is sent from a fixed template in ROM, `F0 42 30 12 F7` | documented; code (`1299`) |
| W4 | SysEx is read only while DATA TRANSFER f-3 MIDI is shown: the handler (`1410`) has one caller, that page's loop. Elsewhere incoming SysEx is passed over | documented (N4, for output); code |
| W5 | The page's header check is looser than the tables: the second byte is never compared. A third byte of `40` before `F7` gets the device-ID reply; a fourth byte of `12` with a fifth of `10` (dump request), `48` (sequence data) or `4F` (end) is acted on. The LOAD itself then checks `F0 42 30` and the format byte | code (`1414`–`1483`, `13A8`–`13C5`) |
| W6 | A dump request takes the same path as choosing SAVE on the panel, and a sequence block the same path as choosing LOAD | code (`1114`–`1156`); whether LOAD then asks for confirmation not traced |
| W7 | Clock, Start, Continue and Stop are acted on inside the serial interrupt, ahead of the receive queue; other bytes go through a 128-byte ring to the parser | code (`0783`) |
| W8 | The DDD-5 uses the same frames with model byte `16` in place of `12` (`F0 42 30 16 4F F7`, `F0 42 30 16 20 F7`), and `07` when saving to an SQD-1 | code (DDD-5 image, templates at `155A`) |
