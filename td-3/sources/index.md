# Behringer TD-3: sources

## Documents

| ID | Title | Version and date | Where from | Used for |
|---|---|---|---|---|
| D1 | TD-3 Quick Start Guide | V5.0, 2024 | Behringer's TD-3 product pages (e.g. the TD-3-RD page) | the documented MIDI table, controls, sync settings |
| D2 | TD-3 firmware 1.2.6 release note | March 2020 | [Music Tribe's bucket](https://s3.amazonaws.com/cdn.mymcloud.xyz/behringer/td-3/td-3/1.2.6/BEHRINGER+TD-3+FW+release+note.pdf) | the 1.2.6 change (a MIDI same-pitch slide fix) |
| D3 | "TD-3 mods" guide | v1.999, 2020 | [maffez.com](https://maffez.com/wp-content/uploads/2020/04/TD3MODS_VERSION1_999.pdf) | the processor part number, the PWM pitch CV |

## Firmware builds read

Both are the maker's own files, from Music Tribe's public download bucket. Images are never in this repo.

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | 1.3.7 (12 Mar 2021) `.syx` | 94,076 bytes | `07a742e39c2e9eff93e33d122dc9ac732ecbd29ffc02d51dc416e9b3d5212ef3` | [the maker's file](https://s3.amazonaws.com/cdn.mymcloud.xyz/behringer/td-3/td-3/1.3.7/INNO%20SOFT1%20CN1_Firmware_P0DTD%28TD-3%29%20MCU%20V1.3.7_2021-03-10_Rev.1.syx) |
| B2 | 1.3.7 decoded application (45,764 bytes at 0x08002800) | 45,764 bytes | `c9c90f7131f3490afc15ff18f021a07d7d27579d5434507fd10930f0e687c1cf` | decoded from B1 as described in [boot-and-firmware.md](https://wiki.jamtronix.com/td-3/boot-and-firmware/index.md) |
| B3 | 1.2.6 (12 Mar 2020) `.syx` | 93,438 bytes | `73b15180bcb16a81e2b561fde0d26bf20a869d494894bc86631914bbcd2275d9` | [the maker's file](https://s3.amazonaws.com/cdn.mymcloud.xyz/behringer/td-3/td-3/1.2.6/BEHRINGER%20TD-3%20V1.2.6.syx) |
| B4 | 1.2.6 decoded application | 45,452 bytes | `45232a41c0cc3647a8caece837441874988548c3267d71ab00f0634a40973cd1` | decoded from B3 |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | Ghidra 12.2, its built-in ARM (Cortex) processor module | disassembly and decompilation of the decoded applications |
| T2 | A short Python decoder (the packing in [boot-and-firmware.md](https://wiki.jamtronix.com/td-3/boot-and-firmware/index.md)) | the `.syx` to the flat image |
| T3 | python-rtmidi on macOS, the unit on USB and through a USB MIDI interface on DIN | the measurements |

## Prior art

| ID | Project | What it has |
|---|---|---|
| P1 | [303patterns.com, "TD-3 MIDI"](https://303patterns.com/td3-midi.html) | the first public write-up of the TD-3's SysEx: identity, version, settings, pattern format, test mode, the loader command. Marked by its author as possibly incomplete |
| P2 | [utajum/SynthHUB](https://github.com/utajum/SynthHUB) | a Music Tribe SysEx codec recovered from SynthTribe for many models, including the TD-3's settings table, the Poly Chain messages and the firmware listing |
| P3 | [subatomicglue/behringer-td3-editor](https://github.com/subatomicglue/behringer-td3-editor) | a pattern editor; the protocol in `app/td3.js` |
| P4 | [philoop1/td3-Live-Editor](https://github.com/philoop1/td3-Live-Editor) | a live pattern editor with tests built from real dumps; notes on per-note pattern lists and the sent velocities |
| P5 | [echolevel/Acid-Injector](https://github.com/echolevel/Acid-Injector) | writes TD-3 `.syx` and SynthTribe `.seq` pattern files |
| P6 | [beholder-d/td3-pattern](https://github.com/beholder-d/td3-pattern), [james-see/synthtribe2midi](https://github.com/james-see/synthtribe2midi) | pattern converters |
| P7 | [rv0.be, "TD-3 bugs and thoughts"](https://rv0.be/articles/td3-bugs-thoughts/) | firmware-version behaviour, the 1.2.6 slide fix |
