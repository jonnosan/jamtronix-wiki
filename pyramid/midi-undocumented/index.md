# Squarp Pyramid: undocumented MIDI

What PyraOS 4.03 does over MIDI that Squarp's documents don't describe.

## Summary

There is little hidden here, which is itself useful to know. The whole input path was followed in the code: no SysEx
command, no identity reply, no file transfer, no screen read and no button press over MIDI. Three things are sent that
the chart doesn't list: the TURBO MIDI message, Active Sensing while a TURBO mode is on, and Song Position 0 at the third
press of STOP. [code]

## Messages

### TURBO MIDI, sent on MIDI A

TURBO MIDI is a documented setting (MIDI A MODE, for Elektron machines). The message behind it is:

`F0 00 20 3C 00 00 20 <speed> F7`

`00 20 3C` is Elektron's manufacturer ID.

| ID | `<speed>` | Speed | Baud rate | Tag |
|---|---|---|---|---|
| U1 | `01` | normal | 31,250 | code |
| U2 | `02` | x2 | 62,500 | code |
| U3 | `04` | x4 | 125,000 | code |
| U4 | `05` | x5 | 156,250 | code |
| U5 | `06` | x6.7 | 208,125 | code |
| U6 | `07` | x8, named in the image but not in the manual's list | 250,000 | code |

- At start-up, and after a project is saved or loaded, the Pyramid sends speed `01` and sets the port to normal speed, then
  sends the mode's speed byte and changes to it. When MIDI A MODE is turned in the menu it sends the new speed byte straight
  away (`0x08070214`, sender `0x0803BF00`, baud rate `0x080702E0`). [code]
- It doesn't wait for a reply, so it can't tell whether the other machine followed. [code]
- The message is sent byte by byte with a fixed pause between bytes. [code]
- The menu stops at x6.7 (`0x08018E5C`); x8 can only come from a project file, as `Midi_A_mode:8`. [code]
- Loading a project whose MIDI A MODE isn't TURBO after one whose mode is sends nothing and doesn't set the port back to
  normal speed, as far as the speed routine shows. Turning the setting down in the menu does. [inferred]

### Also sent

| ID | Message | When | Tag |
|---|---|---|---|
| A1 | Active Sensing, `FE`, on MIDI A | while MIDI A MODE is a TURBO mode, every 21 steps of the sequencer clock (`0x0801FFBC`) | code |
| A2 | Song Position 0, `F2 00 00`, on MIDI A and B | at the third press of STOP, on each output whose START STOP is on (`0x080157A0`) | code |

### Received SysEx

From `F0` to `F7`, every byte arriving on DIN goes only to the outputs chosen by TRANSMIT SYSEX, and to any output in THRU
mode, which gets every byte that arrives. Nothing looks at the contents (`0x08070348`, the receive interrupt of the MIDI IN port). USB SysEx is dropped. [code]

### Loading files over MIDI

There is none. Saving (`0x0807E178`) and loading (`0x08081024`) are reached only through panel command `0x6A` (the CLICK on the
SAVE/LOAD page), apart from the
load at start-up. Panel commands are queued in words marked `0xF5`. Received messages are queued under their own status
byte, and the few `0xF5` words that the MIDI handlers build never carry `0x6A`. The SD card is the only way to bring in a
project. [code]

## Panel key codes

Stock 4.03 has no way to read or press the panel over MIDI (above). Internally, though, the scanner hands every
control to one dispatcher, `0x0802C7E8`, as a `(type, code)` pair, and those codes are a firmware fact worth
recording — our [PyraOS 4.03-M2](https://wiki.jamtronix.com/pyramid/pyraos-4.03-m2/index.md) patch exposes them (it tees each pair out as SysEx and injects
one by CALL-ing `0x0802C7E8`), which is how the whole map below was captured and driven on the unit.

`type` carries the kind and, for the buttons, which one; `code` is 0 except for pads. A **release** is the press
`type` minus `0x10`.

| ID | Control | Press `type` | `code` | Tag |
|---|---|---|---|---|
| P1 | mode/function buttons | `0xF0 + N` | 0 | code; measured 17 Dec 2026 |
| P2 | the five green shortcut buttons | `0x70 + n` | 0 | code; measured 17 Dec 2026 |
| P3 | pads 1–16 | `0x90` | pad − 1 (`0x00`–`0x0F`) | code; measured 17 Dec 2026 |
| P4 | transport/nav cluster | `0xB0 + n` | 0 | code; measured 17 Dec 2026 |
| P5 | encoder turn | `0x20 + n` one way, `0x10 + n` the other | 0 | code; measured 17 Dec 2026 |
| P6 | encoder click | `0xD0 + n` press, `0xC0 + n` release | 0 | code; measured 17 Dec 2026 |

- **P1** `N`: LIVE 0, STEP 1, TRACK 2, SEQ 3, FX 4, ASSIGN 5, DISP 6, BPM 7 (press `0xF0`–`0xF7`).
- **P2** `n`: SOLO 0, CHANNEL 1, ZOOM 2, LENGTH 3, TIME 4 (named by their TRACK-mode legends).
- **P4** `n`: 2ND 0, next `>` 1, prev `<` 2, STOP 3, PLAY 4, RECORD 5.
- **P5/P6** `n`: main encoder 0, encoders 1–5 are 1–5. Encoder 5's **click** is `n = 6` (`0xD6`/`0xC6`); `0xD5`/`0xC5`
  is skipped. Its turn is still `0x25`/`0x15`.

**Inject reach** (CALL `0x0802C7E8`, [measured 24 Dec 2026]): buttons, pads, the transport cluster, encoders and held chords
(hold a modifier with no release, tap a pad, release the modifier) all drive the UI — a mode button switches the
view, SEQ-held + a pad selects a sequence [measured 17 Dec 2026], PLAY and STOP run the transport, each confirmed by reading the screen.
**A mode button switches when it is let go, and only after a short press**: held 0.1 s it switched, held 0.2 s or more it
didn't. **Encoder turns work too**, one step per message: the main encoder moved the scale key in LIVE, the tempo with BPM
held (120.0 to 125.0 and back in five steps each way) and the cursor of the settings menu; encoders 1 to 5 each changed a
value in STEP. A project was picked from the LOAD list, loaded and played this way with nobody at the panel.

## How it was found

From the 4.03 image, following the MIDI IN port's receive interrupt to the command queue and the dispatcher
(`0x08068204`). The pass-through of notes and CCs and the messages sent at Start, Stop and load were seen on a unit; the
TURBO MIDI messages and the SysEx handling have **not** been tried. The panel key codes above were captured on the
unit through our [PyraOS patch](https://wiki.jamtronix.com/pyramid/pyraos-4.03-m2/index.md)'s KEY_DUP tee and confirmed by injecting each one.

## Open questions

| ID | Question |
|---|---|
| Q1 | Does an Elektron machine follow the speed change as sent, at x8 as well? |
| Q2 | Does the unit answer anything at all to an identity request? The code says no |
