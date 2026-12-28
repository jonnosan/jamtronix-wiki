# Roland JP-8080: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Program | one 512 KB image (JP-8000) or 1 MB image (JP-8080) at address 0 of the H8/3002; the chip type is not stated in the sources; the JP-8000's is rewritable, since Roland updates it over MIDI | JP-8000: 1.05 the last; JP-8080: 1.04 the newest named | sizes reported ([Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/ronaldo/je8086/jeLib)); 1.05 documented ([Roland](https://www.roland.com/us/support/by_product/jp-8000/updates_drivers/)); 1.04 reported ([jp8080-plugin](https://github.com/williamhayesyoung/jp8080-plugin)); rewritable inferred |
| V2 | Factory sounds | inside the program image: the patches, then the performances (JP-8000); the JP-8080 keeps its performances apart | | reported ([Gearmulator](https://github.com/dsp56300/gearmulator/blob/main/source/ronaldo/je8086/jeLib/rom.cpp)) |
| V3 | ESP programs | loaded by the H8 into the ESPs' host windows; where in the image they sit is not published | | inferred |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | The H8/3002 runs from address 0; the battery SRAM keeps user data across power-off | reported ([Gearmulator](https://github.com/dsp56300/gearmulator/blob/main/source/ronaldo/je8086/jeLib/je8086.h)); battery documented |
| B2 | With blank SRAM the unit reports damaged memory and makes no sound until a factory reset is run | reported ([jp8080-plugin](https://github.com/williamhayesyoung/jp8080-plugin)) |
| B3 | Power Up Mode chooses whether it starts on performance U-11 or the last one used | documented |

### Power-on keys

None documented or reported. The demo songs are SHIFT + EXIT, not a power-on key (documented).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | JP-8000: Roland's operating system 1.05 is a standard MIDI file of SysEx, played from a sequencer (or Roland's SMF update application on a PC) into MIDI In; the readme with it gives the steps | documented ([Roland](https://www.roland.com/us/support/by_product/jp-8000/updates_drivers/)) |
| U2 | JP-8080: Roland's support pages list no update; no update route is documented | documented (none listed) |
| U3 | Back up the user area with a bulk dump (ALL) or to a SmartMedia card before any update or reset | documented (the dump and card) |

## Open questions

| ID | Question |
|---|---|
| Q1 | The program chip on each model, socketed or not |
| Q2 | The JP-8000 update's packet format and whether the JP-8080 has the same loader |
| Q3 | Whether a JP-8080 test mode exists |
