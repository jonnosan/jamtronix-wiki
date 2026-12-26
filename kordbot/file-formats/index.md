# ISLA KordBot: file and filesystem formats

What user data the device stores. The firmware image is in [boot-and-firmware.md](https://wiki.jamtronix.com/kordbot/boot-and-firmware/index.md). Numbers are little-endian.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Internal memory | the current state while it is on; it is saved to the card (`/state`, `/settings`), so without a card the unit starts with its defaults | the unit only | code; measured 25 Dec 2026 |
| M2 | SD card (FAT16 or FAT32, readable on a computer) | banks, projects, sequences, MIDI files, the automatic saves | the unit's file pages; Setup > SD Card > USB Mass Storage shows it to a computer | documented; code (the file systems) |

## Formats

| ID | Item | Folder | What is known | Tag |
|---|---|---|---|---|
| F1 | Bank, `.kmb` | `/banks`, `/kbexp` | 12 mem-pad chords: [layout below](#banks-kmb). 700+ factory banks in 19 genres, and 1,300+ more in a free expansion | documented (contents); decoded |
| F2 | Project, `.kpr` | `/projects` | everything except Setup: a settings block, then a whole sequence file: [below](#projects-kpr) | documented; code (partly decoded) |
| F3 | Sequence, `.kbs` | `/sequences`, `/state/session.kbs` | patterns, tracks, automation lanes: [below](#sequences-kbs) | code; measured 25 Dec 2026 (files we made were loaded) |
| F4 | MIDI Tools input | `/midi` | `.mid`/`.midi`, Ripchord `.rpc`, Scaler `.xml`, MPC `.progression`, up to 48 KB; chords are imported from them | documented |
| F5 | Automatic saves | `/settings`, `/state` | the maker says not to change them | documented |
| F6 | Expansion index, `index.kbi` | `/kbexp` | text: `KBI1`, `#Genre\|count` lines, then `genre\|file\|name\|key\|flag\|chords`; key 0 is C, flag 1 is major | decoded; inferred (the meanings) |

Names are up to 16 characters (documented). None of the binary formats has a checksum (code).

### Banks (.kmb)

| ID | Bytes | Contents | Tag |
|---|---|---|---|
| KM1 | 2 | `02`, number of pads (`0C`) | code |
| KM2 | 15 and more, once a pad | in use (1 or 0), name (12, zero-ended), kind, transposition in semitones (signed), then what the kind needs | code |
| KM3 | 12, one a pad | a further value of a pad of kind 5, otherwise zero | code |

| ID | Kind | What follows the transposition | Tag |
|---|---|---|---|
| KK0 | 0 | nothing: an unused pad | code |
| KK1 | 1 | 3 bytes: a root and a chord shape | code |
| KK2 | 2, 3 | 5 bytes: a place in the Diatonic (2) or Neo (3) grid of mod keys | code |
| KK4 | 4 | the number of notes (at most 8), then that many MIDI notes | code |
| KK5 | 5 | 24 bytes: a voicing | code |

The reader is at `0x0801F750`, the writer at `0x080784A8`. A program written from this table reads all 1,335 files of the maker's
[expansion pack](https://files.islaelectronics.com/library/plugins/1790711921633-KordBot-Expansion-20260923.zip) and writes each back the same (measured 25 Dec 2026). They use kinds 0 and 4 only.

### Sequences (.kbs)

`KBS1`, `01 02 00 00`, then chunks: type (1 byte), length (2), contents. Type 0 ends the file. Loading resets the sequencer first, so what a file leaves out has its
default (code). The reader is at `0x080747D4`, the writer at `0x08078638`.

| ID | Type | Contents | Tag |
|---|---|---|---|
| KS1 | 1 | tempo (2), current pattern | code |
| KS2 | 5 | a lane: pattern, track, lane, in use, name (12, zero-ended), CC number, channel, recorded or not, one value a step. The CC goes out on the **track's** channel, not on this one | code; measured 25 Dec 2026 |
| KS3 | 6 | a track: number, channel (0 is 1), name (12), octave shift, outputs (bits; 3 is USB and DIN), program, bank (`FF`: off), type (2: polyphonic), volume (`FF`: off). A program that is set is sent at every load | code; measured 25 Dec 2026 |
| KS4 | 9 | a lane's depth, polarity and ducking | code |
| KS5 | 13 | the mixer page's knobs E2 to E8: seven bytes, track × 16 + lane; `FF` is none | code; measured 25 Dec 2026 |
| KS6 | 15 | the mem pads | code |

A knob's current value belongs to the track and lane, not to the pattern, so changing patterns doesn't make values jump (code).

**A use for it:** a track's four lanes appear as named knobs E5 to E8, so a file with six named tracks makes the unit a CC controller of six banks with names on its
screen, on the maker's own firmware. Every knob stands at 64 after a load (measured 25 Dec 2026). [disk0rd's page](https://jtx-disk0rd.jamtronix.com/#banks) writes such files.

### Projects (.kpr)

`KPRJ`, `01 00`, a length (2), a settings block of up to 383 bytes (not decoded), then a complete `.kbs` (code).
