# Casio RZ-1: file and filesystem formats

What user data the RZ-1 stores and how. The SysEx transfer is in [midi-undocumented.md](https://wiki.jamtronix.com/rz-1/midi-undocumented/index.md).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Data RAM, 8 KB, battery | patterns, songs and chains, tempo, MIDI settings, current numbers and mode | the panel | documented (contents); size reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/rz1.cpp)) |
| M2 | Sample RAM, 2 × 8 KB, battery | the four user samples | SAMPLING | documented; size reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/rz1.cpp)) |
| M3 | Cassette, MT socket | rhythm data and sample data, saved separately; verified on load | MT SAVE, MT LOAD | documented |
| M4 | SysEx | rhythm and sample data | the protocol in [midi-undocumented.md](https://wiki.jamtronix.com/rz-1/midi-undocumented/index.md) | reported ([R-Massive](https://zine.r-massive.com/casio-rz-1-midi-sysex/)) |
| M5 | Casio sound tapes | audio to sample from, not data | line in | reported ([MAME software list](https://github.com/mamedev/mame/blob/master/hash/rz1_cass.xml)) |

## Formats

### Samples

| ID | Item | Value | Tag |
|---|---|---|---|
| F1 | Format | 8-bit signed, mono, 20 kHz ([R-Massive's SysEx page](https://zine.r-massive.com/casio-rz-1-midi-sysex/) gives about 20,833 Hz), in ROM and RAM | reported ([R-Massive](https://zine.r-massive.com/casio-rz-1-pcm-sound-rom-hacking/)) |
| F2 | ROM A (CM5) | toms 1–3, kick, snare, rimshot, closed hat, open hat, click, then unused space; ROM B (CM6): clap, ride, cowbell, crash. Each replacement must keep the same length | reported ([R-Massive](https://zine.r-massive.com/casio-rz-1-pcm-sound-rom-hacking/); [MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/rz1.cpp)) |
| F3 | RAM | four pads of about 0.205 s at offsets 0, 0.205, 0.41, 0.615 s; pad 4 one sample shorter | reported ([R-Massive](https://zine.r-massive.com/casio-rz-1-mt-jack/)) |
| F4 | Linking | a byte at the end of sample data: bit 7 samples 1+2 linked, bit 6 samples 3+4, bit 5 all four; bits 0–4 must be clear | reported ([R-Massive](https://zine.r-massive.com/casio-rz-1-midi-sysex/)) |

### Tape

| ID | Item | Value | Tag |
|---|---|---|---|
| G1 | Modulation | FSK: 2.4 kHz for 1, 1.2 kHz for 0; about 1,800 baud on average; a leader of about 8 s of 2.4 kHz | reported ([R-Massive](https://zine.r-massive.com/casio-rz-1-mt-jack/), citing the service manual) |
| G2 | Bytes | 8 data bits, least significant first, then even parity | reported |
| G3 | Blocks | 128 data bytes and two more (one a sum modulo 256, the other not identified); 32 blocks for each sample pad, 128 in all (16,384 bytes) | reported ([R-Massive](https://zine.r-massive.com/casio-rz-1-mt-jack/)) |
| G4 | Decoders | MAME loads tapes through its TRS-80 Level II format; R-Massive offers its own encoder and decoder | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/rz1.cpp); [R-Massive](https://zine.r-massive.com/casio-rz-1-mt-jack/)) |

### Rhythm data

Not decoded. Its SysEx dump is 15,486 bytes, nibble-coded with handshakes (reported: [R-Massive](https://zine.r-massive.com/casio-rz-1-midi-sysex/)).
