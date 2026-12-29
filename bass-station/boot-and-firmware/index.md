# Novation Bass Station: boot and firmware

## Firmware images

| ID | Model | Where the program is | Builds known | Tag |
|---|---|---|---|---|
| V1 | Keyboard | inside the CPU | none read | reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)) |
| V2 | Rack | a 32 KB EPROM (27C256) | v1.5 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/basssta.cpp)); code |
| V3 | Super | a 64 KB EPROM | v1.9 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/basssta.cpp)) |

Hashes are in [sources.md](https://wiki.jamtronix.com/bass-station/sources/index.md). Novation offers manuals for these models, but no firmware file was found there.

## Boot sequence

The Rack's v1.5 (code, and reported by [Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)):

| ID | Step | Tag |
|---|---|---|
| B1 | reset to `0x3580`; the chip's second CPU is stopped at once; RAM is cleared | code; reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)) |
| B2 | the settings are read from the EEPROM and the last program is loaded | documented (last program); code |
| B3 | the unit tunes itself to A = 440 Hz; master tuning is not stored | documented; reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)) |
| B4 | no key or switch is read at start-up except GATE IN, so no hidden power-on mode; there is no checksum test | reported ([Lemus](https://github.com/lemus-dev/lemus/blob/main/machines/bsrack/docs/firmware.md)) |

Power-on keys:

| ID | Model | Keys | Result | Tag |
|---|---|---|---|---|
| K1 | Super | SAVE + WRITE | puts the factory sounds back into the 150 RAM programs, **erasing what is there** | documented |
| K2 | Rack | none | v1.5 can't restore the user programs: an EEPROM that loses its contents has to be filled with an "all" dump | reported ([Lemus](https://github.com/lemus-dev/lemus/blob/main/machines/bsrack/docs/firmware.md)) |

## Firmware update

| ID | Fact | Tag |
|---|---|---|
| U1 | On the Rack and the Super an update is a new EPROM. No update message was found in the Rack's SysEx code, and no documented one exists for either | code (Rack); documented (nothing in the manuals) |
| U2 | Recovery is to put the old chip back | inferred |
| U3 | v1.5's knob scan can loop for ever if all 17 knobs move within seconds of each other. Notes, keys and AUDITION stop until power-off; stored sounds are not touched | reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)); not tried on a unit |
| U4 | Room for a patch in the Rack's v1.5: 1,486 unused bytes in the 32 KB EPROM, 700 of them in one block, more if the demo song is dropped; Lemus also finds `0x356B`–`0x3578` all `FF` | code; reported ([Lemus](https://github.com/lemus-dev/lemus/blob/main/machines/bsrack/docs/firmware.md)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | What changed between Rack versions, and which came before v1.5 |
| Q2 | The keyboard's program: no dump is known |
| Q3 | What the Super's program does beyond its manual |
