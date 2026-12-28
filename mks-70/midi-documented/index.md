# Roland MKS-70: documented MIDI implementation

What Roland documents, restated in our own words. Nothing was tried on a unit.

## Sources

Roland, MKS-70 owner's manual, the MIDI function pages, system exclusive pages and the MIDI implementation (version
1.00, 6 Sep 1986) ([roland.com](https://cdn.roland.com/assets/media/pdf/MKS-70_OM.pdf); a scan, read by OCR, so some bit
patterns were read with care). Details in [sources.md](https://wiki.jamtronix.com/mks-70/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Channels | Channel A and Channel B (MIDI functions 21, 31) feed tone A and tone B; the Control Channel (12) carries patch changes and SysEx; always omni off | documented |
| N2 | SysEx header | `F0 41 op 0n 24 ll gg …`: Roland, operation code, control channel 0–15, format 24 (the JX-10 family), level, group | documented |
| N3 | Levels and groups | level 30 a patch (group 01); level 20 a tone, group 01 tone A, 02 tone B | documented, read from the scan's OCR; the tone level and groups match [Vecoven's 4.x document](https://www.vecoven.com/superjx/downloads/files/Sysex_IPR_MidiCC_V4.pdf) (reported) |
| N4 | Gate | MIDI function 14 SYSTEM EXCLUSIVE on; the Protect switch off to receive into memory | documented |
| N5 | Notes | outside 21–108 transposed into that range | documented |

## Messages

### MIDI functions

| ID | Function | Values | Tag |
|---|---|---|---|
| F1 | 11 MODE | omni off poly, or omni off mono (guitar) | documented |
| F2 | 12 CONTROL CHANNEL | 1–16 | documented |
| F3 | 13 PATCH PROG CHANGE | program changes on the control channel select patches A1–H8 (internal), then cartridge | documented |
| F4 | 14 SYSTEM EXCLUSIVE | on, off | documented |
| F5 | 21, 31 CHANNEL A, B | 1–16 | documented |
| F6 | 22, 32 A, B PROG CHANGE | program changes on channel A or B select tones 1–100 | documented |
| F7 | 23, 33 AFTER TOUCH | on, off | documented |
| F8 | 24, 34 MIDI VOLUME | on, off | documented |

### Channel messages

| ID | Message | Function | Tag |
|---|---|---|---|
| C1 | Note on, off | velocity used | documented |
| C2 | CC 1, 5, 7 | modulation, portamento time, volume (by F8) | documented |
| C3 | CC 64, 65 | hold, portamento on and off | documented |
| C4 | Program change | tone or patch, by F3 and F6 | documented |
| C5 | Channel pressure, pitch bend | by F7 | documented |
| C6 | Mode messages | mono on, poly on, all notes off | documented |

### SysEx

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | PGR `F0 41 34 0n 24 30 01 00 pp 00 F7` | patch number, sent when the patch changes | documented |
| X2 | APR `F0 41 35 0n 24 30 01 <values> F7` | all patch factors, sent after X1 | documented |
| X3 | PGR `F0 41 34 0n 24 20 gg 00 tt 00 F7` | tone number for tone A or B, sent when a tone changes | documented |
| X4 | APR `F0 41 35 0n 24 20 gg <values> F7` | all parameters of that tone, sent after X3 | documented |
| X5 | IPR `F0 41 36 0n 24 ll gg pp vv [pp vv …] F7` | one or more patch factors or tone parameters, sent when one is edited | documented |
| X6 | BLD `F0 41 37 0n 24 30 01 00 pp <values> F7` | bulk dump of internal patch pp 0–63; 64 messages | documented |
| X7 | BLD `F0 41 37 0n 24 20 01 00 tt <values> F7` | bulk dump of internal tone tt 0–49; 50 messages | documented |
| X8 | Received | the same messages; a received patch or tone flashes its number in play mode; a BLD stream shows `MIDI BULK LOAD` and blocks playing | documented |

### Parameters

Patch factors: name (0–17), balance, detune, upper and lower split points, portamento time, bend range, key mode (dual,
split, A whole, B whole, X-fade, T-voice), total volume, aftertouch to vibrato, brilliance and volume, then for each
tone its number, chromatic shift, key assign (poly, unison, mono, in two variants), unison detune, hold, LFO depth,
portamento and bender, and the chase play level, mode, time and switch. Tone parameters 0–58: name, the two DCOs (range,
waveform, cross-mod, tune, LFO and envelope depths), the mixer, HPF, VCF, VCA, chorus, LFO and the two envelopes with
their key follow (documented).

## Where the unit differs from the documents

Nothing was tried on a unit. Others report:

| ID | Difference | Tag |
|---|---|---|
| E1 | ROMs B and C 1.03 and older can leave notes stuck; 1.06 is safe | reported ([Vecoven FAQ](https://www.vecoven.com/superjx/superjx/faq.html), [llamamusic](https://llamamusic.com/super-jx/ROMs.html)) |
| E2 | The MKS-70's SysEx works as documented; the JX-10's does not, even on 2.30 | reported ([llamamusic](https://llamamusic.com/super-jx/ROMs.html)) |
| E3 | Roland's channel is encoded in the SysEx: files made on channel 1 load only with the control channel at 1 | reported ([Vecoven FAQ](https://www.vecoven.com/superjx/superjx/faq.html)) |
