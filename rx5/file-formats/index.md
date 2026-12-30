# Yamaha RX5: file and filesystem formats

What user data the RX5 stores and how. The bulk dump over MIDI is described in [midi-documented.md](https://wiki.jamtronix.com/rx5/midi-documented/index.md).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Battery RAM, 24 KB | patterns, songs, chains, key data, edited and copied voice parameters, the 12 RAM voice copies | the panel | documented; size from the circuit diagram |
| M2 | RAM4 data cartridge | sequence and voice data; jobs #01–#04 save, #11–#14 load, #21–#24 verify, #30 formats | Cartridge mode | documented |
| M3 | Cassette | jobs #01–#05 save, #11–#15 load, #21 on verify | Cassette mode | documented |
| M4 | MIDI bulk dump | all sequence and voice data | MIDI jobs #09, #10 | documented |
| M5 | Waveform Data Cartridge | 28 voices on the one supplied; others sold (WRC-02 Jazz & Fusion, WRC-03 Heavy Metal, WRC-04 Effects) and third-party ones | the rear slot, read-only | documented (supplied cartridge); others reported ([Vintage Synth Explorer](https://www.vintagesynth.com/yamaha/rx5)) |
| M6 | Internal wave ROMs | 24 voices, 12-bit | — | documented |

## Formats

### Waveform Data Cartridge

As read and written by [jacobvosmaer/rx5rom](https://github.com/jacobvosmaer/rx5rom), whose parser is based on
[gligli/rx5usb](https://github.com/gligli/rx5usb) (reported). A cartridge holds one or more 128 KB banks.

| ID | Offset | Size | Contents | Tag |
|---|---|---|---|---|
| R1 | `0x0000` | 4 | zero | reported |
| R2 | `0x0004` | 1 | ROM ID | reported |
| R3 | `0x0005` | 1 | number of voices | reported |
| R4 | `0x0006` | 32 each | voice records | reported |
| R5 | `0x03FE` | 2 | checksum, big-endian: the sum of bytes `0x0000`–`0x03FD` | reported |
| R6 | the bank's last 2 bytes | 2 | checksum of everything before them; present on Yamaha's cartridges, use by the RX5 unconfirmed | reported |
| R7 | after the table | | sample data, 25 kHz | reported |

Voice record (reported, same source):

| ID | Offset | Contents | Tag |
|---|---|---|---|
| V1 | `0x00`, `0x01` | octave and note | reported |
| V2 | `0x02` | bit 0: sample format, 8- or 12-bit | reported |
| V3 | `0x03`–`0x05` | start address (24 bits, bits 8–16 used); bit 6 of `0x03` clear means the voice loops | reported |
| V4 | `0x05`–`0x07`, `0x08`–`0x0A`, `0x0B`–`0x0D` | loop start, loop end and end addresses, 24 bits each | reported |
| V5 | `0x0E`–`0x13` | attack rate, decay 1 rate, release rate, decay 2 rate, decay 1 level, gate time | reported |
| V6 | `0x14`–`0x16` | bend rate, bend range, reverse attack rate | reported |
| V7 | `0x17`, `0x18` | level, output channel | reported |
| V8 | `0x1A`–`0x1F` | name, six characters | reported |

The tool's author notes that its loop start and loop end fields don't yet work as expected (reported). The internal
wave ROMs' layout has not been published.

### Data cartridge, tape and bulk dump

The bulk dump's header is known from the code: Yamaha's ID, the device byte, format `7E`, a two-byte count and the
signature `LM  8512  `, then the data and a checksum ([U1](https://wiki.jamtronix.com/rx5/midi-undocumented/index.md#U1), code). The data's layout, and
the data cartridge and tape formats, are not decoded. [MaxPastushkov/rx5cart](https://github.com/MaxPastushkov/rx5cart) reads and writes a RAM4 replacement's
contents as a raw file (reported, untested by its author).
