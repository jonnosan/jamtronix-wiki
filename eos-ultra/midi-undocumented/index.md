# E-mu EOS Ultra series: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for this device describes.

## Summary

The remote front panel (E-mu product `7F`, "PEPtalk") is the main undocumented surface, and most of what is public about it was
first found on Ultras. The receive handler was read in full on the Classic's EOS 4.62 ([e6400](https://wiki.jamtronix.com/e6400/midi-undocumented/index.md));
here are the Ultra reports, where [rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta/blob/main/notes/eos_sysex.md)
places the 4.70 handlers, and the bugs in 4.70 that others have measured. Together, the screen dump and the key and note inject are
a whole remote panel on stock 4.70 (reported); the Classic code has the same pair (code, [e6400](https://wiki.jamtronix.com/e6400/midi-undocumented/index.md#X1)).

## Messages

### Remote front panel

| ID | Message | Function | Tag |
|---|---|---|---|
| R1 | `F0 18 7F dd …` session open (`10`) and its reply, close, key press and release | captured between an Ultra and E-mu's Windows "E-remote" program | reported ([midimachines, 2016](https://midimachines.wordpress.com/2016/04/30/arduino-midi-and-sampler-ultra-series/)) |
| R2 | keys, wheel, full and delta screen reads (240 × 64, seven bits a byte) | a terminal front panel, worked out on an E4XT Ultra with 4.70 | reported ([lentferj/eosed](https://github.com/lentferj/eosed)) |
| R3 | keys, wheel, full and delta screen reads | a macOS front-panel app, with notes from an E5000 | reported ([chrispurusha/EmuUtility](https://github.com/chrispurusha/EmuUtility)) |
| R4 | keys, wheel, LEDs, full and run-length-coded screen reads | a browser front panel | reported ([emu.tools e-remote](https://www.emu.tools/#/e-remote)) |
| R5 | the same family also carries remote note on and off (`01`, `00`), codes `10` and `14`, and an LCD screen dump (`50`) | from the 4.70 code, handler at `0x348E8` | reported ([rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta/blob/main/notes/eos_sysex.md)) |
| R6 | how the Classic's 4.62 code reads the same codes: `00`/`01` note off and on, `10` opens a session (`10` and `14` are the only codes taken before one), `51` asks for the screen and the reply carries `50`, `52` a compressed screen, `40` a key, `41` the wheel | not compared with the 4.70 handler here | code (Classic, [e6400](https://wiki.jamtronix.com/e6400/midi-undocumented/index.md#X1)) |

### The editor SysEx inside 4.70

The editor protocol itself is documented ([midi-documented.md](https://wiki.jamtronix.com/eos-ultra/midi-documented/index.md)); these are where 4.70 handles it.

All rows: reported ([rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta/blob/main/notes/eos_sysex.md)), unless a row says otherwise.

| ID | Item | What is reported |
|---|---|---|
| E1 | Dispatcher | the editor key `55` is registered at `0x53372`; the dispatcher at `0x5870C` takes commands `00`–`74` |
| E2 | Parameter table | `0x63E58`: 271 records of 8 bytes, a 16-bit group ID then a descriptor pointer; the descriptor has the minimum at +6, the maximum at +10, a getter at +`1A` and a setter at +`1E` |
| E3 | Read a parameter | `F0 18 21 dd 55 02 n (idL idH)×n F7`, E-mu's Parameter Value Request (documented: Draft #30, as in [e6400](https://wiki.jamtronix.com/e6400/midi-documented/index.md#E2)) |
| E4 | Set a parameter | `F0 18 21 dd 55 01 02 idL idH vL vH 7F F7`, E-mu's Parameter Value Edit (documented: Draft #30, as in [e6400](https://wiki.jamtronix.com/e6400/midi-documented/index.md#E1)); values 14-bit, negative from `0x2000` |
| E5 | Parameter IDs | 82 filter type (a menu index, 0 = 2-pole low-pass), 83 filter frequency, 84 Q, 70–81 amplifier envelope, 93–104 filter envelope, 105–114 LFOs 1 and 2, cords from 129 in threes, 183–270 globals |
| E6 | Filter names | the filter menu's names (Phaser 1 and 2, Bat-Phaser, Flanger Lite, Flange 1–3, the Morph types) are in the 4.70 image (code: strings) |

### Behaviour of EOS 4.70

| ID | Item | What is reported | Tag |
|---|---|---|---|
| B1 | Pan | voice pan, Multimode pan and controller 10 reach hard left or right at half their range; the centre is about 0.24 dB to the right | reported ([rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta)) |
| B2 | MIDI clock | with an external clock the tempo-related sources can run at double speed, and stop when the clock stops | reported ([rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta)) |
| B3 | RFX-32 pan | with the RFX-32 card, a note may start at the pan of an earlier note on the same channel (old owner reports, under test) | reported ([rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta)) |
| B4 | Editor parameters | 271 parameter records in the 4.70 table; values 14-bit, negative from `0x2000`; voice parameters act on the voice selected on the panel | reported ([rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta/blob/main/notes/eos_sysex.md)) |

## How it was found

From the projects linked in each row; the 4.70 handler addresses are [rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta/blob/main/notes/eos_sysex.md)'s,
read from the code and tried on an E4 there. Here the 4.70 image ([R1](https://wiki.jamtronix.com/eos-ultra/sources/index.md#R1)) was unpacked and its header, reset code
and strings checked; the handlers were not re-read. The Classic receive code that the e6400 folder read is the fullest account of
the same protocol; the Ultra's own handler has not been compared with it.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the Ultra's remote-panel handler has commands the Classic's lacks (for the RFX or effects pages) |
| Q2 | The identity member codes of the E5000 Ultra, E-Synth Ultra and E4 Platinum, which Draft #30 doesn't list |
| Q3 | Whether the remote panel also works over SCSI (SMDI) on an Ultra, as it does on the Classic |
| Q4 | What `10` and `14` do in the 4.70 handler, and whether its screen request is `51`, as on the Classic |
| Q5 | Whether the editor dispatcher refuses flash-writing commands while EOS runs |
