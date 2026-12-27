# Sequential Prophet 2002: documented MIDI implementation

Sequential printed the SysEx format in the owner's manual (reported: [wusel76/Prophet2012](https://github.com/wusel76/Prophet2012/blob/main/docs/manual/README.md),
whose author built his editor from it). No copy of that manual was obtained for this page, so the messages below are restated from two
open-source implementations that follow it: [p2000floppy](https://sourceforge.net/projects/p2000floppy/) by Klaus Michael Indlekofer and
[wusel76/Prophet2012](https://github.com/wusel76/Prophet2012). The Sample Dump Standard is documented by the MIDI Manufacturers Association.

## Sources

| ID | Source | Used for | Tag |
|---|---|---|---|
| R1 | [p2000floppy](https://sourceforge.net/projects/p2000floppy/) 1.2.1 (2019), its definitions file | message bytes, record sizes | reported |
| R2 | [wusel76/Prophet2012](https://github.com/wusel76/Prophet2012) | message bytes as sent to real units | reported |
| R3 | [Music Technology, December 1986: the MIDI Sample Dump Standard](https://www.muzines.co.uk/articles/the-new-standard/211), by Chris Meyer of Sequential | the sample dump and its history | reported |

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Maker ID | `01` (Sequential) | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| N2 | Second byte | `00` in a request, `11` in a dump | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| N3 | Packet number | `00`–`0F` a sound, `30`–`3F` a sound with its sample addresses and map settings applied, `40`–`4B` a preset, `60`–`6F` a map, `7E` delete, `7F` recover | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/), [wusel76/Prophet2012](https://github.com/wusel76/Prophet2012)) |
| N4 | Data | each byte as two MIDI bytes (nibbles) | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| N5 | Byte order | sample addresses big-endian, 24 bits | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| N6 | Sample addresses | absolute in a dump; relative to their half of memory on a 512 K-word disk | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |

## Messages

### Parameter dumps

| ID | Message | Function | Tag |
|---|---|---|---|
| D1 | `F0 01 00 pp F7` | request packet `pp`: a sound, a preset or a map | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/), [wusel76/Prophet2012](https://github.com/wusel76/Prophet2012)) |
| D2 | `F0 01 11 0s` + 152 nibbles + `F7` | sound `s` (76 bytes): envelopes, filter, velocity, sample start, loops and end, loop flags, root key, tuning table, per-map transpose, top key and mix, sample rate | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| D3 | `F0 01 11 3s` + 152 nibbles + `F7` | the same, sent to the unit with its sample addresses and map settings taken as given | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/), [wusel76/Prophet2012](https://github.com/wusel76/Prophet2012)) |
| D4 | `F0 01 11 4p` + 94 nibbles + `F7` | preset `p` (47 bytes): maps, LFO, keyboard mode, split, voices, arpeggiator, bend range, MIDI mode and channels | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| D5 | `F0 01 11 6m` + 44 nibbles + `F7` | map `m` (22 bytes): offsets to the sounds' envelopes, filter, velocity and direction | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| D6 | `F0 01 11 7E nn F7` | delete: sample `00`–`0F`, half A `10`, half B `11`, all `12` | reported ([wusel76/Prophet2012](https://github.com/wusel76/Prophet2012)) |
| D7 | `F0 01 11 7F nn F7` | recover a deleted sample `00`–`0F` | reported ([wusel76/Prophet2012](https://github.com/wusel76/Prophet2012)) |

### Sample Dump Standard

The Prophet 2000 was the first instrument to use it (reported: [Music Technology](https://www.muzines.co.uk/articles/the-new-standard/211)).

| ID | Message | Function | Tag |
|---|---|---|---|
| S1 | `F0 7E cc 03 ss ss F7` | dump request for sample `ss ss`, low 7 bits first | documented (MMA); reported ([Music Technology](https://www.muzines.co.uk/articles/the-new-standard/211)) |
| S2 | `F0 7E cc 01 …` | header: sample number, bits, period in ns, length, loop start and end, loop type | documented (MMA) |
| S3 | `F0 7E cc 02 kk` + 120 bytes + checksum `F7` | data packet; for 12-bit samples 60 words a packet | documented (MMA); reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| S4 | `F0 7E cc 7F kk F7`, `7E`, `7D`, `7C` | ACK, NAK, cancel, wait | documented (MMA) |

The Prophet keeps 16 samples, 8 in each half of memory, and loops only forwards in the sustain loop as SDS describes it (reported:
[Music Technology](https://www.muzines.co.uk/articles/the-new-standard/211)). The Prophet's own sound dump (D2) carries the second, release loop and
everything else that SDS does not.

### Channel messages and modes

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | MIDI modes per preset | 1, 3A, 3B, 4 (mode 4: eight voices shared out over 16 channels); one or two channels per preset | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/), [Sound On Sound](https://www.soundonsound.com/reviews/sequentials-prophet-2000-samplers)) |
| C2 | Received | notes with velocity, pitch bend, modulation, volume, clock (for the arpeggiator), program change; aftertouch on the 2002, added to the 2000 by a later update | reported ([International Musician](https://www.muzines.co.uk/articles/sequential-circuits-prophet-2000/5102), [Sound On Sound](https://www.soundonsound.com/reviews/sequentials-prophet-2000-samplers)) |
| C3 | Arpeggiator rate | can follow MIDI clock | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |

## Where the unit differs from the documents

Nothing was tried on a unit. The [Prophet 2012 manual](https://github.com/wusel76/Prophet2012/blob/main/docs/manual/README.md) reports SysEx
packets that arrive damaged with some disks loaded, for reasons its author did not find.
