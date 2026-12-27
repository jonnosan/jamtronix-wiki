# Akai S900: documented MIDI implementation

What Akai documents, restated in our own words. Nothing here was tried on a unit.

## Sources

| ID | Document | Used for | Tag |
|---|---|---|---|
| R1 | Akai, MIDI system exclusive data format for S900, disk version 2.0 (document EX 92001 to EX 92011), scanned at the [Internet Archive](https://archive.org/details/Akai_S900_SysEx_format) | every SysEx table below | documented |
| R2 | S900 operator's manual, [Internet Archive](https://archive.org/details/synthmanual-akai-S900ownersmanual): the MIDI chart and the MIDI function's pages | channel, modes, chart | documented |
| R3 | Addendum to the S900 owner's manual: sending a sample from the front panel, printed at the back of the [S950 operator's manual](https://archive.org/details/synthmanual-akai-S950ownersmanual) (its last page is missing from that scan) | the panel key chord | documented |

Details in [sources.md](https://wiki.jamtronix.com/s900/sources/index.md).

## Conventions

| ID | Item | Rule | Tag |
|---|---|---|---|
| V1 | Akai exclusive header | `F0 47 cc ff 40 nn 00`: `47` Akai, `cc` MIDI channel 0–15, `ff` function, `40` (64) the S900's identifier, `nn` program or sample number where it applies, `00` reserved | documented |
| V2 | Who speaks first | the S900 never sends on its own: everything it sends answers a request, so reading it needs a two-way connection. It can receive with only one cable | documented |
| V3 | Numbers | programs are asked for by their number in the PLAY list, samples by their order in memory, both from 0 | documented |
| V4 | DB (8-bit value) | two bytes: low seven bits, then the top bit | documented |
| V5 | DW (16-bit) and DD (32-bit) | four or eight bytes, each byte of the value sent as a DB, low byte first | documented |
| V6 | DB* (name) | ten characters as ten DBs, 20 bytes | documented |
| V7 | TB (21-bit, sample dump) | three bytes of seven bits, low first | documented |
| V8 | SW (12-bit sample word) | two bytes: the top seven bits, then the next five shifted left by two; offset binary, so zero is `40 00` | documented |
| V9 | Checksum | exclusive-OR of the data bytes, leaving out the seven header bytes | documented |
| V10 | Time-out | after the first six bytes of an Akai message, bytes may not be more than 2 seconds apart, or the S900 gives up | documented |
| V11 | Signed values | two's complement within their field | documented |

## Messages

### Akai exclusive: requests (received)

`F0 47 cc ff 40 nn 00 F7`.

| ID | ff | Name | Asks for | Tag |
|---|---|---|---|---|
| A1 | `00` | RDRS | the drum-trigger settings | documented |
| A2 | `01` | ROVS | the overall settings | documented |
| A3 | `02` | RPRGM | program `nn` with its keygroups | documented |
| A4 | `03` | RCAT | the catalogue of program and sample names | documented |
| A5 | `04` | RSPRM | the parameters of sample `nn` | documented |
| A6 | `05` | SECRE | switches reception of the common sample-dump messages on, for this channel's unit | documented |
| A7 | `06` | SECRD | switches it off, so one S900 of several on a line can be picked | documented |

### Akai exclusive: data (received and sent)

| ID | ff | Name | Body after the header | Tag |
|---|---|---|---|---|
| A8 | `07` | DRS, drum settings | drum inputs on/off, sensitivity, 40 reserved bytes, then eight 60-byte blocks, one per trigger input: input number, MIDI channel and note it plays, gain, threshold, capture, on and recovery times (in 0.25 ms), and fixed hardware constants; checksum, `F7` (533 bytes) | documented |
| A9 | `08` | OVS, overall settings | 80 bytes: current program's name, Akai exclusive send channel, the MIDI test-note channel, key and velocity, basic channel (128 added for omni), CC 7 loudness on/off, control from MIDI or RS-232, program change on/off, pitch-wheel range, RS-232 rate in tens of baud; checksum, `F7` | documented |
| A10 | `09` | PRGM, program | `nn` = program number: on receipt it replaces that program and becomes the selected one. 76 bytes of program parameters (name, keyboard tilt, positional crossfade, number of keygroups 1–31), then 140 bytes per keygroup: key range, velocity switch, amplitude and filter envelopes, velocity amounts, warp, LFO, control bits (transpose, velocity crossfade, one-shot and others), output, MIDI channel offset, modulation depths, and for each of the soft and loud sample its name, transpose, filter and loudness; checksum, `F7` | documented |
| A11 | `0A` | SPRM, sample parameters | `nn` = sample number. 120 bytes: name, length in words, original rate in Hz, nominal pitch in 1/16 semitone (C3 = 960), loudness offset, replay mode (`O`, `L` or `A`), end, start, loop length, type (0 normal, 255 velocity crossfade), direction (`N` or `R`); checksum, `F7` | documented |
| A12 | not legible in the scan read | CAT, name catalogue | sent in answer to RCAT: one 12-byte block per entry, `P` or `S`, its number, and the name; checksum, `F7` | documented |

### Sample dump (System exclusive common)

The format of the Prophet 2000, which predates the MIDI Sample Dump Standard. It has no channel byte, so every sampler that hears it answers; see A6 and A7.

| ID | Message | Bytes | What it does | Tag |
|---|---|---|---|---|
| D1 | Sample dump header | `F0 7E 01`, sample number (two bytes, high always 0), bits per word, sample period in ns (TB), length in words (TB), loop start (TB), loop end (TB), mode (0 looping, 1 alternating) | starts a dump. The S900 sends 12 bits a word and takes 8 to 16; period 15,259 to 500,000 ns; 200 to 475,020 words. A loop start within five words of the end means one-shot | documented |
| D2 | Sample blocks | block number (low seven bits only), 60 sample words as SW, checksum (exclusive-OR of the 120 data bytes); `F7` after the last block | the sample data. How each block is framed is not legible in the scan read | documented |
| D3 | Request sample dump | `F0 7E` RSD code, sample number, `00`, `F7` | asks for a sample by its order in memory. The code byte is not legible in the scan | documented |
| D4 | Acknowledge | `F0 7E 7F F7` | block or header received | documented |
| D5 | Not acknowledged | `F0 7E 7E F7` | send that block again | documented |
| D6 | Abort | `F0 7E 7D F7` | stops the dump | documented |

With handshaking, the S900 allows up to 10 seconds between blocks instead of the 20 ms of the original, so a computer can use its disk mid-dump (documented). The parameters the Prophet 2000 header lacks travel in A11 (documented).

### Channel messages and modes

| ID | Message | S900 | Tag |
|---|---|---|---|
| C1 | Note on, off | received, notes 24 to 96 for playing; release velocity used | documented |
| C2 | Pitch bend | received, range 0 to 12 semitones | documented |
| C3 | CC 1, CC 64 | modulation wheel, sustain | documented |
| C4 | CC 7 | loudness, when enabled (A9) | documented |
| C5 | Program change | received, 1 to 32 | documented |
| C6 | Channel pressure | received (LFO depth) | documented |
| C7 | Modes | omni on or off, poly or mono; channel 1 and mode 1 without a disk, otherwise from the disk's settings | documented |
| C8 | Sent | nothing but SysEx replies and the test note of MIDI page 02 | documented |
| C9 | Clock, song position, start, stop | not used | documented |

### Sending a sample from the panel

| ID | Step | Tag |
|---|---|---|
| P1 | EDIT SAMPLE, choose the sample | documented |
| P2 | press 0, ON and OFF together: the EDIT SAMPLE light stops flashing | documented |
| P3 | PAGE down: the screen says the sample is being sent over MIDI, then returns to page 01 | documented |
| P4 | one more step returns the unit to normal; it is on the missing page of the scan read | documented |

### RS-232

| ID | Item | Value | Tag |
|---|---|---|---|
| S1 | Use | the same Akai exclusive messages, instead of MIDI; chosen on MIDI page 05, by an overall-settings message (A9), or by loading a disk saved with them | documented |
| S2 | Port | DB-25 female, wired as DCE; 8 data bits, no parity, 1 stop bit; RTS/CTS handshake needed above 50,000 baud | documented |
| S3 | Rates | 300 to 19,200 baud and non-standard rates up to 100,000; 9,600 by default | documented |

## Where the unit differs from the documents

Nothing was tried on a unit. Others report:

| ID | Item | Tag |
|---|---|---|
| X1 | the S900 can't exchange samples with units that use the MIDI Sample Dump Standard; Akai's own S700, X7000 and S950 work | documented (R3); reported ([mpc-forums](https://www.mpc-forums.com/viewtopic.php?p=829132)) |
| X2 | transfers between Akai samplers of any model work; with other makes they are hard, because the protocol is only nearly the standard | reported ([Espen Kraft, via matrixsynth](https://www.matrixsynth.com/2022/05/akai-s700-s900-midi-sample-dumps.html)) |
