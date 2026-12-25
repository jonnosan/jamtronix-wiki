# Ibanez HD1000: hardware

Chip markings are read from photos of one opened unit [measured 24 Dec 2026]. Nothing was traced or probed and no schematic was
found, so what each part does is from the owner's manual's circuit description, or inferred.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | INPUT | in | 1/4" TS | mono unbalanced | Mic, instrument or line; 500 kΩ line, 5 kΩ mic |
| IO2 | FEEDBACK LOOP SEND | out | 1/4" TS | mono unbalanced | 1 kΩ, max +6 dBm |
| IO3 | FEEDBACK LOOP RECEIVE | in | 1/4" TS | mono unbalanced | 5 kΩ; normalled to SEND |
| IO4 | OUTPUT DRY | out | 1/4" TS | mono unbalanced | 1 kΩ, max +12 dBm |
| IO5 | OUTPUT MIX | out | 1/4" TS | mono unbalanced | 1 kΩ, max +6 dBm |
| IO6 | FOOTSWITCH | in | 1/4" TS | footswitch (momentary) | Bypass/effect |
| IO7 | AC cord | in | captive mains lead | mains power | 120 V or 220–240 V versions |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | CPU | NEC **µPD7502**: a 4-bit CMOS microcontroller with an LCD driver, 2 KB of mask ROM and 128 × 4 bits of RAM | measured 24 Dec 2026 (the marking); reported ([NEC 1987 data book](https://ftp.mirrorservice.org/sites/www.bitsavers.org/components/nec/_dataBooks/1987_Microcomputer_Products_Vol_1.pdf), p. 3-59) |
| H2 | Signal processing | a custom chip, most likely the NEC **µPD65010** gate array (1,300 gates) | measured 24 Dec 2026 (the marking); reported (gate count: [NEC 1988 selection guide](https://ftp.mirrorservice.org/sites/www.bitsavers.org/components/nec/_dataBooks/1988_NEC_Product_Selection_Guide.pdf)); inferred (its job) |
| H3 | Delay memory | two 2K × 8 static RAMs, 4 KB in all. The manual gives them as 4K each. They are used one after the other for delay and side by side for pitch shift | measured 24 Dec 2026 (the chips); documented (how they are used) |
| H4 | Sampling | 8-bit linear, with 2:1 companding; 16 kHz for pitch shift and the ×1 delay range, 8 kHz for ×2, 4 kHz for ×4 | documented |
| H5 | Pitch shift | up to 13 semitones up or down. Segments of 15 to 60 ms are read out faster or slower from two memory lines, with a fade from one to the other | documented |
| H6 | Delay | 0–126, 0–252 or 0–504 ms, in 64 steps | documented |
| H7 | Display | an LCD with mode, delay time or shift in cents, and a 5-block input meter | documented |
| H8 | Audio | mono input; DRY and MIX outputs; a send and receive inside the feedback path; a footswitch jack for bypass | documented |
| H9 | Supply | +5 V digital, ±8 V analogue | documented |
| H10 | MIDI | none | documented (none in the manual's controls or specifications) |

## Chips

All soldered. A reference in brackets is only partly legible. A few parts are under a ribbon cable, so the list may miss some.

| ID | Ref | Marking | Role | Tag |
|---|---|---|---|---|
| C1 | IC127 | NEC `D7502G 107` | CPU, in a 64-pin flat pack set into a cut-out in the board. `107` is probably the mask-ROM code | measured 24 Dec 2026; inferred (what `107` is) |
| C2 | IC126 | NEC `D65010G016` | gate array, 64 staggered pins. `016` is probably the customer's design number | measured 24 Dec 2026; inferred (the number) |
| C3 | IC124, IC125 | Toshiba `TMM2016P` | delay memory, 2K × 8 static RAM each | measured 24 Dec 2026 |
| C4 | IC117, IC118, and a third under the ribbon | `DAC0800` on the board; bodies blurred, best read as `ADDAC08EN` | 8-bit D/A converters. Probably one for each memory line and one inside the A/D | measured 24 Dec 2026; inferred (roles) |
| C5 | IC110 | Hitachi, probably `HD14559BP`; last digit unclear | successive-approximation register, for the A/D | measured 24 Dec 2026; inferred (the part and role) |
| C6 | IC109 | National `LM311N` | comparator, probably the A/D's | measured 24 Dec 2026; inferred (role) |
| C7 | IC115, IC116, and a third under the ribbon | TI `SN74LS374N`; the third from the board print only | 8-bit latches | measured 24 Dec 2026 |
| C8 | IC104 and one more by the input | `NE571N` | companders | measured 24 Dec 2026 |
| C9 | IC129 | Hitachi `HD14046BP` | phase-locked loop / VCO | measured 24 Dec 2026 |
| C10 | not read | National `LM555CN` | timer | measured 24 Dec 2026 |
| C11 | IC103, IC113; IC122, IC123 | Toshiba `TC4066BP`; `TC4016BP` | analogue switches | measured 24 Dec 2026 |
| C12 | IC108, (IC119), and one by IC105 | TI `TL082CP` | dual op-amps | measured 24 Dec 2026 |
| C13 | IC105, IC120, IC121, and two by the input | JRC `4558DD` | dual op-amps | measured 24 Dec 2026 |
| C14 | IC128 and one more by the input | NEC `µPC451C` | quad op-amps | measured 24 Dec 2026 |
| C15 | IC131, IC132 | `7808` and `79..` on the board; bodies not readable | the ±8 V regulators | measured 24 Dec 2026 (the board print); inferred |

The latest date codes read are early 1984.

## Memory map

None. The CPU's program and data memory are on the chip, and its program has not been read. The two delay RAMs are most likely driven by
the gate array rather than addressed by the CPU [inferred].

## Sources

The owner's manual's circuit description and specifications, NEC's data books, and photos of one unit. No service manual was held. Details in
[sources.md](https://wiki.jamtronix.com/hd1000/sources/index.md).
