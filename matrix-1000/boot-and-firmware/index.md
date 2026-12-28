# Oberheim Matrix-1000: boot and firmware

## Firmware images

No image was read here. Oberheim never published one; the custom firmwares below are published by their authors as
EPROM images on their own pages (not linked here as files).

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | System EPROM, 32 KB (27C256) | socket U804 on the processor board; seen at 8000–FFFF | Oberheim 1.03, 1.10 (the manual's Identity Reply example), 1.11; Nordcore 1.13, 1.14; GliGli 1.16 (also a 1.23 r2 beta for a faster CPU); Tauntek 1.20, 1.21 | reported ([ugufru/oberheim-matrix-1000](https://github.com/ugufru/oberheim-matrix-1000), [GliGli](https://gliglisynth.blogspot.com/2014/11/matrix-1000-rom-only-upgrade-v116.html), [Tauntek](http://www.tauntek.com/Matrix1000Firmware.htm)); 1.10 documented |
| V2 | Patch EPROM, 64 KB (27C512) | socketed; banks 2–9, the 800 factory patches, as eight 8 KB pages of 100 records of 80 bytes | one image, the same on black and white units | reported ([ugufru/oberheim-matrix-1000](https://github.com/ugufru/oberheim-matrix-1000), [gprmusicproject/mtrx-1k](https://github.com/gprmusicproject/mtrx-1k)) |
| V3 | Expansion socket (U802) | empty; would be seen at 4000–5FFF by the schematic | none known | reported ([ugufru/oberheim-matrix-1000](https://github.com/ugufru/oberheim-matrix-1000), [untergeek](https://www.untergeek.de/2014/09/matrix-1000-brain-surgery/)) |

Every Matrix-1000 release starts at its reset vector with an instruction that clears the bank latch at 1D80; a loader
can use that to recognise a system image (reported: [MTRX-1K's ROM loader](https://github.com/gprmusicproject/mtrx-1k/blob/main/source/matrixLib/romloader.cpp)).
Vectors on 1.11: RESET 8003, IRQ 85E3 (the system tick), FIRQ 84B4 (MIDI), the rest unused (reported:
[ugufru/oberheim-matrix-1000](https://github.com/ugufru/oberheim-matrix-1000)).

### Custom firmware

| ID | Build | By | What it changes | Tag |
|---|---|---|---|---|
| W1 | 1.13, 1.14 | Nordcore | three and four bug fixes over 1.11, one of them NRPN; shipped with a byte-patch list | reported ([ugufru/oberheim-matrix-1000](https://github.com/ugufru/oberheim-matrix-1000)) |
| W2 | 1.16 | GliGli | Nordcore's fixes, an NRPN fix, faster handling of changes that rebuild the matrix (the last of a burst is applied), unison detune on CC 94 (0–127, always active) | reported ([GliGli's blog](https://gliglisynth.blogspot.com/2014/11/matrix-1000-rom-only-upgrade-v116.html)) |
| W3 | 1.23 r2 | GliGli | for a unit with an HD63C09 at twice the clock: MIDI read four times per update, then one synth update per tick; a "turbo" mode doubling envelope and LFO speed, on **+** held at power-on | reported ([GliGli's blog](https://gliglisynth.blogspot.com/2014/08/new-synth-hacking-project-faster-cpu.html)) |
| W4 | 1.20 (1.21) | Bob Grieb, Tauntek | rebuilt from a source that assembles byte-identical to Oberheim's: parameter changes patch only the part of the update stack that changed, NRPN addressing and increment/decrement fixed, values shown on the display, GliGli's detune added; nothing dropped | reported ([Tauntek](http://www.tauntek.com/Matrix1000Firmware.htm), [Tauntek code notes](http://www.tauntek.com/codeinfo.txt)) |

[altstrument](https://altstrument.org/devices/oberheim-matrix-1000/) lists Tauntek's 1.20 and two tools for the
Matrix-1000; the [awesome list](https://github.com/Lapin/awesome-music-gear-firmware) has no Oberheim heading
(both searched 28 Dec 2026).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | The version is shown on switching on (an early unit shows 1.03) | reported ([untergeek](https://www.untergeek.de/howto/oberheim-matrix-1000/)) |
| B2 | Reset at 8003 clears the bank latch, mutes the voices through 1D00, writes mid-scale to the six DAC channels, programs the four DCO timer chips as square-wave dividers and the system tick timer at 1600, builds six 300-byte voice blocks at 6000, initialises the ACIA (control 95) and loads the power-on patch, then releases the mute | reported ([ugufru, boot](https://github.com/ugufru/oberheim-matrix-1000/blob/main/docs/firmware/boot-init.md)) |
| B3 | During init the next step's address is kept at 7FFD, so a hung boot shows where it stopped | reported ([ugufru, boot](https://github.com/ugufru/oberheim-matrix-1000/blob/main/docs/firmware/boot-init.md)) |
| B4 | The calibration program reads a comparator on the voice output through the ACIA's CTS input; units shipped with 1.03 lack that connection (ECO 1207) and do not run later firmware until it is added | reported ([Tauntek](http://www.tauntek.com/Matrix1000Firmware.htm)) |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **ENTER** held at power-on | reinitialises the globals: patch 000 shown with a test tone until a patch is chosen, channel 1 omni on, poly, fine tune 0, units off, unison and transpose off, echo off, volume on CC 7, pedal 1 on CC 4, memory protect off. Patches are kept | settings, not patches | documented ([owner's manual](https://medias.audiofanzine.com/files/oberheim-matrix-1000-om-2nd-edition-uk-ocr-472950.pdf)) |
| K2 | the key read at 1801 bit 2 (ENTER, by [gligli/m1k-emu](https://github.com/gligli/m1k-emu)'s key map) | arms the default reset: globals to defaults and the built-in init patch at B11D loaded | settings | reported ([ugufru, autotune and self-test](https://github.com/ugufru/oberheim-matrix-1000/blob/main/docs/firmware/autotune-selftest.md)); the key inferred |
| K3 | keys read as 1801 bit 1 with 1800 = 24: by the same key map 9 with 2 and 5 | gates a calibration wait loop at boot | not known | reported ([ugufru, boot](https://github.com/ugufru/oberheim-matrix-1000/blob/main/docs/firmware/boot-init.md)); the keys inferred, untried |
| K4 | **+** held at power-on, GliGli's 1.23 r2 only | turbo: envelopes and LFOs twice as fast | no | reported ([GliGli](https://gliglisynth.blogspot.com/2014/08/new-synth-hacking-project-faster-cpu.html)) |

### Test mode

Extended Function 7 (display `tst`), then ENTER: + and − choose a test, ENTER runs it (documented: [owner's manual](https://medias.audiofanzine.com/files/oberheim-matrix-1000-om-2nd-edition-uk-ocr-472950.pdf)).

| ID | Test | What it does | Tag |
|---|---|---|---|
| T1 | 0 | auto-calibration of oscillators, filters and VCAs; shows `CAL` for several seconds | documented |
| T2 | 1 | voice display: shows the highest gated voice, until test 1 is entered again or the power is cycled | documented |
| T3 | 2 | DAC zero: a service adjustment of VR701 at the DACOUT test point; any key ends it | documented |
| T4 | voice self-test | messages BAD OSC, BAD VCF, BAD RES, BAD WAVE at B1C4 name a failing stage; the driver is not traced | reported ([ugufru, autotune and self-test](https://github.com/ugufru/oberheim-matrix-1000/blob/main/docs/firmware/autotune-selftest.md)) |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | No loader: the system EPROM is reprogrammed or replaced; the CPU itself is soldered, the EPROMs, timer chips and CEM3396s are socketed | reported ([ugufru](https://github.com/ugufru/oberheim-matrix-1000), [untergeek](https://www.untergeek.de/2014/09/matrix-1000-brain-surgery/)) |
| U2 | A custom build is burned to a 27C256 and fitted in U804 in place of the system EPROM; keeping the old chip undoes it | reported ([GliGli](https://gliglisynth.blogspot.com/2014/11/matrix-1000-rom-only-upgrade-v116.html), [Tauntek](http://www.tauntek.com/Matrix1000Firmware.htm)) |
| U3 | Back up RAM patches 000–199 by Data Dump first; the RAM battery is a soldered CR2032 | documented (dump); reported ([ugufru](https://github.com/ugufru/oberheim-matrix-1000)) |
| U4 | A faster CPU (HD63C09) needs a socket and clock changes, and the firmware adapted to it | reported ([GliGli](https://gliglisynth.blogspot.com/2014/08/new-synth-hacking-project-faster-cpu.html), [untergeek](https://www.untergeek.de/2014/09/matrix-1000-brain-surgery/)) |
| U5 | Development without burning chips: GliGli replaced the system EPROM with RAM loaded by a microcontroller; Tauntek ran a Verilog simulation of the board | reported ([GliGli](https://gliglisynth.blogspot.com/2014/08/new-synth-hacking-project-faster-cpu.html), [Tauntek](http://www.tauntek.com/Matrix1000Firmware.htm)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | Which keys K3 really are, and what the calibration wait loop does |
| Q2 | Whether 1.03 and 1.11 differ in anything besides the calibration input |
| Q3 | The full list of changes in Nordcore 1.13 and 1.14; and whether 1.13 is Nordcore's or Oberheim's: [Stereoping](https://cdn.shopify.com/s/files/1/0024/2352/1341/files/Stereoping_1016R_Manual_Addendum_Oberheim_Matrix.pdf) calls 1.13 the last original OS |
