# ISLA KordBot: file and filesystem formats

What user data the device stores. The firmware image is in [boot-and-firmware.md](https://wiki.jamtronix.com/kordbot/boot-and-firmware/index.md).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Internal memory | the current state (play mode, settings, pads, arpeggiator, sequencer), saved automatically | the unit only | documented |
| M2 | SD card (FAT, readable on a computer) | banks, projects, sequences, MIDI files, the automatic saves | the unit's file pages; Setup > SD Card > USB Mass Storage shows it to a computer | documented |

## Formats

| ID | Item | Folder | What is known | Tag |
|---|---|---|---|---|
| F1 | Bank | `/banks` | 12 mem-pad chords; 700+ factory banks in 19 genres, and 1,300+ more in a free expansion (`/kbexp`); loadable in any key | documented (contents); not decoded |
| F2 | Project | `/projects` | everything except Setup | documented; not decoded |
| F3 | Sequence | `/sequences` | the sequencer's patterns and song | documented; not decoded |
| F4 | MIDI Tools input | `/midi` | `.mid`/`.midi`, Ripchord `.rpc`, Scaler `.xml`, MPC `.progression`, up to 48 KB; chords are imported from them | documented |
| F5 | Automatic saves | `/settings`, `/state` | the maker says not to change them | documented |

Names are up to 16 characters (documented). No layout has been decoded.
