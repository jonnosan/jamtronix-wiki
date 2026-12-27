# Ensoniq ASR-10 and EPS-16 Plus: documented MIDI implementation

Ensoniq documented the SysEx protocol in External Command Specifications: one for the EPS (June 1989), one for the EPS-16 Plus (v1.30) and one for the ASR-10. Only scans of the later two circulate; this page restates them through two projects that read them, and marks which. No unit was tried.

## Sources

| ID | Source | What it gives | Tag |
|---|---|---|---|
| R1 | [mikewolak/epstool, eps_sysex.md](https://github.com/mikewolak/epstool/blob/main/eps_sysex.md) | the EPS specification restated: framing, commands, status codes, parameter blocks, button numbers | reported |
| R2 | [martincurkovic/AKAISDS](https://github.com/martincurkovic/AKAISDS) | the EPS specification checked against the ASR-10 and EPS-16 Plus scans: shared framing, codes, per-model parameter numbers, the ASR's save command | reported |
| R3 | [Ensoniq EPS/ASR knowledge base](https://ensoniqsamplers.com/epsasr/006.html) | which buttons the virtual button press lacks | reported |
| R4 | The ASR-10 musician's manual | the SysEx recorder; it refers to the separate specification | documented (not read here in full) |

Details in [sources.md](https://wiki.jamtronix.com/asr-10/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| V1 | Header | `F0 0F 03 0n` … `F7`: Ensoniq `0F`, product `03` (EPS, EPS-16 Plus and ASR-10 alike), n = base MIDI channel − 1 | reported ([martincurkovic/AKAISDS](https://github.com/martincurkovic/AKAISDS)) |
| V2 | Command | one byte after the header | reported ([mikewolak/epstool](https://github.com/mikewolak/epstool/blob/main/eps_sysex.md)) |
| V3 | Edit context | instrument (0–7), layer (0–7), wavesample (1–127; 0 means all) as 12-bit words | reported ([mikewolak/epstool](https://github.com/mikewolak/epstool/blob/main/eps_sysex.md), [martincurkovic/AKAISDS](https://github.com/martincurkovic/AKAISDS)) |
| V4 | 12-bit word | two bytes of 6 bits each | reported ([mikewolak/epstool](https://github.com/mikewolak/epstool/blob/main/eps_sysex.md)) |
| V5 | 16-bit word | three bytes: 4, 6 and 6 bits; used for parameter blocks and wave data | reported ([mikewolak/epstool](https://github.com/mikewolak/epstool/blob/main/eps_sysex.md)) |
| V6 | Parameter number | one 12-bit word, page × 256 + item; items differ between EPS and ASR-10 (SysEx enable is page 30 item 05 on the EPS, page 34 item 12 hex on the ASR-10) | reported ([martincurkovic/AKAISDS](https://github.com/martincurkovic/AKAISDS)) |
| V7 | Handshake | 2-second timeout; a PUT with data is two messages, each answered; a WAIT response extends the timeout to 30 s; with one cable, open loop with 2 s gaps | reported ([mikewolak/epstool](https://github.com/mikewolak/epstool/blob/main/eps_sysex.md), [martincurkovic/AKAISDS](https://github.com/martincurkovic/AKAISDS)) |

## Messages

### Commands

| ID | Code | Name | Direction | Tag |
|---|---|---|---|---|
| X1 | `01` | response (status code) | both | reported ([mikewolak/epstool](https://github.com/mikewolak/epstool/blob/main/eps_sysex.md)) |
| X2 | `02` | cancel, during a wait | to unit | reported ([mikewolak/epstool](https://github.com/mikewolak/epstool/blob/main/eps_sysex.md)) |
| X3 | `03`–`08`, `0A` | get instrument, layer, wavesample parameters, wave data, pitch table, parameter, wavesample overview | to unit | reported ([mikewolak/epstool](https://github.com/mikewolak/epstool/blob/main/eps_sysex.md)) |
| X4 | `0C`–`11`, `13` | put instrument, layer, wavesample parameters, wave data, pitch table, parameter (no reply unless error), overview | both | reported ([mikewolak/epstool](https://github.com/mikewolak/epstool/blob/main/eps_sysex.md)) |
| X5 | `14` | save instrument to disk; ASR-10 and EPS-16 Plus only | to unit | reported ([martincurkovic/AKAISDS](https://github.com/martincurkovic/AKAISDS)) |
| X6 | `15`, `16`, `19` | create instrument, layer, wavesample | to unit | reported ([mikewolak/epstool](https://github.com/mikewolak/epstool/blob/main/eps_sysex.md)) |
| X7 | `17`, `1A`, `1C` | delete layer, wavesample, instrument | to unit | reported ([mikewolak/epstool](https://github.com/mikewolak/epstool/blob/main/eps_sysex.md)) |
| X8 | `18`, `1B` | copy layer, wavesample | to unit | reported ([mikewolak/epstool](https://github.com/mikewolak/epstool/blob/main/eps_sysex.md)) |
| X9 | `1D`–`2F`, `41`–`43` | audition, truncate, and wave edits: clear, copy, add, scale, invert, reverse, replicate, crossfade loops, fades, lengthen loop, mix, merge, smoothing, normalize, synthesized loop, bidirectional crossfade | to unit | reported ([mikewolak/epstool](https://github.com/mikewolak/epstool/blob/main/eps_sysex.md)) |
| X10 | `40` | virtual button press | to unit | reported ([mikewolak/epstool](https://github.com/mikewolak/epstool/blob/main/eps_sysex.md)) |
| X11 | `44` | create preset | to unit | reported ([mikewolak/epstool](https://github.com/mikewolak/epstool/blob/main/eps_sysex.md)) |

### Status codes (in a response)

| ID | Code | Meaning | Tag |
|---|---|---|---|
| Y1 | `00` | ACK | reported ([mikewolak/epstool](https://github.com/mikewolak/epstool/blob/main/eps_sysex.md), [summitt/EnsoniqEPS16Plus](https://github.com/summitt/EnsoniqEPS16Plus)) |
| Y2 | `01` | wait | reported ([mikewolak/epstool](https://github.com/mikewolak/epstool/blob/main/eps_sysex.md), [summitt/EnsoniqEPS16Plus](https://github.com/summitt/EnsoniqEPS16Plus)) |
| Y3 | `02` | insert system disk | reported ([mikewolak/epstool](https://github.com/mikewolak/epstool/blob/main/eps_sysex.md), [summitt/EnsoniqEPS16Plus](https://github.com/summitt/EnsoniqEPS16Plus)) |
| Y4 | `03`–`1E` | errors: bad parameter number or value, bad instrument, layer or wavesample, in use, file not found, memory full, no more layers or samples, sequencer running, disk busy or full, loop and crossfade limits, NAK (`17`) and more | reported ([mikewolak/epstool](https://github.com/mikewolak/epstool/blob/main/eps_sysex.md), [summitt/EnsoniqEPS16Plus](https://github.com/summitt/EnsoniqEPS16Plus)) |

### Virtual button numbers (EPS)

| ID | Numbers | Buttons | Tag |
|---|---|---|---|
| B1 | 0–7 | instrument buttons 1–8 | reported ([mikewolak/epstool](https://github.com/mikewolak/epstool/blob/main/eps_sysex.md)) |
| B2 | 16–24 | Sample, Command, Key Range, Edit, Load, MIDI, Seq/Song, Instrument, System | reported ([mikewolak/epstool](https://github.com/mikewolak/epstool/blob/main/eps_sysex.md)) |
| B3 | 32–37 | arrows, Cancel/No, Enter/Yes | reported ([mikewolak/epstool](https://github.com/mikewolak/epstool/blob/main/eps_sysex.md)) |
| B4 | 48–57 | 0–9 (Track, Env 1–3, Pitch, Filter, Amp, LFO, Wave, Layer) | reported ([mikewolak/epstool](https://github.com/mikewolak/epstool/blob/main/eps_sysex.md)) |

There is no code for Play or Stop/Continue; start and stop come only from MIDI real-time messages, and only when the unit follows MIDI clock (reported: [Ensoniq EPS/ASR knowledge base](https://ensoniqsamplers.com/epsasr/006.html)). The ASR-10's button numbers were not checked against its own specification.

### Channel and real-time messages

| ID | Message | Function | Tag |
|---|---|---|---|
| M1 | notes, controllers, poly pressure, program change | play and select, per instrument | reported ([dudumil/Ensoniq-ASR-10-Emulator](https://github.com/dudumil/Ensoniq-ASR-10-Emulator)) |
| M2 | clock, start, stop, continue | followed when the clock source is MIDI; ignored on internal clock | reported ([Ensoniq EPS/ASR knowledge base](https://ensoniqsamplers.com/epsasr/006.html)) |

## Where the unit differs from the documents

| ID | The document | Report | Tag |
|---|---|---|---|
| D1 | virtual button press presses a button | on OS 3.53 the unit jumps to the Edit screen when it receives one, so the message is unusable | reported ([Ensoniq EPS/ASR knowledge base](https://ensoniqsamplers.com/epsasr/020.html)) |
| D2 | the wavesample offsets example | the EPS and ASR-10 specifications print `00 00 40 00` for offset 200h; the arithmetic, and the EPS-16 Plus specification, give `00 00 08 00` | reported ([martincurkovic/AKAISDS](https://github.com/martincurkovic/AKAISDS)) |
| D3 | SysEx processing | when the storage device is the floppy, the unit reads the floppy during SysEx processing | reported ([Ensoniq EPS/ASR knowledge base](https://ensoniqsamplers.com/epsasr/020.html)) |
| D4 | wavesample overview | before OS 3.00 the overview command returned only half the wavesample | documented (service manual, 3.00 notes) |
