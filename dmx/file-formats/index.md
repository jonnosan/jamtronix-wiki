# DMX: file and filesystem formats

What user data the DMX stores and how. The MIDI dumps are in [midi-documented.md](https://wiki.jamtronix.com/dmx/midi-documented/index.md#dumps-sysex).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Battery-backed RAM, 8 KB (24 KB expanded) | sequences, songs, edit parameters | the panel | documented |
| M2 | Cassette | the whole memory; on Revision 3 data, single sequences and songs can be read back | cassette mode, by the rear switch | documented |
| M3 | Sample EPROMs on the voice cards | the sounds | the cards only | documented |
| M4 | MIDI (Revision 4) | the whole memory, a sequence or a song | cassette mode | documented ([addendum](https://www.electrongate.com/dmxfiles/DMX_MIDI_addendum.pdf)) |

## Formats

### Cassette signal

| ID | Item | Value | Tag |
|---|---|---|---|
| T1 | Coding | one cycle of 4,800 Hz for a 1, one cycle of 2,400 Hz for a 0, from a divided 38.4 kHz clock and a Johnson-counter sine shaper | documented ([service manual](https://polynominal.com/repair/oberheim-dmx/oberheim-dmx-service-manual.pdf)) |
| T2 | Reading | the program times each positive half-cycle; the recorder must not invert the signal | documented |
| T3 | Detection | a level detector with about 4 s delay tells the program a signal is present | documented |

### Cassette record

In order (documented: [service manual](https://polynominal.com/repair/oberheim-dmx/oberheim-dmx-service-manual.pdf)):

All rows: documented ([service manual](https://polynominal.com/repair/oberheim-dmx/oberheim-dmx-service-manual.pdf)), unless a row says otherwise.

| ID | Part | Contents |
|---|---|---|
| R1 | Leader | 6 s of 2,400 Hz |
| R2 | Sync | `0x55` |
| R3 | Version | a version number byte |
| R4 | Padding | 16 bytes of zero |
| R5 | Sync | `0x55` |
| R6 | Length | of what follows |
| R7 | Data | the sequences |
| R8 | Checksum | compared on reading; a mismatch shows an error |
| R9 | Trailer | 2,400 Hz |

| ID | Rule | Tag |
|---|---|---|
| C1 | tapes from software before 2.00 (serial B820801) and from 2.00 on can't be read by each other | documented ([service manual](https://polynominal.com/repair/oberheim-dmx/oberheim-dmx-service-manual.pdf)) |
| C2 | Revision 4 reads Revision 2 tapes whole, showing REV 2 -> REV 3, and always writes the Revision 3 format; single sequences and songs load only from Revision 3 tapes | documented ([addendum](https://www.electrongate.com/dmxfiles/DMX_MIDI_addendum.pdf)) |
| C3 | when a leader is detected, memory is cleared for the incoming data; ten errors abort; an error in an ID gives BAD TAPE ID | documented ([addendum](https://www.electrongate.com/dmxfiles/DMX_MIDI_addendum.pdf)) |
| C4 | the 0 key selects inverted playback | documented ([addendum](https://www.electrongate.com/dmxfiles/DMX_MIDI_addendum.pdf)) |

The byte layout of a sequence or song is not decoded.

### Sample EPROMs

Raw companded samples, no header; 2 KB (some percussion) to 32 KB (cymbal) (reported: [Electrongate DMX FAQ](https://www.electrongate.com/dmxfiles/dmxfiles_faq.html)).
A split card holds two sounds, one in each half (documented).
