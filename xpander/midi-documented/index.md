# Oberheim Xpander and Matrix-12: documented MIDI implementation

What Oberheim documents, restated in our own words. The byte-level facts come from Oberheim's Xpander MIDI
specification, which covers both models; the copy read is [xplorer2716's transcription](https://github.com/xplorer2716/OberheimXpanderMidiSpec),
which merges three old text versions of it and adds a few notes. The MIDI pages come from the two owner's manuals.
Nothing was tried on a unit.

## Sources

| ID | Document | Date | Tag |
|---|---|---|---|
| R1 | Oberheim, Xpander MIDI specification (covers the Matrix-12), as transcribed in [xplorer2716/OberheimXpanderMidiSpec](https://github.com/xplorer2716/OberheimXpanderMidiSpec); the original scan was not obtained | original undated; transcription 2008, revised 2024 and 2026 | documented (the specification); reported (the transcription) |
| R2 | Oberheim, Xpander owner's manual, first edition: the MIDI pages | June 1984 | documented |
| R3 | Oberheim, Matrix-12 owner's manual, first edition: the MIDI pages and the Xpander compatibility notes | September 1986 | documented |

Details in [sources.md](https://wiki.jamtronix.com/xpander/sources/index.md). Where the transcriber marks a value as unsure, the row says so.

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Header | `F0 10 dd cc …`: Oberheim's ID `10`, device number `dd`, command `cc` | documented (R1) |
| N2 | Device number | `02` for the Xpander and the Matrix-12, except the Matrix-12's multi-patch dumps, which use `04`. The Matrix-6 family uses `06` ([Matrix-6R](https://wiki.jamtronix.com/matrix-6r/midi-documented/index.md#N1)) | documented (R1) |
| N3 | Length | fixed by the command; the unit counts the data bytes and treats the message as complete, so `F7` is ignored on receipt (but always sent). Page edits may carry up to six updates, taken three bytes at a time | documented (R1) |
| N4 | Values | 8-bit quantities go as two bytes, the low 7 bits first and the top bit in bit 0 of the second byte; patch data sends every value this way, even when the second byte is 0 | documented (R1) |
| N5 | Checksum | none in any message | documented (R1: no field is given) |
| N6 | Gate | MIDI ENABLES: SYSTEMX passes all SysEx (page editing and patch transfer); CONTROL passes pitch bend, pressure and controllers; PATCH passes program changes; ECHO merges MIDI IN into OUT (not SysEx) | documented (R1, R2) |
| N7 | Running status | implemented; nothing is acted on until a message is complete | documented (R1) |
| N8 | Memory protect | the rear switch also refuses patch data from MIDI, and the display says the memory is protected | documented (R3) |

## Messages

### MIDI pages (Master page, MIDI)

| ID | Page | Function | Tag |
|---|---|---|---|
| P1 | Basic channel | the channel for program changes, the whole-unit controllers and all-notes-off | documented |
| P2 | CTRLS | which MIDI source feeds Lever 1, Lever 2, Pedal 1, Pedal 2 and Pressure: any controller 0–121, pitch bend or channel pressure, or the rear pedal jacks. Lever 1 and Pedal 1 are kept per channel, Lever 2 and Pedal 2 once for the unit | documented |
| P3 | ENABLES | SYSTEMX, XMITCV (Xpander), ECHO, CONTROL, PATCH; velocity curve linear, EXPO 1, EXPO 2 (EXPO 3 on the Matrix-12); CV POLY or CV MONO; DEFAULTS ON or NO DEFAULTS (main software 1.1 and earlier) | documented |
| P4 | SEND | sends the edit buffer of the selected single or multi patch to a chosen number on another unit; needs SYSTEMX; not reachable by MIDI | documented |
| P5 | RESET | all notes off, and MIDI settings back to default (basic channel 1, every enable off) | documented |
| P6 | MUTE | clears the gates of all voices, as all-notes-off | documented |

Power-on MIDI defaults (main software 1.1 and earlier, with DEFAULTS ON): basic channel 1, omni on, SysEx, CV
transmit, echo, controls and patch changes off, velocity EXPO 1, CV POLY (documented, R1, R2). From main software 1.2
the Xpander, and always the Matrix-12, keep their MIDI settings through power-off (documented, R1).

### Channel messages

| ID | Message | Direction | Function | Tag |
|---|---|---|---|---|
| C1 | Note on, note off | in | for each voice listening to the channel, directly or through a zone; note-off velocity is kept as the release velocity. A note-off to an ungated voice assigned to the channel retunes it with a multi-trigger | documented (R1) |
| C2 | Note on, note off | out (Xpander) | with XMITCV, each rear gate sends a note at velocity `40` with its CV as the note, on the basic channel (CV POLY) or one channel per CV (CV MONO); the Matrix-12 sends its keyboard on each zone's channel when the zone's MIDI OUT is on | documented (R1) |
| C3 | Control change | in | 7-bit only: no MSB/LSB pairing, and switch controllers act on all values. Mode messages count only on the basic channel | documented (R1) |
| C4 | Program change | in, out | 0–99 on the basic channel, with PATCH on: a multi patch in multi mode, a single patch in single mode, and in patch-edit mode the single patch for every selected voice. Typing two digits sends it; + and − send a SysEx instead ([X11](#X11)) | documented (R1) |
| C5 | Channel pressure | in | kept per channel; a note-off does not clear it | documented (R1) |
| C6 | Pitch bend | in | only 8 bits used; feeds Lever 1 (per channel) or Lever 2 (whole unit) as assigned | documented (R1) |
| C7 | `7B`–`7F` | in | each only performs an all-notes-off for its channel; from main software 1.4 an all-notes-off clears only the notes that channel started | documented (R1) |
| C8 | Tune request `F6` | in | selects the Tune page and auto-calibrates oscillator frequency, pulse width, filter frequency and resonance; never sent. The Matrix-12 manual adds that a slave ignores tune request when the master tunes | documented (R1, R3) |
| C9 | Clock, song position, active sensing | — | not listed as received | documented (R1: absent from the receive summary) |

### SysEx

All messages begin `F0 10 02` (device number 2) and end `F7`. Received means acted on with SYSTEMX on; sent means the
unit echoes the matching front-panel action (documented, R1).

| ID | Command | Bytes after the header | Function | Direction | Tag |
|---|---|---|---|---|---|
| X1 | `00` | `tt pp` | program dump request: type 0 a single patch, other values a multi patch; number 0–99. Answered with X2; the edit buffer is untouched | in | documented |
| X2 | `01` | `tt pp <data>` | program dump: type 0 single, 1 multi; number 0–99. Received data is stored at that number at once; sent by SEND, by a request, and in an all-data dump. Matrix-12 multi dumps use device `04` | in, out | documented |
| X3 | `02` | `00` (Xpander) or `01` (Matrix-12) | all-data dump request: every single patch, then every multi patch, each as its own X2 message | in | documented |
| X4 | `04` | `lo hi` | copy: in multi mode with one voice selected, copies that voice's edit buffer to the voices named by a bit mask as in X10, the low two bits 0; not across the Matrix-12's two voice boards | in, out | documented |
| X5 | `05` (Xpander), `06` (Matrix-12) | `00`; `01` + up to 80 characters; `02` | display control: 00 off, 01 writes ASCII `20`–`5F` into a separate buffer from its start and shows it on the two middle displays, 02 on. With no text, 01 shows the buffer as it was | in | documented |
| X6 | `07` | `pp` | store the current edit buffer at number 0–99: the multi patch, or the selected voice's single patch | in, out | documented |
| X7 | `0A` | `00` + up to six groups of `id 00 rot_lo rot_hi val_lo val_hi` | page edit: `id` `00`–`05` the six buttons above the displays, `08`–`0D` the six below, `18`–`1D` the six encoders; `rot` the turn and `val` the value, each an 8-bit two's complement number as N4. Clearing a modulation on the Matrix-12's routings page sends id `0A`, value `3F` | in, out | documented |
| X8 | `0B` | `page sub` | page and sub-page select, by the page numbers below; ignored if the page does not exist in the current mode | in, out | documented |
| X9 | `0C` | `lo hi` | master transpose, two's complement; the range given as ±24 is marked unsure by the transcriber | in | documented (range unsure) |
| X10 | `0D` | `lo hi` | programmer switches: SINGLE `01 00`, MULTI `02 00`, voices 1–5 (or 7–11) `04`, `08`, `10`, `20`, `40` with `00`, voice 6 (or 12) `00 01`; several patch-edit keys at once are ORed. Changing mode also reports the levers and pedals | in, out | documented |
| X11 | `0E` | `0000 0xx0` | up/down: bit 3 the + key, bit 2 the − key; the patch number step these keys make goes out only as this message. Its values were corrected after the first printing | in, out | documented |
| X12 | `0F` | `00` + groups of `id 00 action lo hi` | modulation edit on the current page, `id` 0–5 the modulation slot: 0 add source (0–26), 1 delete, 2 change source, 3 set amount, 4 turn amount, 5 set quantize, 6 toggle quantize, 7 + or − | in, out | documented |
| X13 | `10` | `nn` | card select (Matrix-12): 0 voices 1–6, 1 voices 7–12 | in | documented |

Power-on sends the pedal positions; recalling the OBERHEIM basic patch (STORE with CLEAR) sends the controller
values and a jump to the VCO 1 page (documented, R1).

The specification gives the single-patch layout field by field ([file-formats.md](https://wiki.jamtronix.com/xpander/file-formats/index.md#single-patch)).

### Page numbers for X8

| ID | Page (hex) | Page | Tag |
|---|---|---|---|
| G1 | `00`–`09` | master, tune, chain, master misc (Matrix-12) or gate (Xpander), voices on/off, MIDI, cassette, send cassette, check cassette, from cassette | documented |
| G2 | `0F`–`15` | cassette loads: all, one, single, multi, chain, start, global | documented |
| G3 | `16`–`1B` | MIDI basic channel, controllers, enables, send patch, reset, mute | documented |
| G4 | `1D` | version | documented |
| G5 | `20`–`23` | VCO 1, VCO 2, VCF/VCA, FM/LAG | documented |
| G6 | `28`–`2C`, `30`–`34` | envelopes 1–5, LFOs 1–5 | documented |
| G7 | `38`–`3A`, `40`–`43` | tracking generators 1–3, ramps 1–4 | documented |
| G8 | `50`–`54`, `58` | Matrix-12 zones 1–5, misc name | documented |
| G9 | `59`, `63`–`66` | Xpander name, zone, zone input, zone limits, zone mode | documented |
| G10 | `60`–`62`, `67`–`6B` | transpose, pan, voice assign (CV/MIDI), volume, vib, Matrix-12 name, detune, modulation routings | documented |

The list as transcribed has gaps (`0A`–`0E`, `1C`, `1E`, `1F` and others); whether those numbers are used is not stated.

### Between Oberheim models

| ID | Pair | What crosses over | Tag |
|---|---|---|---|
| E1 | Matrix-12 to Matrix-12 | with SYSTEMX on both, every patch-edit, master-page and multi-patch action on one is copied by the other | documented (R3) |
| E2 | Matrix-12 and Xpander | the same, except functions one lacks (zones 4–6, the voices 1–6/7–12 key, the Matrix-12's MISC page; the Xpander's CV inputs and XMITCV); entering the Tune page is copied, the tuning is not | documented (R3) |
| E3 | Xpander voice software and Matrix-12 patches | an Xpander with voice software 1.3 or later accepts single patches from a Matrix-12; the first release, 1.0, does not | documented (R3) |
| E4 | Matrix-6 family | its SysEx uses device `06`; the 6R's own code also answers `F0 10 02 0D` ([Matrix-6R](https://wiki.jamtronix.com/matrix-6r/midi-undocumented/index.md)), the form of X10 | documented (both headers); the 6R's handler is that folder's finding, linked |

## Where the unit differs from the documents

Nothing was tried on a unit and no firmware has been read. Two documented points disagree: the specification names
main software 1.4 and later ([C7](#C7)), while owners' accounts of Oberheim's update notes stop at 1.2 for the Xpander
and 1.1 for the Matrix-12 ([boot-and-firmware.md](https://wiki.jamtronix.com/xpander/boot-and-firmware/index.md#V7)).
