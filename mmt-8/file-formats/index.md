# Alesis MMT-8: file and filesystem formats

What user data the MMT-8 stores and how. The SysEx wrapping is in [midi-documented.md](https://wiki.jamtronix.com/mmt-8/midi-documented/index.md#sysex-memory-dump).
The layout is from the service manual's MIDI implementation ([ManualsLib](https://www.manualslib.com/manual/1846272/Alesis-Mmt-8.html?page=14), pages 14–19),
also transcribed in [redconfetti's gist](https://gist.github.com/redconfetti/e10078eaf437b59d5c876bb1cd75deed); it is documented
unless a row says otherwise. Offsets are in the decoded block; add `0400` for the CPU address.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Battery SRAM, 2 × 32 KB | settings, 100 parts, 100 songs | the panel | documented |
| M2 | Cassette | everything, or one part or one song loaded back; the unit checks the tape holds valid MMT-8 data but does not compare it with memory | TAPE pages ([menu-map.md](https://wiki.jamtronix.com/mmt-8/menu-map/index.md#states)) | documented |
| M3 | SysEx dump | everything | MIDI | documented |

## Formats

### Memory layout

| ID | Offset | Contents | Tag |
|---|---|---|---|
| L1 | `000`–`0C7` | pointers to parts 00–99, two bytes each, high byte first; a high byte of 0 means the part is empty | documented |
| L2 | `0C8`–`0CE` | not to be changed | documented |
| L3 | `0CF`–`0D0` | pointer to the first free byte, past song 99, low byte first | documented |
| L4 | `0D1`–`0D2` | not to be changed | documented |
| L5 | `0D3`–`0D4` | free length: `FF00` minus that pointer, low byte first | documented |
| L6 | `0D5`–`101` | not to be changed | documented |
| L7 | `102`–`1C9` | pointers to songs 00–99, high byte first | documented |
| L8 | `1CA`–`1FF` | not to be changed | documented |
| L9 | `200` on | part records, then song records, in number order, empty ones skipped, no gaps | documented |

The bytes marked not to be changed hold system settings that are not described; [MMHR](https://github.com/rogerkl/MMHR)
keeps the first `200` bytes of a dump from the owner's own unit when it builds a new one (reported).

### Part record

| ID | Offset | Contents | Tag |
|---|---|---|---|
| P1 | `00`–`01` | length of the part with its header, low byte first | documented |
| P2 | `02`–`11` | offsets from the part's start to each track's data, track 8 first, low byte first | documented |
| P3 | `12`–`13` | length in beats, BCD, low byte first; 0 means empty | documented |
| P4 | `14`–`1B` | channel per track, track 8 first: 0 unchanged, 1–16 | documented |
| P5 | `1C`–`29` | name, 14 ASCII characters | documented |
| P6 | `2A` on | track data, track 8 first; an empty track is the seven bytes `80 xx xx 00 80 00 00` with the part's clock count (beats × 96) | documented |

### Track events

An event takes 7 bytes when it starts a new time and 5 when it shares the time of the 7-byte event before it; the top
bit of the first byte tells which. A 7-byte event carries a 16-bit start time after its first byte, in 1/384 notes from
the start of the part: 96 clocks a beat.

| ID | First byte (low 7 bits) | Event | Remaining bytes | Tag |
|---|---|---|---|---|
| E1 | 0–127 with the next byte's top bit clear | note | velocity, channel, duration (two bytes) | documented |
| E2 | 0–121 with the next byte's top bit set | controller | value, channel, two unused | documented |
| E3 | 122 | program change | program (top bit set), channel, two unused | documented |
| E4 | 123 | channel pressure | value (top bit set), channel, two unused | documented |
| E5 | 124 | pitch bend | unused, channel, LSB, MSB | documented |
| E6 | 125 | SysEx | two data bytes per event, a top bit marking the end | documented |
| E7 | `80` as a whole byte | end of track: the time bytes hold the part's clock count (beats × 96, low byte first), then `00 80 00 00` follow | none | documented |

### Song record

From the service manual ([page 19](https://www.manualslib.com/manual/1846272/Alesis-Mmt-8.html?page=19)) and [redconfetti's transcription](https://gist.github.com/redconfetti/e10078eaf437b59d5c876bb1cd75deed).

| ID | Offset | Contents | Tag |
|---|---|---|---|
| G1 | `00`–`01` | length of the song with its header, low byte first; the song's pointer plus this is one byte past its end | documented |
| G2 | `02` | tempo, in BPM | documented |
| G3 | `03`–`10` | name, 14 ASCII characters | documented |
| G4 | `11` on | the steps, two bytes each: part number (0–99), then the tracks that play (bit 0 track 1 to bit 7 track 8, 1 = on) | documented |
| G5 | after the last step | `FF`, end of song; part numbers 100–254 are not allowed, and a song has at most 255 steps | documented |
| G6 | song 99 | always present: when empty it holds a song named NO SONG NAME with no steps, and deleting it confuses the unit | reported ([polluxsynth/mmt8utils](https://github.com/polluxsynth/mmt8utils/blob/master/mmt8-utils.txt)) |

[MMHR](https://github.com/rogerkl/MMHR) edits a song's name, tempo, steps and track mutes (reported).

### Cassette

[MMHR](https://github.com/rogerkl/MMHR) reads MMT-8 cassette recordings, which it recognises by a header `55 80 01`
(the HR-16's is `55 81 01`), with per-record checksums (reported). [brandock/mmt8](https://github.com/brandock/mmt8)
decodes a WAV of a tape dump to MIDI files, finding a 1200 Hz carrier tone first, and
[rogerkl/mmt8-hr16-tape-sysex-dump](https://github.com/rogerkl/mmt8-hr16-tape-sysex-dump) turns one into the SysEx
dump, as the tape holds the same bytes as memory, one checksummed record per part or song, without the first `200`
settings bytes (both reported). The bit cells are not described by Alesis.
