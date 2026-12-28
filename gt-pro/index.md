# Boss GT-Pro

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Boss (Roland) |
| I2 | Model(s) covered | the GT-PRO 2U rack guitar effects processor. Its floor relative, the [GT-8](https://static.roland.com/assets/media/pdf/GT-8_OM.pdf), shares its twin COSM preamp design by Boss's account and is not covered |
| I3 | Firmware studied | none read. The identity reply gives a software revision of `00 00 00 00` in Boss's document; no version number is published |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 2005 (documented: owner's manual of March 2005, MIDI implementation 1.00 dated 1 Apr 2005) |
| I8 | Latest official firmware | not found: Boss's support page lists only the editor and USB drivers for the GT-PRO, no system program (documented, [boss.info](https://www.boss.info/us/support/by_product/gt-pro/)) |
| I9 | Program storage | not known; no service notes were found, and Boss names no chip |
| I10 | Update path | none published: Boss's support page has no system program for it (documented); a hidden route is not known ([U1](https://wiki.jamtronix.com/gt-pro/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | not known: the CPU and DSP are not identified; for the data side, Boss's address map and the [FxFloorBoard](https://sourceforge.net/projects/fxfloorboard/) editor (reported) |
| I12 | Hazards | Factory Reset is a power-on key pair that asks for a range first (documented); DT1 messages are taken at any time and write live parameters ([K1](https://wiki.jamtronix.com/gt-pro/boot-and-firmware/index.md#K1)) |
| I13 | How a custom build gets in | not known: no update route, image or chip is documented |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete: Boss's MIDI implementation 1.00 (42 pages): program change maps, CCs, clock, MMC, identity reply, RQ1 and DT1 with the full address map | [midi-documented.md](https://wiki.jamtronix.com/gt-pro/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found; the address map's gaps and reserved bytes are untried | [midi-undocumented.md](https://wiki.jamtronix.com/gt-pro/midi-undocumented/index.md) |
| S3 | Hardware and memory map | connectors and figures from the manual; no chip known | [hardware.md](https://wiki.jamtronix.com/gt-pro/hardware/index.md) |
| S4 | Boot and firmware update | the factory reset keys; no update route | [boot-and-firmware.md](https://wiki.jamtronix.com/gt-pro/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | patch, Quick FX and system records from the address map | [file-formats.md](https://wiki.jamtronix.com/gt-pro/file-formats/index.md) |
| S6 | Menu map | the modes and their buttons, from the owner's manual; no script can press keys, but every parameter has an address | [menu-map.md](https://wiki.jamtronix.com/gt-pro/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Every parameter has a SysEx address**: Roland DT1 and RQ1 with model ID `00 00 0B`, device ID 00–1F, 4-byte addresses: tuner `00`, output select and global `01 00`, system `01 02`, MIDI `01 04 20`, program map `01 04 30`, meter `01 05`, system preamp `01 10`, manual pedal `02`, user scales, phrases and custom types `03`, Quick FX `04`/`05`, user patches `08`–`09`, preset patches `0A`–`0B`, temporary patch `0C` (bulk) and `0D` (one parameter) | documented ([MIDI implementation](https://static.roland.com/assets/media/pdf/GT-PRO_MI.pdf)) |
| F2 | **Identity reply** `F0 7E dev 06 02 41 0B 02 00 00 00 00 00 00 F7`: family `0B 02`, member `00 00`, software revision zeros | documented |
| F3 | **USB carries audio and MIDI**: the computer can edit the GT-PRO and record or re-amp through it; a special driver and an OS-standard driver mode | documented |
| F4 | **Factory Reset**: PREAMP/SPEAKER On/Off and TYPE VARIATION held at power-on open a range screen (system, Quick settings, patches); EXIT cancels | documented ([owner's manual](https://static.roland.com/assets/media/pdf/GT-PRO_OM.pdf)) |
| F5 | Four program change maps, chosen by bank select 0–3, send any of 400 patches; the GT-PRO sends MMC Play and Stop and MIDI Start and Stop | documented |
| F6 | No firmware update was ever published for the GT-PRO | documented (Boss's support page) |

## Sources

[sources.md](https://wiki.jamtronix.com/gt-pro/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
