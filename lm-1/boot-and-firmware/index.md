# Linn LM-1: boot and firmware

## Firmware images

| ID | Version | Goes with | Tag |
|---|---|---|---|
| V1 | 1.1 | LM-1 version 1 | documented |
| V2 | 2.1 | version 2 | documented |
| V3 | 3.1 | version 3 | documented |

Three 2716 EPROMs, 6,144 bytes in all. Only 3.1 was found; its hash is in [sources.md](https://wiki.jamtronix.com/lm-1/sources/index.md). The program is sold as a part, and the
three versions follow the three boards (documented).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | a power-fail circuit holds the Z80 in reset and locks the RAM until the supply is up: on at about 100 V AC, off at about 90 | documented |
| B2 | v3.1 sets its stack to `0xA07C`, then calls its set-up code | code |
| B3 | pattern 00 is shown; chain 1 and 1/16 auto-correct are selected | documented |

No key held at power-on is documented. The service test is reached from the panel:

| ID | Keys | Result | Tag |
|---|---|---|---|
| K1 | CHAIN ON-OFF, then hold RECORD and press LAST ENTRY | **memory test**: the display blinks the number of a bad RAM chip (1–16), or stays still if all are good. What it does to stored patterns is not stated | documented (service manual) |

## Firmware update

New EPROMs; there is no other way in (documented). Drum sounds are changed the same way: the maker sold replacement chips and would make
them from an owner's tape. All but the hi-hat can be changed (documented).

## Open questions

| ID | Question |
|---|---|
| Q1 | Versions 1.1 and 2.1: no dump was found |
| Q2 | Whether 3.1 runs on version 2 boards |
