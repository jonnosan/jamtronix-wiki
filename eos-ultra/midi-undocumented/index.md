# E-mu EOS Ultra series: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for this device describes.

## Summary

The remote front panel (E-mu product `7F`, "PEPtalk") is the main undocumented surface, and most of what is public about it was
first found on Ultras. The receive handler was read in full on the Classic's EOS 4.62 ([e6400](https://wiki.jamtronix.com/e6400/midi-undocumented/index.md));
here are the Ultra reports, and the bugs in 4.70 that others have measured.

## Messages

### Remote front panel

| ID | Message | Function | Tag |
|---|---|---|---|
| R1 | `F0 18 7F dd …` session open (`10`) and its reply, close, key press and release | captured between an Ultra and E-mu's Windows "E-remote" program | reported ([midimachines, 2016](https://midimachines.wordpress.com/2016/04/30/arduino-midi-and-sampler-ultra-series/)) |
| R2 | keys, wheel, full and delta screen reads (240 × 64, seven bits a byte) | a terminal front panel, worked out on an E4XT Ultra with 4.70 | reported ([lentferj/eosed](https://github.com/lentferj/eosed)) |
| R3 | keys, wheel, full and delta screen reads | a macOS front-panel app, with notes from an E5000 | reported ([chrispurusha/EmuUtility](https://github.com/chrispurusha/EmuUtility)) |
| R4 | keys, wheel, LEDs, full and run-length-coded screen reads | a browser front panel | reported ([emu.tools e-remote](https://www.emu.tools/#/e-remote)) |
| R5 | the same family also carries remote note on and off, dumps and an LCD screen dump (`50`) | from the 4.70 code, handler at `0x348E8` | reported ([rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta/blob/main/notes/eos_sysex.md)) |

### Behaviour of EOS 4.70

| ID | Item | What is reported | Tag |
|---|---|---|---|
| B1 | Pan | voice pan, Multimode pan and controller 10 reach hard left or right at half their range; the centre is about 0.24 dB to the right | reported ([rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta)) |
| B2 | MIDI clock | with an external clock the tempo-related sources can run at double speed, and stop when the clock stops | reported ([rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta)) |
| B3 | RFX-32 pan | with the RFX-32 card, a note may start at the pan of an earlier note on the same channel (old owner reports, under test) | reported ([rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta)) |
| B4 | Editor parameters | 271 parameter records in the 4.70 table; values 14-bit, negative from `0x2000`; voice parameters act on the voice selected on the panel | reported ([rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta/blob/main/notes/eos_sysex.md)) |

## How it was found

Not by reading firmware here: from the projects linked in each row. The Classic receive code that the e6400 folder read is the
fullest account of the same protocol; the Ultra's own handler has not been compared with it.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the Ultra's remote-panel handler has commands the Classic's lacks (for the RFX or effects pages) |
| Q2 | The identity member codes of the E5000 Ultra, E-Synth Ultra and E4 Platinum, which Draft #30 doesn't list |
| Q3 | Whether the remote panel also works over SCSI (SMDI) on an Ultra, as it does on the Classic |
