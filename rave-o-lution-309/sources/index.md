# Quasimidi Rave-O-Lution 309: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Rave-O-Lution 309 Bedienungs-Anleitung (German owner's manual) | © 1997; scanned and retyped by an owner, 16 Sep 2001, without the safety, SysEx and warranty pages; 28 pages | [Vintage Synth Explorer](https://www.vintagesynth.com/sites/default/files/2017-05/309Man.pdf) | everything tagged documented: channels, controllers, chart, dumps, System pages, power-on reset, key tricks, specifications |

Facts are paraphrased from it, not quoted. No English manual, no expansion manuals, no SysEx specification and no
service manual were found; Quasimidi's own download (linked from the [Cycling '74 thread](https://cycling74.com/forums/raveolution-309-sysex))
and its later service site are offline.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | OS 2.0E, the OS chip | 524,288 bytes | `fcefce2beebd40dcd52711f29e38ca8555d0591fd66edb9a54f99cdc4a6af529` | a public collection of EPROM images on the Internet Archive; its CRC32 and SHA-1 match [MAME](https://github.com/mamedev/mame/blob/master/src/mame/skeleton/qmsirius.cpp)'s `qmrave` set |

## Tools

| ID | Tool | What it does |
|---|---|---|
| L1 | [MAME qmsirius.cpp](https://github.com/mamedev/mame/blob/master/src/mame/skeleton/qmsirius.cpp) | a skeleton driver (set `qmrave`, added in MAME 0.263): CPU and LCD only, no sound, not working |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [Sound On Sound: Rave-O-Lution 309, May 1997](https://www.soundonsound.com/reviews/quasimidi-rave-o-lution-309) | review when new: sections, sequencer, MIDI, first OS limits |
| A2 | [Sound On Sound: Rave-O-Lution 309 Upgrades, December 1997](https://www.soundonsound.com/node/4922609) | OS 2.0, the three expansions, how they are fitted, prices |
| A3 | [MAME qmsirius.cpp](https://github.com/mamedev/mame/blob/master/src/mame/skeleton/qmsirius.cpp) | CPU, LCD, the 2.0E build's checksums |
| A4 | [Cycling '74 forum: Raveolution 309 Sysex](https://cycling74.com/forums/raveolution-309-sysex) | a per-parameter SysEx message for the kick level |
| A5 | [MATRIXSYNTH: resources via Loscha, 2012](https://www.matrixsynth.com/2012/06/quasimidi-rave-o-lution-resources-via.html) | display plug trap, factory reset content, the service site of the time |
| A6 | [MATRIXSYNTH: 2025 sale listing](https://www.matrixsynth.com/2025/06/quasimidi-raveolution309.html) | a unit on OS 3.00a with all expansions and rack ears |
| A7 | [MATRIXSYNTH: 2012 listing with rack ears](https://www.matrixsynth.com/2012/12/quasimidi-rave-o-lution-309-yamaha-rm1x.html) and [Audiofanzine forum, 2003](https://fr.audiofanzine.com/groove-machine/quasimidi/Rave-O-Lution-309/forums/t.39892,ou-trouver-des-rack-ears-ou-un-equivalent.html) | the rack ears as a sought-after accessory |
| A8 | [Wikipedia: Quasimidi Rave-O-Lution 309](https://en.wikipedia.org/wiki/Quasimidi_Rave-O-Lution_309) | release year, users |
| A9 | [Vintage Synth Explorer](https://www.vintagesynth.com/quasimidi/rave-o-lution-309) | overview; hosts the manual |
| A10 | [sequencer.de synth database](https://www.sequencer.de/syns/quasimidi/RaveOlution309.html) | the black version of 1997 |
| A11 | [MAME qmquasar.cpp](https://github.com/mamedev/mame/blob/master/src/mame/skeleton/qmquasar.cpp) | the related Quasar and TechnoX modules, 8052-class |
