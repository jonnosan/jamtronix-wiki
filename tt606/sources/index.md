# TT-606: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| W1 | Cyclone Analogic, *TT-606 / TT-78 manual* | RezOSDrum v1.0 | Cyclone Analogic | the documented MIDI implementation, the hardware |

## Firmware builds read

None. Cyclone Studio 2.0 (the Mac app) was run and its MIDI traffic logged, and its update code was read.

## Tools

| ID | Tool | Use |
|---|---|---|
| T1 | A logging MIDI relay (our own Python) | capturing Cyclone Studio's backup and restore sessions |
| T2 | Our own Python | the reimplemented backup, restore, pattern and track codecs; every "measured" row |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| Y1 | [baskooiker/rezosdrum-tools](https://github.com/baskooiker/rezosdrum-tools) (MIT) | the first decoding of the backup format: the 6-bit packing, packet layout and the pattern step bit map |
| Y2 | [TuesdayNightMachines/Axoloti TT-606_Controller](https://github.com/TuesdayNightMachines/Axoloti/tree/master/TT-606_Controller) | a 2019 Axoloti patch that drives the TT-606's MIDI-controllable settings (flam, auto fill, shuffle, tone, cymbal and hi-hat choice) from an Akai Midimix |
