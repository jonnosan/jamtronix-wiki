# Squarp Pyramid

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Squarp Instruments |
| I2 | Model(s) covered | Pyramid (legacy; not the Hapax or Hermod). The unit examined is an MK1, the one whose touchpad is flush with the case |
| I3 | Firmware studied | **PyraOS 4.03** (10 October 2023, the last listed), read off line. Addresses in this folder are for 4.03 |
| I4 | Units examined | one MK1: project files saved and loaded and MIDI output logged, 29 November to 7 December 2026; then, running our [PyraOS 4.03-M1](pyraos-4.03-m1.md) patch, the panel key map, the inject reach, the screen-read and the top-level menu confirmed on the hardware, 17 December 2026. Everything tagged code is **untried** on the unit; where it also says **emulated**, the 4.03 program did it in an emulator made for the [menu map](menu-map.md) |
| I5 | Findings as of | 17 December 2026 |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete: Squarp's chart V4.0, the settings, and where the code adds detail | [midi-documented.md](midi-documented.md) |
| S2 | Undocumented MIDI | complete for input: no hidden stock commands; the TURBO MIDI message decoded; the firmware's panel key codes mapped | [midi-undocumented.md](midi-undocumented.md) |
| S3 | Hardware and memory map | processor, ports and memory from the code; no schematic | [hardware.md](hardware.md) |
| S4 | Boot and firmware update | power-on keys complete; the boot loader read from the running unit (Boot7 V1.32), its SD updater and no-signature-check confirmed | [boot-and-firmware.md](boot-and-firmware.md) |
| S5 | File and filesystem formats | project files decoded; effect automation from the code only | [file-formats.md](file-formats.md) |
| S6 | Menu map | complete for PyraOS 4.03, from the guide, the code and the emulator; the top level confirmed on the unit | [menu-map.md](menu-map.md) |
| S7 | Our patched firmware, **PyraOS 4.03-M1** | a SysEx monitor (PEEK/POKE/CALL/SET_FLAGS), a KEY_DUP and a SD_DUP tee, and CALL-based key-inject plus framebuffer screen-read for a full remote panel; the source and a script that patches your own 4.03 image | [pyraos-4.03-m1.md](pyraos-4.03-m1.md) |
| S8 | A tool | [jonnosan/jtx-remote](https://github.com/jonnosan/jtx-remote): one CLI for the remote panel, the monitor, and building/flashing PyraOS 4.03-M1 from your own stock image | [jtx-remote](https://github.com/jonnosan/jtx-remote) |

## Main findings

- **The project file `core.pyr` is plain text**, one `KEY:VALUE` per line, and the notes are standard MIDI files beside
  it, so a whole project (tracks, sequences, chain, routing) can be written on a computer. A project built that way
  loaded on the unit with its lengths, outputs and tempo right. [measured, 5 December 2026; key list from code]
- **Loading a project brings the SETTINGS menu's values with it**: `core.pyr` holds a copy of the MIDI, CV, pedal and
  touchpad settings. [code; not every key traced]
- **A factory self-test at power-on**: hold encoder 1 for the whole test, or encoder 2, 3 or 4 to start at a later part.
  The same start-up check holds the documented CV calibration (encoder 5) and default settings (FX, which **also erases
  the CV calibration**). [code]
- **RESET SETTINGS in the menu erases the CV calibration too**, on one CLICK and with no question. [code; emulated]
- **Remote control moves the screen more than the chart says**: CC 66 and CC 70 go to LIVE mode, and CC 0 closes the assign
  pages, ends recording when it selects another track, and leaves an effect's page. [code; emulated]
- **TURBO MIDI, decoded**: the Pyramid announces each speed change on MIDI A with a SysEx message carrying Elektron's
  manufacturer ID, then changes speed without waiting for an answer. An x8 speed that the manual doesn't list can
  be set from a project file, but not from the menu. [code]
- **In stock firmware, no SysEx command of its own, and no way to load a project over MIDI**: received SysEx is passed
  on or dropped. The documented controls (PYRAMiDi, assigned notes and CCs, clock and transport) are all there is. [code]
- **Song Position is only good for position 0**, which returns to the start; any other position is ignored. [code]
- **A patched build, [PyraOS 4.03-M1](pyraos-4.03-m1.md), adds a full remote panel over MIDI** (ours, not Squarp's):
  a SysEx monitor (PEEK/POKE/CALL), CALL-based injection of any button, pad, transport key or chord, and a screen
  read by PEEK-ing the display framebuffer. Flashing it also showed the boot loader accepts a modified app (no
  signature check) and let it be dumped. Encoder *turns* can't be injected yet; the SD-write tee isn't safe as
  built. [measured, 17 December 2026]

Provenance tags are explained in the [top-level README](../README.md#provenance).

## Sources

[sources.md](sources.md).


# Squarp Pyramid: documented MIDI implementation

What Squarp documents, restated. Rows say what the code adds.

## Sources

Squarp's MIDI implementation chart V4.0, the online manual and the v3.2 user guide ([sources.md](sources.md)).

## Conventions

- Inputs are the DIN MIDI IN and USB; outputs are MIDI A, MIDI B and USB. [documented]
- Squarp has no SysEx format of its own for the Pyramid. [documented: the chart lists SysEx only as sent on; code]
- PYRAMiDi is Squarp's name for remote control by MIDI: messages on one channel, chosen in SETTINGS > MIDI IN. [documented]

## Messages

### Received

| ID | Message | What happens | Tag |
|---|---|---|---|
| R1 | clock, Start, Stop, Continue | followed on DIN and USB; clock and Start/Stop have their own switches for DIN, clock for USB | documented |
| R2 | notes, CC 0–119, program change, channel pressure, pitch bend | played and recorded on the current track, or on the track given by the channel (OMNI MODE). CC, pitch bend, pressure and program change can be filtered | documented |
| R3 | SysEx | dropped, or passed to MIDI A, B or both (TRANSMIT SYSEX) | documented |

### Received on the PYRAMiDi channel

| ID | Message | What it does | Tag |
|---|---|---|---|
| Y1 | CC 0, value 1–64 | select a track (1–16 = bank A, 17–32 = B, 33–48 = C, 49–64 = D) | documented; code |
| Y2 | CC 1–64 | track 1–64: value 0 mutes, 127 toggles, anything between unmutes | documented; code |
| Y3 | CC 65, value 1–64 | solo a track; the soloed track's number again ends the solo | documented; code (the second half) |
| Y4 | CC 66, any value | record on / off | documented |
| Y5 | CC 67, CC 68, any value | previous, next sequence | documented |
| Y6 | CC 69, value 1–32 | launch that sequence | documented |
| Y7 | CC 70, any value | hard record on / off | documented |
| Y8 | note 36–99 | toggle the mute of track 1–64; velocity 0 does nothing | documented; code (velocity) |

### Sent

| ID | Message | When | Tag |
|---|---|---|---|
| T1 | clock, Start, Stop, Continue | each output has its own switch for clock and for Start/Stop; clock is on by default, Start/Stop off | documented |
| T2 | notes, CC, program change, pressure, pitch bend | from the tracks, on the output and channel each is set to | documented |
| T3 | All Notes Off | second press of STOP | documented |
| T4 | All Sound Off, and each active track's program change | third press of STOP | documented |

### MIDI settings (SETTINGS = 2ND + FX)

| ID | Setting | Options | Tag |
|---|---|---|---|
| M1 | MIDI A MODE | out, thru, out + thru, off, or TURBO MIDI x2, x4, x5, x6.7 for Elektron machines | documented |
| M2 | MIDI B MODE | out, thru, out + thru, off | documented |
| M3 | CLOCK TIMEOUT | leave the follower state 2 s or 10 s after the clock is lost | documented |
| M4 | SYNC STOP | send clock while stopped, or not | documented |
| M5 | SYNC LOAD | keep sending clock while a project loads | documented |
| M6 | MIDI ECHO | allow, stop, or ignore what was just sent out on A or B | documented |

## Where the unit differs from the documents

| ID | Point | Tag |
|---|---|---|
| D1 | The chart ties passing SysEx on to the out + thru mode. In 4.03 an output in THRU mode gets every DIN byte, SysEx included; in the other modes it depends only on TRANSMIT SYSEX. SysEx arriving over USB is dropped | code (`0x08070348`, `0x0806F2B0`) |
| D2 | CC 66 and CC 70 first switch the unit to LIVE mode if it is in another mode | code (`0x0806FA2C`); emulated ([what that means](README.md)) |
| D3 | On the PYRAMiDi channel, CC 71–119 and notes outside 36–99 are swallowed: not played, recorded or passed to the track | code (`0x0806FA2C`, `0x0806F3AC`) |
| D4 | Song Position Pointer isn't in the chart. On DIN, position 0 returns to the start if CLOCK SYNC is on; any other position is ignored. USB input has no handling for it | code |
| D5 | Stop sends All Notes Off (CC 123) on all 16 channels, and Start sends again each track's tick-0 bank select, program change and CCs from its MIDI file | measured, 5 December 2026 |
| D6 | With START STOP on, Start and Stop received on MIDI IN are passed on to the outputs set to send them | measured, 29 November 2026 |
| D7 | Loading a project sends the tracks' default bank and program | measured, 7 December 2026 |
| D8 | Switching CLOCK SYNC off for USB also drops Start, Stop and Continue from USB | code (`0x0806F2B0`) |
| D9 | The third press of STOP also sends Song Position 0, and Active Sensing is sent in the TURBO modes ([midi-undocumented.md](midi-undocumented.md#also-sent)) | code |
| D10 | CC 0 does more than select a track. Any track number closes the pages that assign a control; **another** track's number ends recording, closes the track name editor, and takes an effect's page back to the effect list. The [menu map](menu-map.md#remote-navigation) has the details | code; emulated |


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
recording — our [PyraOS 4.03-M1](pyraos-4.03-m1.md) patch exposes them (it tees each pair out as SysEx and injects
one by CALL-ing `0x0802C7E8`), which is how the whole map below was captured and driven on the unit.

`type` carries the kind and, for the buttons, which one; `code` is 0 except for pads. A **release** is the press
`type` minus `0x10`.

| ID | Control | Press `type` | `code` | Tag |
|---|---|---|---|---|
| P1 | mode/function buttons | `0xF0 + N` | 0 | code; measured, 17 Dec 2026 |
| P2 | the five green shortcut buttons | `0x70 + n` | 0 | code; measured, 17 Dec 2026 |
| P3 | pads 1–16 | `0x90` | pad − 1 (`0x00`–`0x0F`) | code; measured, 17 Dec 2026 |
| P4 | transport/nav cluster | `0xB0 + n` | 0 | code; measured, 17 Dec 2026 |
| P5 | encoder turn | `0x20 + n` one way, `0x10 + n` the other | 0 | code; measured, 17 Dec 2026 |
| P6 | encoder click | `0xD0 + n` press, `0xC0 + n` release | 0 | code; measured, 17 Dec 2026 |

- **P1** `N`: LIVE 0, STEP 1, TRACK 2, SEQ 3, FX 4, ASSIGN 5, DISP 6, BPM 7 (press `0xF0`–`0xF7`).
- **P2** `n`: SOLO 0, CHANNEL 1, ZOOM 2, LENGTH 3, TIME 4 (named by their TRACK-mode legends).
- **P4** `n`: 2ND 0, next `>` 1, prev `<` 2, STOP 3, PLAY 4, RECORD 5.
- **P5/P6** `n`: main encoder 0, encoders 1–5 are 1–5. Encoder 5's **click** is `n = 6` (`0xD6`/`0xC6`); `0xD5`/`0xC5`
  is skipped. Its turn is still `0x25`/`0x15`.

**Inject reach** (CALL `0x0802C7E8`, [measured, 17 Dec 2026]): buttons, pads, the transport cluster and held chords
(hold a modifier with no release, tap a pad, release the modifier) all drive the UI — a mode button switches the
view, SEQ-held + a pad selects a sequence, PLAY and STOP run the transport, each confirmed by reading the screen.
**Encoder turns do not**: injecting `0x2n`/`0x1n` is a no-op for values and menu cursors, because the UI reads the
encoder's position from a counter the dispatch event doesn't change. So menus and values that need the DATA encoder
can't be driven this way yet; everything reachable by button, pad, transport or chord can.

## How it was found

From the 4.03 image, following the MIDI IN port's receive interrupt to the command queue and the dispatcher
(`0x08068204`). The pass-through of notes and CCs and the messages sent at Start, Stop and load were seen on a unit; the
TURBO MIDI messages and the SysEx handling have **not** been tried. The panel key codes above were captured on the
unit through the [PyraOS 4.03-M1](pyraos-4.03-m1.md) patch's KEY_DUP tee and confirmed by injecting each one.

## Open questions

| ID | Question |
|---|---|
| Q1 | Does an Elektron machine follow the speed change as sent, at x8 as well? |
| Q2 | Does the unit answer anything at all to an identity request? The code says no |


# Squarp Pyramid: hardware

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Processor | STM32F4 series, Arm Cortex-M4, with core-coupled RAM and at least 1 MB of flash (the settings are stored in the last 128 KB of the first 1 MB). The exact part isn't known | code; inferred (flash size) |
| H2 | Operating system | FreeRTOS 8.2.0, with four tasks: LEDs, player, panel, screen | code |
| H3 | Storage | SD card, through the FatFs library | code |
| H4 | Display | 128 × 64 pixels, one bit each | code |
| H5 | Panel | 8 menu pads, 27 large pads, 6 push encoders (menu and 1 to 5), touchpad, tilt sensor | documented; code (the counts, from the self-test) |
| H6 | MIDI | one DIN in, two DIN outs (A, B), USB MIDI device named "Pyramid MIDI USB" | documented; code (the USB name) |
| H7 | Analogue | CV in, gate in, CV out, gate out, ENV out, pedal (one or two switches) | documented |
| H8 | MK1 and MK2 | the MK1's touchpad is flush with the case, the MK2's is recessed | reported |

## Chips

No schematic, and no board was opened, so only what the code addresses is listed.

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | USART6 | MIDI A out | `0x40011400` | code |
| C2 | USART3 | MIDI B out and MIDI IN | `0x40004800` | code |
| C3 | USB full speed | the USB MIDI device | `0x50000000` | code; inferred |

The self-test tells the two outputs apart: it sends on C1 while it asks for MIDI IN to be cabled to MIDI A, and on C2 for
MIDI B, and reads both on C2. [code]

The panel scanner hands every control (the 8 menu pads, 27 large pads, 6 push encoders, touchpad and tilt of H5)
to one dispatcher at `0x0802C7E8` as a `(type, code)` pair; the code for each control is tabulated in
[midi-undocumented.md](midi-undocumented.md), "Panel key codes". The display is drawn into the framebuffer at N6. [code]

## Memory map

From the code; the image is linked at `0x08010000`.

| ID | Address range | Contents | Tag |
|---|---|---|---|
| N1 | `0x08000000`–`0x0800FFFF` | boot loader (not in the update file) | inferred |
| N2 | `0x08010000`–`0x0809A8D0` | PyraOS 4.03 | code |
| N3 | `0x0809A8D0`–`0x080DFFFF` | not used by the image | code |
| N4 | `0x080E0000`–`0x080FFFFF` | settings, one 32-bit word each, with the CV calibration among them, then the track defaults | code |
| N5 | `0x10000000` | core-coupled RAM: stack, tracks, the screen buffer | code |
| N6 | `0x1000C7DC` | the screen buffer: 1,024 bytes, by columns, 8 pixels to a byte | code |
| N7 | `0x20000000` | main RAM | code |

## Sources

Only the 4.03 image and Squarp's documents ([sources.md](sources.md)).


# Squarp Pyramid: boot and firmware

## Firmware images

Squarp publishes every PyraOS as one file, `PyraOs.bin`, on its
[firmware page](https://squarp.net/legacy/pyramid/firmware/). [documented]

| ID | Point | Tag |
|---|---|---|
| F1 | The 4.03 file is the bare program for flash address `0x08010000`: neither packed nor encrypted, with the processor's vector table first | code |
| F2 | It has no header, and no checksum or signature was found in it | code |
| F3 | It doesn't hold the boot loader; that is a separate 64 KB at `0x08000000`, **Boot7 V1.32** (a debug build), which holds the SD updater below (its strings `PyraOs.bin`, `PYRAOS FOUND`, `ERASE ERROR`, `FLASH ERROR`, `VERSION ERROR`, `ERROR NO SDCARD`…). It is not in any update file; it was read from the running unit over the [PyraOS 4.03-M1](pyraos-4.03-m1.md) monitor | inferred (that it's separate); measured, 17 Dec 2026 (the dump) |
| F4 | It is a debug build: checks that fail name their source file, so the program's structure is easy to follow | code |

## Boot sequence

The boot loader runs first (the update below is its work), then PyraOS. PyraOS checks the panel early on, and a held
control starts one of these instead of the sequencer (`0x0802B5B4`):

| ID | Hold at power-on | What it starts | Tag |
|---|---|---|---|
| B1 | menu encoder | the firmware update, see below | documented |
| B2 | FX | default settings, then a normal start. **Erases the saved settings and the CV calibration at once, without asking**; the track defaults are kept | documented (the defaults); code (`0x080693A4`) |
| B3 | encoder 5 | CV calibration, 1 to 5 V in five steps | documented; code (`0x08060378`) |
| B4 | encoder 1 | **self-test**, from the beginning | code (`0x0805F388`) |
| B5 | encoder 2 | self-test, from the touchpad on | as B4 |
| B6 | encoder 3 | self-test, from the MIDI ports on | as B4 |
| B7 | encoder 4 | self-test, CV, gate and pedal only | as B4 |

SETTINGS > SAVE > RESET SETTINGS runs the same routine as FX at power-on, on one CLICK and with no question, so it erases the
CV calibration as well. [code; emulated]

B4 to B7 are untried.

### The self-test

**Unplug everything else first**: the test puts 5 V on the CV, ENV and gate outputs, and sends Start and Stop. [code]

Each step waits for its action, with no way to skip it or leave except switching off. Nothing in it writes to the SD card or to
the settings. [code]

| ID | Step | What it wants | Starts here with |
|---|---|---|---|
| V1 | pads | press each of the 8 menu pads, then the 27 large ones | encoder 1 |
| V2 | encoders | press all 6, then turn each 16 steps right and 17 left; a step back starts the count again | |
| V3 | touchpad | touch the pad when asked, slide to all four edges, then over the whole surface | encoder 2 |
| V4 | tilt sensor | lean the unit back, then forward; skipped on later hardware | |
| V5 | MIDI | cable MIDI A to MIDI IN, then MIDI B to MIDI IN. It sends Start on A and Stop on B until each comes back | encoder 3 |
| V6 | CV | cable CV OUT, then ENV OUT, to CV IN; it checks 5.0, 2.5 and 0.0 V | encoder 4 |
| V7 | gate | cable GATE OUT to GATE IN | |
| V8 | pedal | plug in a double pedal and press each switch | |

All from code. The test ends on "PYRAMID FULLY OPERATIONAL" and stays there until the unit is switched off.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| P1 | Put `PyraOs.bin`, with that name, on a FAT32 SD card | documented |
| P2 | Switch on while holding the menu encoder and wait a few seconds; the version shows on the start-up screen | documented |
| P3 | PyraOS never opens `PyraOs.bin` itself; the boot loader does, before the app runs (F3). So a unit whose PyraOS doesn't start still takes an update — recovery is a boot-loader job | inferred (from the app); measured, 17 Dec 2026 (the updater is in the dumped boot loader) |
| P4 | The boot loader does **not** integrity- or signature-check the app before writing it: a modified app (four spliced branches and an appended block, [PyraOS 4.03-M1](pyraos-4.03-m1.md)) flashed and booted. It does check a version field (`VERSION ERROR`), which our image passed | measured, 17 Dec 2026 |

## Open questions

| ID | Question |
|---|---|
| Q1 | Do encoders 1 to 4 start the self-test as the code says? |


# Squarp Pyramid: file and filesystem formats

## Storage

An SD card (FAT32), in folders that a computer can read and write. The unit's own flash holds only the SETTINGS and the
track defaults, not projects. [documented; code]

| ID | Path | Contents | Tag |
|---|---|---|---|
| S1 | `PYRA_<name>/core.pyr` | the project: settings, tracks, effects, sequences, chain. Text | documented (its role); code and measured (its format) |
| S2 | `PYRA_<name>/trackNN.mid` | a track's notes, CCs and program changes, 01 to 64, only for tracks that have any | documented; measured |
| S3 | `PYRA_<name>/FX_trackNN.pyr` | effect automation, text | documented (its role); code (its format) |
| S4 | `PYRA_<name>/CC_trackNN.mid` | CC automation from older versions: 4.03 reads it if it is there and never writes it | documented (the v3.2 guide); code |
| S5 | `BACKUP/PYRA_<name>/` | the copy made when a project is saved over. The LOAD list doesn't show it | documented |
| S6 | `autoload.pyr` | the name of the project to load at start-up, a full stop and a line feed. Written on saving only if AUTOLOAD is set to the last project | code; measured |
| S7 | `<name>.txt` in the card's root | instrument definitions: names for a channel's CCs and notes | documented |
| S8 | `PyraOs.bin` | a firmware update ([boot-and-firmware.md](boot-and-firmware.md)) | documented |

Tracks 01–16 are bank A, 17–32 B, 33–48 C and 49–64 D. [documented]

## Formats

### `core.pyr`

ASCII text, one `KEY:VALUE` per line, line feeds only. It starts with `PYRAMID CORE FILE` and `VERSION:43`, where `43` is
PyraOS 4.03 (the save routine writes its own version number, 4 and 3). Then, in this order: [code `0x0807E178`; measured]

| ID | Section | Lines | What |
|---|---|---|---|
| C1 | `---- CORE DATA ----` | 81, always | project state, then a copy of the SETTINGS menu |
| C2 | `---- TRACK01 ----` to `TRACK64` | varies | one section per track |
| C3 | `----- ASSIGN PER PROJECT -----` | varies | what the encoders and other controls are assigned to |
| C4 | `----- ASSIGN PER TRACK -----` | varies | the same, per track: 14 places for each of 64 tracks |
| C5 | `---- CUSTOM CHORDS ----` | one per chord note in use | `CUST>` lines |
| C6 | `---- CREATED SEQ ----` | 4 | which sequences exist |
| C7 | `----- SEQ01 -----` to `SEQ32` | 4 each | mutes |
| C8 | `---- SEQ CHAIN ----` | 2 per step | the chain |

**A key that isn't there means its default**: 4.03 writes most track keys only when they differ from it. In the ten or so projects at hand that
4.03 saved, CORE DATA held exactly the 81 keys below. [code; measured]

#### CORE DATA

In the order written: [code]

`Mode`, `Seq_Mode`, `Track`, `Sequence`, `BPM`, `SWING`, `SCALE`, `SCALE_KEY`, `QUANTIZE`, `CHANCE`, `PROBA`, `Octave`,
`Base_Tonality`, `Tonality`, `Complexity`, `Maj_Min`, `Pyramid_Channel_In`, `Ignore_CC`, `Ignore_RT`, `Ignore_SYNC`,
`Ignore_Pitch`, `Ignore_Aftertouch`, `Ignore_PC`, `Assign_Note_In`, `Note_Transpose`, `Omni_Mode`, `Midi_Loop_Mode`,
`Midi_A_mode`, `Midi_B_mode`, `Anti_echo`, `Send_SYNC_A`, `Send_SYNC_B`, `Send_SYNC_USB`, `Send_RT_A`, `Send_RT_B`,
`Send_RT_USB`, `Pyramid_Channel_Out`, `Clock_Stop`, `Din_Sync_Type`, `Din_Sync_Stop`, `Mode_Analog_In`, `CV_In_Type`,
`Note_CV_In`, `CV_Out_Type`, `Note_CV_Out`, `CV_enveloppe_type`, `Gate_out_level`, `CV_in_tuning`, `CV_out_tuning`,
`Mode_Pedal_1`, `Mode_Pedal_2`, `Doubletap`, `Countdown`, `Metronome`, `Metro_note`, `Step_edit`, `CC_Autorec`, `Play_Pad`,
`Default_Track_Run`, `Settings_Zoom`, `Settings_Length`, `Settings_TSL`, `Settings_TSR`, `Settings_Perform`,
`Settings_Assign`, `Touchpad_Smartpads`, `Touchpad`, `Touchpad_Relatch`, `USB`, `Inst_Mute`, `Inst_Pattern`, `Step_Learn`,
`Live_Looper`, `Filter_Sysex`, `Startup_Play`, `Default_Polyrhy`, `Ignore_USB_SYNC`, `Seq_Autoset_Pattern`,
`CV_Active_Track`, `Assign_Track`, `Analog_Sync`.

Values that have been worked out:

| ID | Key | Value | Tag |
|---|---|---|---|
| D1 | `BPM` | tempo × 10 | measured, 5 December 2026 |
| D2 | `Track`, `Sequence` | the selected track and sequence, from 1 | measured (`Track`); inferred |
| D3 | `Mode` | the open mode; 0 is LIVE. Loading the project opens that mode | code |
| D4 | `Midi_A_mode` | 0 out, 1 thru, 2 out + thru, 3 off, 4 to 8 TURBO x2, x4, x5, x6.7, x8 | code |
| D5 | `Filter_Sysex` | TRANSMIT SYSEX: 0 off, 1 MIDI A, 2 MIDI B, 3 both | code |
| D6 | `Pyramid_Channel_In` | the PYRAMiDi channel, from 0; 16 is off | code |
| D7 | `Omni_Mode` | 0 the current track, 1–4 a bank (channel n plays its track n), 5–20 only channel 1–16 | code |
| D8 | `Ignore_…` | 1 means that kind of message is filtered; `RT` is Start/Stop and `SYNC` is clock | code |

#### Tracks

Each key starts `TR>nn_`, nn = 01 to 64.

| ID | Key | Value | Written | Tag |
|---|---|---|---|---|
| K1 | `Pattern` | 1 if patterns (PTRN) are on | always | measured, 5 December 2026 |
| K2 | `Zoom` | zoom × 100 | always | code; inferred (the unit) |
| K3 | `Live_Mode`, `Step_Mode` | the page chosen in LIVE and STEP mode; `Step_Mode:4` is CC MESSAGES | if not 0 | code; inferred |
| K4 | `Channel` | MIDI channel from 0 | if below 17 | code; measured |
| K5 | `Track_ID` | a track number | if it isn't nn | code |
| K6 | `Name` | the track's name | if it has one | measured |
| K7 | `Midi_Output` | the sum of 1 = MIDI A, 2 = MIDI B, and 4 and 8 for USB and CV (which is which isn't known) | if below 14 | measured (A, B); inferred |
| K8 | `Step_CC`, `Step_Velocity` | the item and velocity last used in STEP mode | if not 1, not 100 | code |
| K9 | `Euclid_Enable`, `Euclid_Gate` | Euclid mode | if not 0, not 5 | code |
| K10 | `Scale`, `NR_Gate`, `Chord`, `Hold` | LIVE mode settings | if not 0, 5, 1, 0 | code (`Hold`: inferred) |
| K11 | `DefaultPC`, `DefaultMSB`, `DefaultLSB` | the track's program and bank, as MIDI value + 1 | if set | measured (PC, LSB), 7 December 2026 |
| K12 | `Transpose` | the track's transpose setting | if not 0 | code |
| K13 | `PATIDss` | the pattern, from 1, that sequence ss plays. Without it the track keeps the pattern it is on | if set | measured, 5 December 2026 |
| K14 | `PATtrigpp` to `PATloo2pp` | one block per pattern, below | always | code |
| K15 | `Pattern_ID` | the current pattern, from 0 | if PTRN is on | measured |
| K16 | `FXn`, `FXn_P01` to `P05` | effect slot n (1 to 5): its type and parameters. `P06` too, for effect type 4 only | if the slot is used | code |
| K17 | `HOLD`, `LEARN` | lists of notes, each note × 256 + velocity | if there are any | code; inferred |

The pattern block, for pattern pp (01 to 32):

| ID | Key | Value | Tag |
|---|---|---|---|
| P1 | `PATtrigpp` | run mode: 0 free, 1 relatch; 2 is probably trig | measured (0, 1); inferred |
| P2 | `PATonofpp` | not known; it isn't the PTRN switch | measured |
| P3 | `PATlengpp` | length in beats (4 = one bar of 4/4) | measured |
| P4 | `PATsiglpp`, `PATsigrpp` | time signature, upper and lower number | inferred |
| P5 | `PATnotepp`, `PATfillpp`, `PATsteppp`, `PATpattpp`, `PATrotapp` | Euclid note, fills, steps, pattern, rotation | inferred |
| P6 | `PATloo1pp`, `PATloo2pp` | loop points | inferred |

#### Sequences and chain

| ID | Line | Meaning | Tag |
|---|---|---|---|
| Q1 | `Seq_Created` | one bit per sequence that exists; bit 0 is SE01 | measured |
| Q2 | `SEQ>ss_Mute_BankA` to `BankD` | 16 bits per bank; bit 0 is the bank's first track, and 1 means **muted** | measured |
| Q3 | `uCHAIN>ss_Bar:uu`, then `CHAIN>ss_Bar:bb` | one pair per step of the chain, in playing order: sequence ss for bb bars. `uu` was always 00 and is probably the part of a bar | measured; inferred (`uu`) |

#### Assignments and chords

| ID | Line | Meaning | Tag |
|---|---|---|---|
| G1 | `Assign>iii_TYPE` | 1 an effect parameter, 2 a CC; 200 in saved files where nothing is assigned | code (1, 2); inferred (200) |
| G2 | `…_CC_NUMBER`, `_CC_VALUE`, `_CC_OUT`, `_CC_CHANNEL` | follow type 2. `CC_OUT` uses the same numbers as `Midi_Output` | code; inferred |
| G3 | `…_FX_TRACK`, `_FX_POSITION`, `_FX_PARAM` | follow type 1: track from 1, slot and parameter from 0 | code |
| G4 | `AssignTR>iii_tt_…` | the same lines per track; tt is the track from 0 | code |
| G5 | `CUST>cc>n>aaa:bbb` | custom chords, up to 8 notes each. The last two numbers aren't decoded | code |

### `trackNN.mid`

| ID | Point | Tag |
|---|---|---|
| T1 | A standard MIDI file, type 1, 96 ticks per quarter note, one track chunk per pattern | measured |
| T2 | Each chunk is named `PYRAMID TRnn Ppp <track name>`. The unit pads the name with leftover bytes; a file with a clean name loads | measured |
| T3 | Events are on channel 1; the track's own channel is used when playing | measured |
| T4 | Program changes, bank selects and CCs in the file play, and those at tick 0 are sent again at every Start | measured |
| T5 | A bank select at tick 0 overrides the bank set on the screen | measured, 7 December 2026 |
| T6 | Files made on a computer load. The unit writes them its own way when it saves, keeping notes, program changes and CCs | measured |

### `FX_trackNN.pyr`

Text: `PYRAMID FX FILE`, `TYPE FX_AUTO_02`, then for each pattern `PATTERN:pp` (from 0), and for each automated parameter `FX:n`
(the slot) and `PARAM:p`, followed by its points, one per line, as `position>value`. [code `0x080801A0`; no such file has been seen. That the
first number is the position is inferred]

### Older versions

| ID | `VERSION` | Shape |
|---|---|---|
| O1 | none | only the tracks in use; Euclid, length and time signature per track, not per pattern; often a `CTRL` section, and a `TYPE CORE_SET_01` line where VERSION would be |
| O2 | `2@0` | 64 tracks with pattern blocks, `CTRL` instead of ASSIGN. Probably PyraOS 2.0 (inferred: the display font uses `@` for a decimal point) |
| O3 | `29922` | 64 tracks, ASSIGN sections, pattern blocks; what the number means isn't known |
| O4 | `42` (4.02) | as 4.03 |

Measured, from the files of one owner's card.

### Writing a project on a computer

What worked on the unit: start from a `core.pyr` that the unit saved, change the values of lines that are there, add keys only in the
places the save routine would write them, and put a `trackNN.mid` beside it for each track used. Such projects
loaded with the right lengths, tempo, outputs, patterns and sequences. [measured, 5 December 2026]

Replace a project folder whole instead of copying into it: any `trackNN.mid` left behind in the folder loads as a track
too. [inferred]


# Squarp Pyramid: menu map

Every mode, page, menu and power-on mode of the Pyramid (MK1), for **PyraOS 4.03**. The way around comes from Squarp's
[v3.2 user guide](https://squarp.net/static/PYRAMID_SEQUENCER_USER_GUIDE_V32-8e0c0723b78c416b783363d27969b793.pdf),
the last one as a PDF, and from the 4.03 code, which gave the screen texts, the order of every menu, what each button
does on each page and what asks before it acts. **emulated** means the 4.03 program was also run in an emulator made
for this page (buttons, screen, flash, an SD card and the MIDI message handlers; no running player clock, LEDs or touchpad) and
seen to do it. **The top level was then confirmed on a unit**: over our [PyraOS 4.03-M1](pyraos-4.03-m1.md) patch,
which injects a panel key and reads the screen back over MIDI, the four modes, EFFECT MANAGER (FX), GENERAL
SETTINGS (2ND+FX) and SAVE/LOAD (2ND+TIME) were each reached and read on the hardware (17 Dec 2026); the states so
confirmed are tagged **measured, 17 Dec 2026**, and the deeper pages are still from the code and the emulator.
With stock firmware a MIDI message can't press a button, but two kinds do change the mode or close a page (N3, N4).

The format is explained in [the template](../TEMPLATE/menu-map.md); `python3 menumap.py route pyramid STATE` prints a
route.

## Panel

`A+B` is hold A, then press or turn B. The four mode buttons act when they are **let go**. TRACK, SEQ and
STEP change the mode only after a **short** press, about 160 ms by the code; held longer, they only show their held functions.
TRACK+pad and SEQ+pad cancel the change. Any other held function used very quickly still ends in that mode, so hold the button
a moment longer. LIVE has no time limit, and LIVE+pad always ends in LIVE mode [code; emulated; documented (the held functions)].
MIDI notes and CCs are for PYRAMiDi channel 1.

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | DATA | the menu encoder, turned (Squarp's guide calls it the data knob, the screen MENU ENCODER): moves a cursor or changes a value. Cursors stop at both ends | none | documented; code |
| C2 | CLICK | the same encoder, pressed: chooses, or opens and closes a value. Held while turning, it gives the finer or second value (BPM decimals, length by steps, the output of a channel) | none | documented; code |
| C3 | LIVE | LIVE mode, when **let go** and nothing else was pressed meanwhile. Held + DATA: the smartpad type | none by itself; CC 66 and CC 70 also change to LIVE mode (N3) | documented; code |
| C4 | STEP | STEP mode, when let go after a short press. Held + DATA: the stepmode. Held + pad: the pattern | none | documented; code |
| C5 | TRACK | TRACK mode, when let go after a short press. Held + pad: selects the track. Held + shortcut button: that quick setting | none for the mode; CC 0 selects a track, and can close a page (N4) | documented; code |
| C6 | SEQ | SEQ mode, when let go after a short press. Held + pad: goes to that sequence at once | none for the mode; CC 69 launches a sequence | documented; code |
| C7 | 2ND | the second function of the next button. Pressing it alone closes SETTINGS, the track options' first page and SAVE/LOAD's first page | none | documented; code |
| C8 | FX | the EFFECT MANAGER; on a deeper page, one level up. 2ND+FX: SETTINGS | none | documented; code |
| C9 | ASSIGN | held while a control is moved: what that control does. Tapped in STEP mode: encoder step edit on or off | none | documented; code |
| C10 | DISP | another view of the mode you are in, on and off | none | documented; code |
| C11 | BPM | tapped: tempo. Held + DATA: tempo. **Pressed once: closes any page or view**, SAVE/LOAD too, but not the chain pages of SEQ mode | none | documented; code; emulated (what it closes) |
| C12 | < | octave, step page, bank or sequence page down, by mode | none | documented; code |
| C13 | > | the same, up | none | documented; code |
| C14 | REC | by mode: record, mono or poly edit, save mute states, loop a sequence | CC 66, as in LIVE mode (N3) | documented; code |
| C15 | PLAY | play and pause, in every mode; PLAY PAD in SETTINGS changes it. Not while SAVE/LOAD is open | `FB` or `FA` if START STOP is on, with their own meaning | documented; code |
| C16 | STOP | stops; again: to the start, and All Notes Off; a third time: All Sound Off and the tracks' program changes | `FC`, if START STOP is on | documented; code |
| C17 | SOLO, CHANNEL, ZOOM, LENGTH, TIME | the five green shortcut buttons, named here by their TRACK use. The same buttons are the keypad's black keys (LIVE), velocity, note width and offset (STEP: ZOOM, LENGTH, TIME), and with 2ND COPY, PASTE, DELETE, UNDO and SAVE/LOAD | CC 65 solos a track | documented; code (which is which) |
| C18 | pads 1–16 | by mode: keys and smartpads, steps, tracks, patterns, sequences | track mutes: CC 1–64, or notes 36–99 | documented; code |
| C19 | ENC 1–5 | five assignable encoders, also pressed. They turn the parameters on an effect's page and PC, MSB and LSB on the track options | none | documented; code |
| C20 | touchpad | X and Y, assignable; can play the smartpads | none | documented |

### What each button does in each mode

PLAY, STOP, BPM, FX, 2ND+FX, 2ND+TRACK and 2ND+SAVE/LOAD work the same in all. "Nothing" was read in the code;
"nothing found" means no action turned up.

| ID | Button | LIVE | STEP | TRACK, MUTES | TRACK, PATTERNS | SEQ | Tag |
|---|---|---|---|---|---|---|---|
| B1 | DATA | chord key, repeat gate, scale or custom bank | note, degree, parameter or message | nothing | nothing | cursor | documented; code |
| B2 | 2ND+DATA | nearest related key (CHORD), root (SCALE) | the same, faster | nothing | nothing | nothing | documented; code |
| B3 | CLICK | CUSTOM: empties the note buffer; held + DATA: complexity (CHORD) | plays the note while held | nothing | nothing | chooses | documented; code |
| B4 | pad | 1–8: white keys; 9–16: smartpads | adds or removes a step; twice: accent or glide | mutes or unmutes, in time | selects the pattern, in time | PERFORM: launches, in time. PLAY, LOOP: refused, nothing is shown | documented; code; emulated (the refusal) |
| B5 | 2ND+pad | smartpad, CUSTOM: stores the buffer in it. Others: nothing | mutes the step (NOTE, CHORD) | mutes or unmutes at once | nothing | nothing | documented; code |
| B6 | `<` `>` | octave | page; held: keeps going | bank A–D | patterns 1–16, 17–32 | sequences 1–16, 17–32 | documented; code |
| B7 | 2ND+`<` `>` | **octave, as without 2ND** | rotates the track by a step | nothing | nothing | previous or next entry of the chain that is playing | code; documented (STEP, SEQ) |
| B8 | REC | record | mono or poly | save mute states | nothing | loop the sequence (chain playing) | documented; code |
| B9 | 2ND+REC | hard record | nothing found | nothing found | nothing found | nothing found | documented; code |
| B10 | 2ND+PLAY | HOLD, RELATCH, off | nothing | nothing | nothing | nothing | documented; code |
| B11 | DISP | view | view | view | nothing | view | documented; code |
| B12 | 2ND+DISP | nothing found | player tracking | nothing found | nothing found | nothing found | documented; code |
| B13 | ASSIGN, tapped | nothing | encoder step edit | nothing | nothing | nothing | documented; code |
| B14 | 2ND+LIVE | metronome | metronome | metronome | metronome | metronome | documented |
| B15 | 2ND+STEP | switches the same filter as in STEP | filter (NOTE, CC): DATA visits only what is used | as LIVE | as LIVE | as LIVE | documented (STEP); code; emulated |
| B16 | 2ND+COPY, PASTE, DELETE | the track's contents, at once | the page's steps; COPY and PASTE also + pad | + pad: a track | + pad: a pattern | + pad: a sequence | documented |
| B17 | 2ND+UNDO | undo, again: redo | undo, again: redo | undo, again: redo | undo, again: redo | undo, again: redo | documented; code (every mode) |

### What stays and what springs back

| ID | Kind | Which | Tag |
|---|---|---|---|
| K1 | as long as it is held | TRACK + pad, shortcut or DATA; STEP + pad or DATA; SEQ + pad; LIVE + DATA; ASSIGN + control; the shortcut buttons | documented |
| K2 | until pressed again | REC, DISP, metronome, HOLD and RELATCH (one button, three positions), filter, player tracking, encoder step edit | documented |
| K3 | until something else is chosen | the mode; PERFORM, PLAY or LOOP; the stepmode and the smartpad type, which each track keeps for itself | documented; code (per track) |
| K4 | when 2ND is let go | a tempo set with 2ND+BPM+DATA takes effect | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> live: power on
    off --> boot: control held at power on
    live --> live_armed: REC
    live --> step: STEP
    live --> track: TRACK
    live --> seq: SEQ
    step --> track_patterns: STEP and TRACK
    track --> track_patterns: TRACK and DATA right
    seq --> chain_new_number: click on the last entry
    seq --> chain_menu: click on an entry
    live --> quick: hold TRACK and a shortcut
    live --> fx: FX
    fx --> fx_add: click on an empty slot
    fx --> fx_list: click on an effect
    fx_add --> fx_edit: click
    fx_list --> fx_edit: click
    live --> assign: hold ASSIGN, move a control
    live --> settings: 2ND and FX
    settings --> midi_in: click, also MIDI OUT, CV, MISC, INFO
    midi_in --> setting_edit: click
    settings --> settings_save: click
    live --> track_opt: 2ND and TRACK
    live --> project: 2ND and SAVE/LOAD
    project --> project_name: click
    project --> project_new: click
    project --> project_list: click
```

## States

Paths start from LIVE mode with no page open. Menus remember their cursor, so a path first turns DATA left to the end:
turning further than needed is safe, every list stops there [code]. GENERAL SETTINGS, SETTINGS > SAVE and the track
options are drawn in two rows, but DATA goes round them **clockwise**: the lower row runs from right to left [code].

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `live` | LIVE top left; the mode zone shows the smartpads | (home) | pads and keypad play the current track. DATA: the smartpads' own value. `<` `>`: octave | documented; code; measured, 17 Dec 2026 |
| S2 | `live-armed` | as `live`, with REC lit | REC | stopped: PLAY starts the countdown and then records; playing: records at once, notes as overdub, automation over what was there | documented; code |
| S3 | `live-view` | the chords, repeat speeds or custom pads behind the eight smartpads | DISP | nothing new | documented |
| S4 | `step.note` | STEP; a note name, with velocity, width and offset | STEP+DATA left x4 | DATA: the note. pad: add or remove it. Hold a pad and turn ENC 1–5: that step's values | documented; code; measured, 17 Dec 2026 |
| S5 | `step.chord` | STEP; a chord degree and key | STEP+DATA left x4, STEP+DATA right | DATA: the degree. pad: add or remove the chord | documented; code (the order) |
| S6 | `step.euclid` | STEP; steps and fills | STEP+DATA left x4, STEP+DATA right x2 | fills and steps with the shortcut buttons; 2ND+`<` or `>` rotates. **Replaces the NOTE and CHORD player of this track while it is chosen**, from the moment STEP is let go | documented; code (the order) |
| S7 | `step.effects` | STEP; an effect and its parameter | STEP+DATA left x4, STEP+DATA right x3 | DATA: the parameter. pad: an automation point | documented; code (the order) |
| S8 | `step.cc` | STEP; a CC number and name, also pitch bend, pressure, program change | STEP+DATA left x4, STEP+DATA right x4 | DATA: which message. pad: an automation point | documented; code (the order) |
| S9 | `step-view` | piano roll (NOTE, CHORD), circle (EUCLID) or the automation curve | STEP+DATA left x4, DISP | the same as without it | documented |
| S10 | `track.mutes` | TRACK; lit pads are unmuted tracks of the bank | TRACK | pad: mute or unmute, at the delay set by TRACKMUTE DELAY; 2ND+pad: at once. `<` `>`: bank A to D. An empty track can't be muted | documented; code; measured, 17 Dec 2026 |
| S11 | `track.patterns` | TRACK; a 2 × 8 grid, PATTERN and 1-16 or 17-32. With PTRN off: `PRESS 2ND+TRACK TO ENABLE PATTERNS` | TRACK+DATA right | pad: the pattern. `<` `>`: 1–16, 17–32 | documented; measured 5 Dec 2026 (the message) |
| S12 | `track-view` | the progress of the bank's tracks | TRACK, DISP | DATA: scrolls the banks. Pads flash when a track sends something | documented |
| S13 | `seq.perform` | SEQ; boxes PERFORM, PLAY and LOOP, the chosen one ticked; the chain along the bottom; cursor on PERFORM | SEQ, DATA left x4 | CLICK: the pads launch sequences (the start-up choice) | documented; code; measured, 17 Dec 2026 |
| S14 | `seq.delay` | SEQ; boxes PERFORM, PLAY and LOOP, the chosen one ticked; the chain along the bottom; cursor on the value under PERFORM | SEQ, DATA left x4, DATA right | when a launched sequence takes over | documented; code |
| S15 | `seq.play` | SEQ; boxes PERFORM, PLAY and LOOP, the chosen one ticked; the chain along the bottom; cursor on PLAY | SEQ, DATA left x4, DATA right x2 | CLICK: play the chain once | documented; code |
| S16 | `seq.loop` | SEQ; boxes PERFORM, PLAY and LOOP, the chosen one ticked; the chain along the bottom; cursor on LOOP | SEQ, DATA left x4, DATA right x3 | CLICK: play the chain round and round | documented; code |
| S17 | `seq.chain-entry` | SEQ; boxes PERFORM, PLAY and LOOP, the chosen one ticked; the chain along the bottom; cursor on an entry of the chain | SEQ, DATA left x4, DATA right x4 | only if the chain has one. One more turn for each further entry | documented; code |
| S18 | `seq-chain-add` | SEQ; boxes PERFORM, PLAY and LOOP, the chosen one ticked; the chain along the bottom; cursor on the last cell, `...` | SEQ, DATA right to the end | with an empty chain, the only cell | documented; code |
| S19 | `seq-view` | the tracks in use, by sequence | SEQ, DISP | nothing | documented |
| S20 | `seq-delay` | the value under PERFORM highlighted | SEQ, DATA left x4, DATA right, CLICK | INST, BEAT, 1 to 8 BAR, FULL | documented; code |
| S21 | `chain-new-number` | SET SEQ NUMBER | SEQ, DATA right to the end, CLICK | the sequence to add, 1–32 | documented; code |
| S22 | `chain-new-length` | SET SEQ LENGTH, and the sequence's full length in bars | SEQ, DATA right to the end, CLICK, CLICK | 1 to 64 bars, or 1/4, 2/4, 3/4 of one | documented; code |
| S23 | `chain-menu.move` | a list over the chain entry, MOVE... highlighted | SEQ, DATA left x4, DATA right x4, CLICK | the chain needs an entry, and the cursor must be on it | code; documented (that entries can be moved, deleted and changed) |
| S24 | `chain-menu.delete` | a list over the chain entry, DELETE... highlighted | SEQ, DATA left x4, DATA right x4, CLICK, DATA to page | the chain needs an entry, and the cursor must be on it | code; documented (that entries can be moved, deleted and changed) |
| S25 | `chain-menu.number` | a list over the chain entry, SEQ NUMBER... highlighted | SEQ, DATA left x4, DATA right x4, CLICK, DATA to page | the chain needs an entry, and the cursor must be on it | code; documented (that entries can be moved, deleted and changed) |
| S26 | `chain-menu.length` | a list over the chain entry, SEQ LENGTH... highlighted | SEQ, DATA left x4, DATA right x4, CLICK, DATA to page | the chain needs an entry, and the cursor must be on it | code; documented (that entries can be moved, deleted and changed) |
| S27 | `chain-menu.exit` | a list over the chain entry, EXIT... highlighted | SEQ, DATA left x4, DATA right x4, CLICK, DATA to page | the chain needs an entry, and the cursor must be on it | code; documented (that entries can be moved, deleted and changed) |
| S28 | `chain-move` | PLEASE SELECT A NEW POSITION FOR THE SEQ | SEQ, DATA left x4, DATA right x4, CLICK, CLICK | DATA: moves the entry, at once | code |
| S29 | `chain-number` | PLEASE SELECT A NEW SEQUENCE NUMBER | SEQ, DATA left x4, DATA right x4, CLICK, DATA to page, CLICK | another sequence for this entry | code |
| S30 | `chain-length` | PLEASE SELECT A NEW SEQUENCE LENGTH | SEQ, DATA left x4, DATA right x4, CLICK, DATA to page, CLICK | another length for this entry | code |
| S31 | `quick.solo` | SOLO BANK A to D; only while held | TRACK+SOLO | pad: solo that track; `<` `>`: bank | documented; code |
| S32 | `quick.channel` | the output (CV, MIDI A, MIDI B, USB, or the master transpose sign) and CHANNEL; only while held | TRACK+CHANNEL | DATA: channel; CLICK held + DATA: output; ENC 1: CV, ENC 2: the MIDI A channel | documented; code |
| S33 | `quick.zoom` | ZOOM and the number of steps; only while held | TRACK+ZOOM | DATA, or pads 1–7: /4, /2, x1, x2, x4, x8, x16 | documented; code |
| S34 | `quick.length` | BARS and the number of steps; only while held | TRACK+LENGTH | DATA, or pads 1–16: bars; CLICK held + DATA: by steps. In STEP mode `>` doubles the track and its notes, `<` halves it | documented; code |
| S35 | `quick.time` | TIME SIG; only while held | TRACK+TIME | DATA: the upper number; CLICK held + DATA: the lower | documented; code |
| S36 | `fx.slot-1` | EFFECT MANAGER: five boxes, the first highlighted | FX, DATA left x4 | always the quantizer | documented; code; measured, 17 Dec 2026 |
| S37 | `fx.slot-2` | EFFECT MANAGER: five boxes, number 2 highlighted | FX, DATA left x4, DATA right | empty, or one effect | documented; code |
| S38 | `fx.slot-3` | EFFECT MANAGER: five boxes, number 3 highlighted | FX, DATA left x4, DATA right x2 | empty, or one effect | documented; code |
| S39 | `fx.slot-4` | EFFECT MANAGER: five boxes, number 4 highlighted | FX, DATA left x4, DATA right x3 | empty, or one effect | documented; code |
| S40 | `fx.slot-5` | EFFECT MANAGER: five boxes, number 5 highlighted | FX, DATA left x4, DATA right x4 | empty, or one effect | documented; code |
| S41 | `fx-add` | FX SELECTION, opened from an empty slot: one of the effects highlighted | FX, DATA left x4, DATA right, CLICK | arpeggiator, harmonizer, swing, randomizer, delay, equalizer, scale, note2cc, bpm, chance, LFO (one row here for all) | documented; code |
| S42 | `fx-add-exit` | the same, the last line, EXIT... | FX, DATA left x4, DATA right, CLICK, DATA right to the end |  | code |
| S43 | `fx-list.edit` | FX SELECTION, opened from a slot that holds an effect: EDIT FX... highlighted | FX, DATA left x4, DATA right, CLICK |  | code |
| S44 | `fx-list.delete` | the same, DELETE FX highlighted | FX, DATA left x4, DATA right, CLICK, DATA to page |  | code |
| S45 | `fx-list.effects` | the same, one of the effects highlighted | FX, DATA left x4, DATA right, CLICK, DATA to page | the same effects, to replace the one there | code |
| S46 | `fx-list-exit` | the same, the last line, EXIT... | FX, DATA left x4, DATA right, CLICK, DATA right to the end |  | code |
| S47 | `fx-edit` | the effect's name and EDIT, with two (BPM) to six parameters | FX, DATA left x4, CLICK | ENC 1–5: the parameters. LFO has a sixth, OFFSET: DATA swaps it in; DATA does nothing on the other effects. An effect with ENABLE off is greyed | documented; code; emulated (DATA) |
| S48 | `assign.midi-cc` | ASSIGN ENCODER 1 TO... (or the control you moved), MIDI CC highlighted | ASSIGN+ENC 1 |  | documented; code |
| S49 | `assign.effect-param` | the same, EFFECT PARAM highlighted | ASSIGN+ENC 1, DATA to page |  | documented; code |
| S50 | `assign.effect-master` | the same, EFFECT MASTER highlighted | ASSIGN+ENC 1, DATA to page |  | documented; code |
| S51 | `assign.remove` | the same, REMOVE ASSIGN highlighted | ASSIGN+ENC 1, DATA to page | listed only if the control has an assignment | code |
| S52 | `assign.cancel` | the same, CANCEL... highlighted | ASSIGN+ENC 1, DATA to page | the last line; one turn fewer if REMOVE ASSIGN isn't listed | documented; code |
| S53 | `assign-pad.midi-cc` | ASSIGN and the touchpad's axis, MIDI CC highlighted | ASSIGN+touchpad |  | documented; code |
| S54 | `assign-pad.effect-param` | ASSIGN and the touchpad's axis, EFFECT PARAM highlighted | ASSIGN+touchpad, DATA to page |  | documented; code |
| S55 | `assign-pad.smartpads` | ASSIGN and the touchpad's axis, SMARTPADS highlighted | ASSIGN+touchpad, DATA to page |  | documented; code |
| S56 | `assign-pad.remove` | ASSIGN and the touchpad's axis, REMOVE ASSIGN highlighted | ASSIGN+touchpad, DATA to page | listed only if the axis has an assignment | code |
| S57 | `assign-pad.cancel` | ASSIGN and the touchpad's axis, CANCEL... highlighted | ASSIGN+touchpad, DATA to page | the last line; one turn fewer if REMOVE ASSIGN isn't listed | documented; code |
| S58 | `assign-cc` | SELECT A CC MESSAGE... | ASSIGN+ENC 1, CLICK | CC 0–119, pitch bend, pressure, program change; 2ND+DATA is faster. Last line BACK... | documented; code |
| S60 | `assign-effect` | SELECT AN EFFECT..., the current track named on the left | ASSIGN+ENC 1, DATA to page, CLICK | Last line BACK... | documented; code; emulated |
| S61 | `assign-param` | SELECT A PARAMETER... | ASSIGN+ENC 1, DATA to page, CLICK, CLICK | Last line BACK... | documented; code; emulated |
| S62 | `assign-master` | SELECT AN EFFECT... | ASSIGN+ENC 1, DATA to page, CLICK | quantizer, scale, scale key, chance, mute probability, swing, for all tracks at once. No BACK... line | documented; code |
| S63 | `assign-octave` | TOUCHPAD OCTAVE RANGE... | ASSIGN+touchpad, DATA to page, CLICK | 1 to 4 octaves | documented; code |
| S64 | `assign-y-axis` | Y AXIS ASSIGNATION... | ASSIGN+touchpad, DATA to page, CLICK, CLICK | velocity, pressure, pitch, modulation | documented; code |
| S65 | `settings.midi-in` | GENERAL SETTINGS: six boxes, MIDI IN highlighted | 2ND+FX, DATA left x5 |  | documented; code (the order); measured, 17 Dec 2026 (GENERAL SETTINGS reached) |
| S66 | `settings.midi-out` | GENERAL SETTINGS: six boxes, MIDI OUT highlighted | 2ND+FX, DATA left x5, DATA right |  | documented; code (the order) |
| S67 | `settings.cv-pedal` | GENERAL SETTINGS: six boxes, CV/PEDAL highlighted | 2ND+FX, DATA left x5, DATA right x2 |  | documented; code (the order) |
| S68 | `settings.misc` | GENERAL SETTINGS: six boxes, MISC highlighted | 2ND+FX, DATA left x5, DATA right x3 |  | documented; code (the order) |
| S69 | `settings.info` | GENERAL SETTINGS: six boxes, INFO highlighted | 2ND+FX, DATA left x5, DATA right x4 |  | documented; code (the order) |
| S70 | `settings.save` | GENERAL SETTINGS: six boxes, SAVE highlighted | 2ND+FX, DATA left x5, DATA right x5 |  | documented; code (the order) |
| S71 | `midi-in.pyramidi` | MIDI IN SETTINGS: the first line, PYRAMIDI | 2ND+FX, DATA left x5, CLICK | channel 1–16, off: where remote control is listened for (N1) | documented |
| S72 | `midi-in.assign-note` | MIDI IN SETTINGS: ASSIGN NOTE TO | 2ND+FX, DATA left x5, CLICK, DATA to page | keypad, smartpad, smartpad white, master transpose, off: what received notes do | documented; code |
| S73 | `midi-in.transpose-note` | MIDI IN SETTINGS: TRANSPOSE NOTE | 2ND+FX, DATA left x5, CLICK, DATA to page | C-1 to G9: the note for no transposition | documented |
| S74 | `midi-in.omni` | MIDI IN SETTINGS: OMNI MODE | 2ND+FX, DATA left x5, CLICK, DATA to page | multitrack off, bank A to D, or one channel only | documented; code |
| S75 | `midi-in.clock-sync` | MIDI IN SETTINGS: CLOCK SYNC | 2ND+FX, DATA left x5, CLICK, DATA to page | --, ON | documented; measured 29 Nov 2026 (ON follows a clock) |
| S76 | `midi-in.start-stop` | MIDI IN SETTINGS: START/STOP | 2ND+FX, DATA left x5, CLICK, DATA to page | --, ON | documented; measured 29 Nov 2026 (ON follows Start and Stop) |
| S77 | `midi-in.usb-clock-sync` | MIDI IN SETTINGS: USB CLOCK SYNC | 2ND+FX, DATA left x5, CLICK, DATA to page | --, ON | documented |
| S78 | `midi-in.cc-messages` | MIDI IN SETTINGS: CC MESSAGES | 2ND+FX, DATA left x5, CLICK, DATA to page | --, ON | documented |
| S79 | `midi-in.pitchbend` | MIDI IN SETTINGS: PITCHBEND | 2ND+FX, DATA left x5, CLICK, DATA to page | --, ON | documented |
| S80 | `midi-in.pressure` | MIDI IN SETTINGS: PRESSURE | 2ND+FX, DATA left x5, CLICK, DATA to page | --, ON | documented |
| S81 | `midi-in.prog-change` | MIDI IN SETTINGS: PROG CHANGE | 2ND+FX, DATA left x5, CLICK, DATA to page | --, ON | documented |
| S82 | `midi-in.transmit-sysex` | MIDI IN SETTINGS: TRANSMIT SYSEX | 2ND+FX, DATA left x5, CLICK, DATA to page | off, MIDI A, MIDI B, MIDI AB | documented |
| S83 | `midi-in.midi-echo` | MIDI IN SETTINGS: MIDI ECHO | 2ND+FX, DATA left x5, CLICK, DATA to page | allow echo, stop echo, auto MIDI A, auto MIDI B | documented |
| S84 | `midi-in.clock-timeout` | MIDI IN SETTINGS: CLOCK TIMEOUT | 2ND+FX, DATA left x5, CLICK, DATA to page | short (2 s), long (10 s) | documented |
| S85 | `midi-out.a-mode` | MIDI OUT SETTINGS: the first line, MIDI A MODE | 2ND+FX, DATA left x5, DATA right, CLICK | out, thru, out+thru, off, TURBO MIDI x2, x4, x5, x6.7 | documented |
| S86 | `midi-out.a-sync` | MIDI OUT SETTINGS: MIDI A SYNC | 2ND+FX, DATA left x5, DATA right, CLICK, DATA to page | --, send | documented |
| S87 | `midi-out.a-start-stop` | MIDI OUT SETTINGS: MIDI A STRT/STOP | 2ND+FX, DATA left x5, DATA right, CLICK, DATA to page | --, send | documented |
| S88 | `midi-out.b-mode` | MIDI OUT SETTINGS: MIDI B MODE | 2ND+FX, DATA left x5, DATA right, CLICK, DATA to page | out, thru, out+thru, off | documented |
| S89 | `midi-out.b-sync` | MIDI OUT SETTINGS: MIDI B SYNC | 2ND+FX, DATA left x5, DATA right, CLICK, DATA to page | --, send | documented |
| S90 | `midi-out.b-start-stop` | MIDI OUT SETTINGS: MIDI B STRT/STOP | 2ND+FX, DATA left x5, DATA right, CLICK, DATA to page | --, send | documented |
| S91 | `midi-out.usb-sync` | MIDI OUT SETTINGS: USB SYNC | 2ND+FX, DATA left x5, DATA right, CLICK, DATA to page | --, send | documented |
| S92 | `midi-out.usb-start-stop` | MIDI OUT SETTINGS: USB STRT/STOP | 2ND+FX, DATA left x5, DATA right, CLICK, DATA to page | --, send | documented |
| S93 | `midi-out.sync-stop` | MIDI OUT SETTINGS: SYNC STOP | 2ND+FX, DATA left x5, DATA right, CLICK, DATA to page | mute clock, send clock: while stopped | documented; code |
| S94 | `midi-out.sync-load` | MIDI OUT SETTINGS: SYNC LOAD | 2ND+FX, DATA left x5, DATA right, CLICK, DATA to page | mute clock, send clock: while a project loads | documented; code |
| S95 | `cv-pedal.cv-in-mode` | CV/PEDAL SETTINGS: the first line, CV IN MODE | 2ND+FX, DATA left x5, DATA right x2, CLICK | off, CV/gate, mono assign, stereo assign, clock, clock+stop | documented |
| S96 | `cv-pedal.cv-in-note` | CV/PEDAL SETTINGS: CV IN 1V NOTE | 2ND+FX, DATA left x5, DATA right x2, CLICK, DATA to page | C0 to F3#; the v3.2 guide prints C1# | documented; code; emulated (the range) |
| S97 | `cv-pedal.cv-in-type` | CV/PEDAL SETTINGS: CV IN TYPE | 2ND+FX, DATA left x5, DATA right x2, CLICK, DATA to page | volt/octave, hertz/volt | documented |
| S98 | `cv-pedal.cv-in-fine` | CV/PEDAL SETTINGS: CV IN FINE | 2ND+FX, DATA left x5, DATA right x2, CLICK, DATA to page | -100 to +100 mV | documented |
| S99 | `cv-pedal.follow-track` | CV/PEDAL SETTINGS: FOLLOW TRACK | 2ND+FX, DATA left x5, DATA right x2, CLICK, DATA to page | active track, TR01A to TR16A | documented |
| S100 | `cv-pedal.cv-out-note` | CV/PEDAL SETTINGS: CV OUT 1V NOTE | 2ND+FX, DATA left x5, DATA right x2, CLICK, DATA to page | C1 to F5#; the v3.2 guide prints C1# | documented; code; emulated (the range) |
| S101 | `cv-pedal.cv-out-type` | CV/PEDAL SETTINGS: CV OUT TYPE | 2ND+FX, DATA left x5, DATA right x2, CLICK, DATA to page | volt/octave, hertz/volt, 1.2, 0.32 or 0.5 V/octave | documented |
| S102 | `cv-pedal.cv-out-fine` | CV/PEDAL SETTINGS: CV OUT FINE | 2ND+FX, DATA left x5, DATA right x2, CLICK, DATA to page | -100 to +100 mV | documented |
| S103 | `cv-pedal.gate-polarity` | CV/PEDAL SETTINGS: GATE POLARITY | 2ND+FX, DATA left x5, DATA right x2, CLICK, DATA to page | active 5V, active 0V | documented |
| S104 | `cv-pedal.env-out` | CV/PEDAL SETTINGS: ASSIGN ENV OUT | 2ND+FX, DATA left x5, DATA right x2, CLICK, DATA to page | --, velocity, pitchbend, pressure, modulation, DIN sync, start, DIN sync/start, metronome | documented |
| S105 | `cv-pedal.din-sync` | CV/PEDAL SETTINGS: DIN SYNC | 2ND+FX, DATA left x5, DATA right x2, CLICK, DATA to page | --, sync 1, 2, 4, 8, 12, 16, 24, 48, 96 | documented |
| S106 | `cv-pedal.send-din-sync` | CV/PEDAL SETTINGS: SEND DIN SYNC | 2ND+FX, DATA left x5, DATA right x2, CLICK, DATA to page | always, play only | documented |
| S107 | `cv-pedal.pedal-hot` | CV/PEDAL SETTINGS: PEDAL HOT | 2ND+FX, DATA left x5, DATA right x2, CLICK, DATA to page | rec, hard rec, play/pause, play/stop, previous or next track, previous or next seq, tap tempo, clock sync, freeze seq, undo/redo | documented |
| S108 | `cv-pedal.pedal-cold` | CV/PEDAL SETTINGS: PEDAL COLD | 2ND+FX, DATA left x5, DATA right x2, CLICK, DATA to page | the same list, for the second switch of a double pedal | documented |
| S109 | `cv-pedal.input-sync` | CV/PEDAL SETTINGS: INPUT SYNC | 2ND+FX, DATA left x5, DATA right x2, CLICK, DATA to page | 1, 2, 4, 8, 12, 16, 24, 48 PPQN; 1–3 beat; 1–4 bar | documented; code (12 PPQN) |
| S110 | `misc.live-looper` | MISC SETTINGS: the first line, LIVE LOOPER | 2ND+FX, DATA left x5, DATA right x3, CLICK | --, beat, 1 to 8 bar: the second REC sets the track's length | documented |
| S111 | `misc.signature` | MISC SETTINGS: SIGNATURE | 2ND+FX, DATA left x5, DATA right x3, CLICK, DATA to page | polyrhythms, polymeters | documented |
| S112 | `misc.double-tap` | MISC SETTINGS: DOUBLE TAP MODE | 2ND+FX, DATA left x5, DATA right x3, CLICK, DATA to page | velocity, glide | documented |
| S113 | `misc.rec-countdown` | MISC SETTINGS: REC COUNTDOWN | 2ND+FX, DATA left x5, DATA right x3, CLICK, DATA to page | --, 1 to 4 bar | documented |
| S114 | `misc.metronome-ch` | MISC SETTINGS: METRONOME CH | 2ND+FX, DATA left x5, DATA right x3, CLICK, DATA to page | current track, or a channel of MIDI A, MIDI B or USB | documented |
| S115 | `misc.metronome-note` | MISC SETTINGS: METRONOME NOTE | 2ND+FX, DATA left x5, DATA right x3, CLICK, DATA to page | C-1 to G9 | documented |
| S116 | `misc.learn-notes` | MISC SETTINGS: LEARN NOTES | 2ND+FX, DATA left x5, DATA right x3, CLICK, DATA to page | --, MIDI in, MIDI in+live | documented |
| S117 | `misc.cc-assign` | MISC SETTINGS: CC ASSIGN | 2ND+FX, DATA left x5, DATA right x3, CLICK, DATA to page | --, autorec on: turning a newly assigned encoder writes a message into the track | documented; code |
| S118 | `misc.play-pad` | MISC SETTINGS: PLAY PAD | 2ND+FX, DATA left x5, DATA right x3, CLICK, DATA to page | play/pause, play/restart, play/mute, restart 1/16, 1/8, beat, bar | documented |
| S119 | `misc.trackmute-delay` | MISC SETTINGS: TRACKMUTE DELAY | 2ND+FX, DATA left x5, DATA right x3, CLICK, DATA to page | seq perform, instant, beat, 1 to 8 bar | documented |
| S120 | `misc.pattern-delay` | MISC SETTINGS: PATTERN DELAY | 2ND+FX, DATA left x5, DATA right x3, CLICK, DATA to page | seq perform, instant, beat, 1 to 8 bar | documented |
| S121 | `misc.auto-pattern` | MISC SETTINGS: AUTO PATTERN | 2ND+FX, DATA left x5, DATA right x3, CLICK, DATA to page | --, at new seq | documented |
| S122 | `misc.default-step` | MISC SETTINGS: DEFAULT STEP | 2ND+FX, DATA left x5, DATA right x3, CLICK, DATA to page | ASSIGN OFF, ASSIGN OFF+DISP, ASSIGN ON: how STEP mode opens | documented; code (OFF+DISP) |
| S123 | `misc.default-track` | MISC SETTINGS: DEFAULT TRACK | 2ND+FX, DATA left x5, DATA right x3, CLICK, DATA to page | free, relatch, trig | documented |
| S124 | `misc.default-zoom` | MISC SETTINGS: DEFAULT ZOOM | 2ND+FX, DATA left x5, DATA right x3, CLICK, DATA to page | /4 to x16 | documented |
| S125 | `misc.default-length` | MISC SETTINGS: DEFAULT LENGTH | 2ND+FX, DATA left x5, DATA right x3, CLICK, DATA to page | 1 to 64 bar | documented |
| S126 | `misc.default-ts-l` | MISC SETTINGS: DEFAULT TS L | 2ND+FX, DATA left x5, DATA right x3, CLICK, DATA to page | 1 to 24 | documented |
| S127 | `misc.default-ts-r` | MISC SETTINGS: DEFAULT TS R | 2ND+FX, DATA left x5, DATA right x3, CLICK, DATA to page | /1, /2, /4, /8, /16 | documented |
| S128 | `misc.default-perform` | MISC SETTINGS: DEFAULT PERFORM | 2ND+FX, DATA left x5, DATA right x3, CLICK, DATA to page | inst, beat, 1 to 8 bar | documented |
| S129 | `misc.default-quant` | MISC SETTINGS: DEFAULT QUANT | 2ND+FX, DATA left x5, DATA right x3, CLICK, DATA to page | off, 1/4 to 1/96 | documented |
| S130 | `misc.play-at-startup` | MISC SETTINGS: PLAY AT STARTUP | 2ND+FX, DATA left x5, DATA right x3, CLICK, DATA to page | yes, no: **yes starts playback by itself** | documented |
| S131 | `misc.popup-assign` | MISC SETTINGS: POPUP ASSIGN | 2ND+FX, DATA left x5, DATA right x3, CLICK, DATA to page | click, rotate+click | documented |
| S132 | `misc.assign-type` | MISC SETTINGS: ASSIGN TYPE | 2ND+FX, DATA left x5, DATA right x3, CLICK, DATA to page | per track, per project | documented |
| S133 | `misc.touchpad` | MISC SETTINGS: TOUCHPAD | 2ND+FX, DATA left x5, DATA right x3, CLICK, DATA to page | --, ON | documented |
| S134 | `misc.touchpad-relatch` | MISC SETTINGS: TOUCHPAD RLTCH | 2ND+FX, DATA left x5, DATA right x3, CLICK, DATA to page | no relatch, 0 to 127 | documented |
| S135 | `misc.usb` | MISC SETTINGS: USB | 2ND+FX, DATA left x5, DATA right x3, CLICK, DATA to page | --, ON: the USB output | documented |
| S136 | `misc.autoload` | MISC SETTINGS: AUTOLOAD | 2ND+FX, DATA left x5, DATA right x3, CLICK, DATA to page | --, last saved, last loaded project | documented |
| S137 | `misc.load-definition` | MISC SETTINGS: LOAD DEFINITION | 2ND+FX, DATA left x5, DATA right x3, CLICK, DATA to page | --, on, filter CC, filter CC+note, filter note | documented; code |
| S138 | `misc.sync-transpose` | MISC SETTINGS: SYNC TRANSPOSE | 2ND+FX, DATA left x5, DATA right x3, CLICK, DATA to page | --, 1 beat, 2 beat, 1 bar, 2 bar, 4 bar | code |
| S139 | `misc.led-brightness` | MISC SETTINGS: LED BRIGHTNESS | 2ND+FX, DATA left x5, DATA right x3, CLICK, DATA to page | default, show led stop, night mode | documented |
| S140 | `misc.accelerometer` | MISC SETTINGS: ACCELEROMETER | 2ND+FX, DATA left x5, DATA right x3, CLICK, DATA to page | --, ON; only listed if the unit's hardware version byte is below 0x85, the units with a tilt sensor | code; emulated; inferred (the sensor) |
| S141 | `info.versions` | INFORMATIONS, or the monitor's name: the first line, HARDWARE, PYRAOS VERSION, USED MEMORY | 2ND+FX, DATA left x5, DATA right x4, CLICK | nothing | documented; code (memory) |
| S142 | `info.analog-in` | INFORMATIONS, or the monitor's name: ANALOG IN | 2ND+FX, DATA left x5, DATA right x4, CLICK, DATA to page | nothing | documented |
| S143 | `info.analog-out` | INFORMATIONS, or the monitor's name: ANALOG OUT | 2ND+FX, DATA left x5, DATA right x4, CLICK, DATA to page | nothing | documented |
| S144 | `info.midi-in` | INFORMATIONS, or the monitor's name: MIDI IN | 2ND+FX, DATA left x5, DATA right x4, CLICK, DATA to page | nothing; lists what arrives | documented |
| S145 | `info.midi-out-a` | INFORMATIONS, or the monitor's name: MIDI OUT A | 2ND+FX, DATA left x5, DATA right x4, CLICK, DATA to page | nothing; lists what leaves | documented |
| S146 | `info.midi-out-b` | INFORMATIONS, or the monitor's name: MIDI OUT B | 2ND+FX, DATA left x5, DATA right x4, CLICK, DATA to page | nothing | documented |
| S147 | `info.midi-out-usb` | INFORMATIONS, or the monitor's name: MIDI OUT USB | 2ND+FX, DATA left x5, DATA right x4, CLICK, DATA to page | nothing | documented |
| S148 | `setting-edit` | the value highlighted instead of the line | 2ND+FX, DATA left x5, CLICK, CLICK | DATA changes the value, and it acts at once; kept after power-off only by SAVE SETTINGS | code; measured 29 Nov 2026 (the loss at power-off) |
| S149 | `settings-save.settings` | four boxes, SAVE SETTINGS highlighted (top left) | 2ND+FX, DATA left x5, DATA right x5, CLICK | CLICK does it **at once, with no question**, and closes SETTINGS | code; documented (the functions) |
| S150 | `settings-save.tracks` | four boxes, SAVE TRACKS INFO highlighted (top right) | 2ND+FX, DATA left x5, DATA right x5, CLICK, DATA to page | CLICK does it **at once, with no question**, and closes SETTINGS | code; documented (the functions) |
| S151 | `settings-save.reset-tracks` | four boxes, RESET TRACKS INFO highlighted (bottom right) | 2ND+FX, DATA left x5, DATA right x5, CLICK, DATA to page | CLICK does it **at once, with no question**, and closes SETTINGS | code; documented (the functions) |
| S152 | `settings-save.reset-settings` | four boxes, RESET SETTINGS highlighted (bottom left) | 2ND+FX, DATA left x5, DATA right x5, CLICK, DATA to page | CLICK does it **at once, with no question**, and closes SETTINGS | code; documented (the functions) |
| S153 | `track-opt.name` | six small boxes in the mode zone, NAME highlighted; PC, MSB, LSB below | 2ND+TRACK, DATA left x5 | opens the name editor | documented; code |
| S154 | `track-opt.call` | six small boxes in the mode zone, CALL highlighted; PC, MSB, LSB below | 2ND+TRACK, DATA left x5, DATA right | takes name, channel and output from a definition file on the card; nothing happens without one | documented; code |
| S155 | `track-opt.cons` | six small boxes in the mode zone, CONS highlighted; PC, MSB, LSB below | 2ND+TRACK, DATA left x5, DATA right x2 | writes the track's effects into its notes; not from a track whose time signature isn't 4/4 | documented; code (4/4) |
| S156 | `track-opt.run` | six small boxes in the mode zone, RUN highlighted; PC, MSB, LSB below | 2ND+TRACK, DATA left x5, DATA right x3 | CLICK: free, trig, relatch | documented; code (the order) |
| S157 | `track-opt.trsp` | six small boxes in the mode zone, TRSP highlighted; PC, MSB, LSB below | 2ND+TRACK, DATA left x5, DATA right x4 | CLICK: follow the master transpose track, on or off | documented; code |
| S158 | `track-opt.ptrn` | six small boxes in the mode zone, PTRN highlighted; PC, MSB, LSB below | 2ND+TRACK, DATA left x5, DATA right x5 | CLICK: patterns on or off | documented; code |
| S159 | `track-name` | TRACK NAME..., NAME: and an alphabet; SPACE CANCEL SAVE on the last row | 2ND+TRACK, DATA left x5, CLICK | DATA: along; 2ND+DATA: up and down; CLICK: types | documented; measured 5 Dec 2026 (the way in) |
| S160 | `track-call` | a list of up to 16 instruments, `...` for a free place | 2ND+TRACK, DATA left x5, DATA right, CLICK |  | documented |
| S161 | `track-cons` | CHOOSE A DESTINATION TRACK: a grid of tracks, the cursor on the current one | 2ND+TRACK, DATA left x5, DATA right x2, CLICK | the destination: an empty track or the current one; CLICK on any other does nothing | documented; code; emulated |
| S162 | `project.save` | SAVE/LOAD: the project's name, four boxes, SAVE highlighted | 2ND+SAVE/LOAD | the page always opens here. Saves under the name shown, after copying the old version to BACKUP; `:::` means no name yet | documented; code (the order, the `:::`); measured, 17 Dec 2026 (SAVE/LOAD reached) |
| S163 | `project.save-as` | SAVE/LOAD: the project's name, four boxes, SAVE AS highlighted | 2ND+SAVE/LOAD, DATA right |  | documented; code (the order, the `:::`) |
| S164 | `project.new` | SAVE/LOAD: the project's name, four boxes, NEW highlighted | 2ND+SAVE/LOAD, DATA right x2 |  | documented; code (the order, the `:::`) |
| S165 | `project.load` | SAVE/LOAD: the project's name, four boxes, LOAD highlighted | 2ND+SAVE/LOAD, DATA right x3 |  | documented; code (the order, the `:::`) |
| S166 | `project-name` | SAVE AS..., NAME: and an alphabet; SPACE CANCEL SAVE on the last row | 2ND+SAVE/LOAD, DATA right, CLICK | as in `track-name` | documented; code |
| S167 | `project-new.no` | on the NEW box: DO IT!, NO highlighted | 2ND+SAVE/LOAD, DATA right x2, CLICK |  | code |
| S168 | `project-new.yes` | the same, YES highlighted | 2ND+SAVE/LOAD, DATA right x2, CLICK, DATA right |  | code |
| S169 | `project-list` | LOAD A PROJECT: the card's projects, then BACK... | 2ND+SAVE/LOAD, DATA right x3, CLICK |  | documented; code |
| S170 | `doodle` | whatever was there; a finger on the touchpad draws on it | LIVE+STEP+TRACK+SEQ | nothing | code |
| S171 | `error-box` | SAVE FAILED, LOAD FAILED or DELETE FAIL, ERROR n, PRESS MENU ENCODER | unknown | shows when the card can't be read or written | code |
| S172 | `crash` | BUG REPORT PLEASE CONTACT US, LAST ACTIONS:, PRESS MENU ENCODER | unknown | a check inside PyraOS failed, for instance on a damaged project file | code |
| S173 | `boot.update` | the version, after a few seconds | power-on: CLICK | needs `PyraOs.bin` on the card, see [boot and firmware](boot-and-firmware.md) | documented |
| S174 | `boot.calibration` | CALIBRATION and the note for 1 to 5 V; at the end SAVED, PLEASE RESTART PYRAMID | power-on: ENC 5 | DATA: trim the voltage on CV OUT; CLICK: next | documented; code |
| S175 | `boot.self-test` | one instruction after another | power-on: ENC 1 | the steps are in [boot and firmware](boot-and-firmware.md). ENC 2, 3 or 4 start further on | code |

### Messages

| ID | Text | Why | Tag |
|---|---|---|---|
| G1 | PRESS 2ND+TRACK TO ENABLE PATTERNS | patterns were opened on a track with PTRN off | measured 5 Dec 2026; code |
| G2 | PLEASE INSERT SD CARD, SD CARD LOCKED | SAVE/LOAD without a card, or with a locked one | code |
| G3 | NAME ALREADY EXISTS | SAVE AS with a name that is on the card | code |
| G4 | SEQUENCE SELECT DISABLED WHEN ... ARE SELECTED | in the program, but nothing was found that shows it: with PLAY or LOOP chosen a sequence pad is refused without a word | code; emulated |
| G5 | RECORD IS DISABLE (sic), with the reason | REC on a track in EUCLID stepmode (THIS TRACK IS IN EUCLID STEPMODE), or with HOLD or RELATCH on (THIS TRACK USES HOLD OR RELATCH) | code; emulated |
| G6 | TRACK LENGTH, or ZOOM, NOT AVAILABLE IN THIS STEP-MODE | TRACK+LENGTH or TRACK+ZOOM on a EUCLID track | code; emulated |
| G8 | NOTE WIDTH, or NOTE OFFSET, AVAILABLE IN ... STEPMODES ONLY | LENGTH or TIME held in EFFECTS or CC | code; emulated |
| G7 | NOTHING TO UNDO, UNDO DISABLED | 2ND+UNDO | code; when the second one shows isn't known |

### Where 4.03 differs from the v3.2 guide

| ID | Where | What | Tag |
|---|---|---|---|
| V1 | SETTINGS > MISC | SYNC TRANSPOSE; ACCELEROMETER, on some units (S140); LOAD DEFINITION has its line here (the guide has it only in its chapter on definition files) | code |
| V2 | SETTINGS > MISC > DEFAULT STEP | ASSIGN OFF+DISP | code |
| V3 | SETTINGS > CV/PEDAL > INPUT SYNC | 12 PPQN | code |
| V4 | SETTINGS > INFO | USED MEMORY | code |
| V5 | SETTINGS > SAVE | the last two boxes read RESET TRACKS INFO and RESET SETTINGS; the guide calls them DEFAULT TRACKS and DEFAULT SETTINGS | code; documented (the old names) |
| V6 | settings with an off position | most show `--` instead of OFF; SYNC STOP and SYNC LOAD show MUTE CLOCK | code |
| V7 | halving and doubling the tempo | **BPM**+`<` and BPM+`>`, in all four modes. The guide says 2ND+`<` or `>`, which never touched the tempo | code; emulated |
| V8 | TRACK pressed twice quickly | stays in MUTES; the guide says it opens PATTERNS. Use TRACK+DATA or STEP+TRACK | code; emulated; documented (the guide) |
| V9 | SEQ+pad | jumps with PLAY or LOOP chosen too; the guide asks for PERFORM | code; emulated (PLAY) |
| V10 | the smartpad types | in the order CHORD, REPEAT, SCALE, CUSTOM, stopping at both ends | code; emulated |

## Moves

### Leaving a page

Read in the code, page by page; the guide agrees where it says anything. The mode you return to is the one the page
was opened from.

| ID | Button | FX | ASSIGN | SETTINGS | Track options | SAVE/LOAD | Tag |
|---|---|---|---|---|---|---|---|
| L1 | 2ND | nothing | nothing | to the mode | `track-name`, `track-cons`: nothing; else to the mode | first page: to the mode; NEW question, name and list: nothing | documented; code; emulated |
| L2 | FX | manager: to the mode; deeper: to the manager | to FX | first page: to the mode; deeper: one level up | to FX | to the mode, when let go | documented; code |
| L3 | BPM | to the mode | to the mode | to the mode | to the mode | to the mode, when let go | documented; code |
| L4 | LIVE, STEP, TRACK, SEQ | to that mode | to that mode | to that mode | to that mode | **to the mode you came from**, when let go | code |
| L5 | DISP | nothing | nothing | nothing | to the mode; from `track-name` with its view on | to the mode, when let go | code |
| L6 | ASSIGN | nothing | to the mode | nothing | nothing | to the mode, when let go | code |
| L7 | pads, `<` `>` | act on the mode behind | act on the mode behind | act on the mode behind | act on the mode behind | pads and `<`: nothing. `>`: to the mode | documented (FX); code |
| L8 | PLAY, STOP, REC | work | work | work | work | only close the page | documented (FX); code |

### All moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `live` | AUTOLOAD off. With it on, the last project loads, in **the mode it was saved in**; PLAY AT STARTUP may start it | none | code; documented (the settings) |
| M2 | `off` | power-on: FX | `live` | **erases the saved settings and the CV calibration at once, without asking** | none | documented (the defaults); code (`0x080693A4`) |
| M3 | `off` | power-on: CLICK | `boot.update` | held while switching on | none | documented |
| M4 | `off` | power-on: ENC 5 | `boot.calibration` | held while switching on | none | documented; code |
| M5 | `off` | power-on: ENC 1 | `boot.self-test` | from the beginning; ENC 2: from the touchpad, ENC 3: from MIDI, ENC 4: CV, gate and pedal only | none | code |
| M6 | `live-armed`, `live-view`, `step.*`, `step-view`, `track.*`, `track-view`, `seq.*`, `seq-view`, `seq-chain-add`, `seq-delay`, `chain-new-number`, `chain-new-length`, `chain-menu.*`, `chain-move`, `chain-number`, `chain-length` | LIVE | `live` | ends recording | none | documented; code (recording ends) |
| M7 | `fx.*`, `fx-add`, `fx-add-exit`, `fx-list.*`, `fx-list-exit`, `fx-edit`, `assign.*`, `assign-pad.*`, `assign-cc`, `assign-effect`, `assign-param`, `assign-master`, `assign-octave`, `assign-y-axis`, `settings.*`, `midi-in.*`, `midi-out.*`, `cv-pedal.*`, `misc.*`, `info.*`, `settings-save.*`, `setting-edit`, `track-opt.*`, `track-name`, `track-call`, `track-cons` | LIVE | `live` | a page of FX, ASSIGN, SETTINGS or the track options closes | none | code |
| M8 | `live` | LIVE | same |  | none | code |
| M9 | `live`, `live-armed`, `live-view`, `track.*`, `track-view`, `seq.*`, `seq-view`, `seq-chain-add`, `seq-delay`, `chain-new-number`, `chain-new-length`, `chain-menu.*`, `chain-move`, `chain-number`, `chain-length` | STEP | `step.*` | the stepmode this track was left in. If STEP mode was left with DISP on, it opens in `step-view`. Ends recording | none | documented; code (what it opens in) |
| M10 | `fx.*`, `fx-add`, `fx-add-exit`, `fx-list.*`, `fx-list-exit`, `fx-edit`, `assign.*`, `assign-pad.*`, `assign-cc`, `assign-effect`, `assign-param`, `assign-master`, `assign-octave`, `assign-y-axis`, `settings.*`, `midi-in.*`, `midi-out.*`, `cv-pedal.*`, `misc.*`, `info.*`, `settings-save.*`, `setting-edit`, `track-opt.*`, `track-name`, `track-call`, `track-cons` | STEP | `step.*` | a page of FX, ASSIGN, SETTINGS or the track options closes | none | code |
| M11 | `step.*`, `step-view` | STEP | same | jumps to the next note or CC used in the track | none | documented |
| M12 | `live`, `live-armed`, `live-view`, `step.*`, `step-view`, `seq.*`, `seq-view`, `seq-chain-add`, `seq-delay`, `chain-new-number`, `chain-new-length`, `chain-menu.*`, `chain-move`, `chain-number`, `chain-length` | TRACK | `track.mutes` | ends recording | none | documented; code (recording ends) |
| M13 | `fx.*`, `fx-add`, `fx-add-exit`, `fx-list.*`, `fx-list-exit`, `fx-edit`, `assign.*`, `assign-pad.*`, `assign-cc`, `assign-effect`, `assign-param`, `assign-master`, `assign-octave`, `assign-y-axis`, `settings.*`, `midi-in.*`, `midi-out.*`, `cv-pedal.*`, `misc.*`, `info.*`, `settings-save.*`, `setting-edit`, `track-opt.*`, `track-name`, `track-call`, `track-cons` | TRACK | `track.mutes` | a page of FX, ASSIGN, SETTINGS or the track options closes | none | code |
| M14 | `track.patterns` | TRACK | `track.mutes` |  | none | documented; code |
| M15 | `track-view` | TRACK | `track.mutes` |  | none | code |
| M17 | `live`, `live-armed`, `live-view`, `step.*`, `step-view`, `track.*`, `track-view`, `seq.*`, `seq-view` | TRACK+DATA right | `track.patterns` | needs PTRN on for this track. Keep TRACK down a moment: let go within about 160 ms, it falls back to MUTES | none | documented (TRACK mode); code; emulated (every mode) |
| M18 | `live`, `live-armed`, `live-view`, `step.*`, `step-view`, `track.*`, `track-view`, `seq.*`, `seq-view` | TRACK+DATA left | `track.mutes` | the guide prints "right" for both directions; in the code left is MUTES | none | code |
| M19 | `live`, `live-armed`, `live-view`, `step.*`, `step-view`, `track.*`, `track-view`, `seq.*`, `seq-view` | STEP+TRACK | `track.patterns` | either may go down first | none | code; emulated |
| M20 | `live`, `live-armed`, `live-view`, `step.*`, `step-view`, `track.*`, `track-view` | SEQ | `seq.*` | the cursor is where it was left; but after leaving `chain-menu`, `chain-move` or `chain-number` for another page it is on one of the first cells. Ends recording | none | documented; code; emulated (cursor, recording) |
| M21 | `fx.*`, `fx-add`, `fx-add-exit`, `fx-list.*`, `fx-list-exit`, `fx-edit`, `assign.*`, `assign-pad.*`, `assign-cc`, `assign-effect`, `assign-param`, `assign-master`, `assign-octave`, `assign-y-axis`, `settings.*`, `midi-in.*`, `midi-out.*`, `cv-pedal.*`, `misc.*`, `info.*`, `settings-save.*`, `setting-edit`, `track-opt.*`, `track-name`, `track-call`, `track-cons` | SEQ | `seq.*` | a page of FX, ASSIGN, SETTINGS or the track options closes | none | code |
| M22 | `step.*` | STEP+DATA right | next | stops at CC MESSAGES | none | documented; code (the ends) |
| M23 | `step.*` | STEP+DATA left | prev | stops at NOTE | none | documented; code (the ends) |
| M24 | `live`, `live-armed`, `live-view`, `step.*`, `step-view`, `track.*`, `track-view`, `seq.*`, `seq-view`, `fx.*`, `fx-add`, `fx-add-exit`, `fx-list.*`, `fx-list-exit`, `fx-edit`, `assign.*`, `assign-pad.*`, `assign-cc`, `assign-effect`, `assign-param`, `assign-master`, `assign-octave`, `assign-y-axis`, `settings.*`, `midi-in.*`, `midi-out.*`, `cv-pedal.*`, `misc.*`, `info.*`, `settings-save.*`, `setting-edit`, `track-opt.*`, `track-name`, `track-call`, `track-cons` | STEP+DATA left x4 | `step.note` | from any mode: the first turn goes to STEP mode and already changes the stepmode | none | code |
| M25 | `live`, `live-armed` | LIVE+DATA right | same | the next type of smartpads | none | documented |
| M26 | `step.*`, `step-view`, `track.*`, `track-view`, `seq.*`, `seq-view` | LIVE+DATA right | `live` | and changes the type of smartpads | none | code |
| M27 | `live` | REC | `live-armed` | stopped: armed, waits for PLAY. Refused on a EUCLID track and while HOLD or RELATCH is on | `B0 42 7F` | documented; code |
| M28 | `live-armed` | REC | `live` |  | `B0 42 7F` | documented; code |
| M29 | `live` | 2ND+REC | `live-armed` | hard record | none | documented; code |
| M30 | `step.*`, `track.*`, `seq.*` | remote: CC 66 | `live-armed` | goes to LIVE mode **and turns record on**; not on if REC would be refused | `B0 42 7F` | code; emulated |
| M31 | `step.*`, `track.*`, `seq.*` | remote: CC 66 twice | `live` | the second turns record off again. While playing, what comes in between is recorded | `B0 42 7F B0 42 7F` | code; emulated |
| M32 | `step.*`, `step-view` | REC | same | mono or poly editing; REC lit: mono. Not in EUCLID, EFFECTS, CC | none | documented; code (the limits) |
| M33 | `track.mutes` | REC | same | save mute states in the sequence; REC lit: on | none | documented; code |
| M34 | `seq.*` | REC | same | while a chain plays: loops the current sequence, until pressed again | none | documented |
| M35 | `live` | DISP | `live-view` | not with SCALE smartpads | none | documented; code (the limit) |
| M36 | `live-view` | DISP | `live` |  | none | documented; code |
| M37 | `step.*` | DISP | `step-view` |  | none | documented; code |
| M38 | `step-view` | DISP | `step.*` |  | none | documented; code |
| M39 | `track.mutes` | DISP | `track-view` | nothing in `track.patterns` | none | documented; code (the limit) |
| M40 | `track-view` | DISP | `track.mutes` |  | none | documented; code |
| M41 | `seq.*`, `seq-chain-add` | DISP | `seq-view` |  | none | documented; code |
| M42 | `seq-view` | DISP | `seq.*` |  | none | documented; code |
| M43 | `live-view` | BPM | `live` |  | none | documented; code |
| M44 | `step-view` | BPM | `step.*` |  | none | documented; code |
| M45 | `track-view` | BPM | `track.mutes` |  | none | documented; code |
| M46 | `seq-view` | BPM | `seq.*` |  | none | documented; code |
| M47 | `fx.*`, `fx-add`, `fx-add-exit`, `fx-list.*`, `fx-list-exit`, `fx-edit`, `assign.*`, `assign-pad.*`, `assign-cc`, `assign-effect`, `assign-param`, `assign-master`, `assign-octave`, `assign-y-axis`, `settings.*`, `midi-in.*`, `midi-out.*`, `cv-pedal.*`, `misc.*`, `info.*`, `settings-save.*`, `setting-edit`, `track-opt.*`, `track-name`, `track-call`, `track-cons` | BPM | back | to the mode, without its DISP view | none | documented (FX, ASSIGN, SETTINGS); code |
| M48 | `seq.*` | DATA right | next | from an entry: to the next one first | none | documented; code |
| M49 | `seq.*` | DATA left | prev | through the entries one by one | none | documented; code |
| M50 | `seq-chain-add` | DATA left x4 | `seq.perform` | with an empty chain; one more turn for each entry | none | code |
| M51 | `seq.*` | DATA left x4 | `seq.perform` | one more turn for each chain entry the cursor is past | none | code |
| M52 | `seq.*` | DATA right to the end | `seq-chain-add` | turn until it stops | none | documented; code |
| M53 | `seq.perform` | CLICK | same | PERFORM | none | documented; code |
| M54 | `seq.play` | CLICK | same | PLAY: **stops the player**; PLAY then starts the chain. Nothing happens with an empty chain | none | documented; code (the empty chain) |
| M55 | `seq.loop` | CLICK | same | LOOP; nothing happens with an empty chain | none | documented; code (the empty chain) |
| M56 | `seq.delay` | CLICK | `seq-delay` |  | none | documented; code |
| M57 | `seq-delay` | CLICK | `seq.delay` |  | none | documented; code |
| M58 | `seq-chain-add` | CLICK | `chain-new-number` |  | none | documented; code |
| M59 | `chain-new-number` | CLICK | `chain-new-length` |  | none | documented; code |
| M60 | `chain-new-length` | CLICK | `seq.chain-entry` | the entry is added and the cursor is on it; one DATA right is `...` again | none | documented; code; emulated (the cursor) |
| M61 | `seq.chain-entry` | CLICK | `chain-menu.move` | refused on the one that is playing | none | code |
| M62 | `chain-menu.*` | DATA right | next |  | none | code |
| M63 | `chain-menu.*` | DATA left | prev |  | none | code |
| M64 | `chain-menu.move` | CLICK | `chain-move` |  | none | code |
| M65 | `chain-menu.delete` | CLICK | `seq.*` | removes the entry at once | none | code |
| M66 | `chain-menu.number` | CLICK | `chain-number` |  | none | code |
| M67 | `chain-menu.length` | CLICK | `chain-length` |  | none | code |
| M68 | `chain-menu.exit`, `chain-move`, `chain-number`, `chain-length` | CLICK | `seq.chain-entry` |  | none | code |
| M69 | `live`, `live-armed`, `live-view`, `step.*`, `step-view`, `track.*`, `track-view`, `seq.*`, `seq-view` | TRACK+SOLO | `quick.solo` | keep both down | none | documented; code |
| M70 | `track.mutes` | SOLO | `quick.solo` | keep it down; in this mode it works without TRACK | none | documented; code |
| M71 | `live`, `live-armed`, `live-view`, `step.*`, `step-view`, `track.*`, `track-view`, `seq.*`, `seq-view` | TRACK+CHANNEL | `quick.channel` | keep both down | none | documented; code |
| M72 | `track.mutes`, `track.patterns` | CHANNEL | `quick.channel` | keep it down; in this mode it works without TRACK | none | documented; code; emulated (PATTERNS) |
| M73 | `live`, `live-armed`, `live-view`, `step.*`, `step-view`, `track.*`, `track-view`, `seq.*`, `seq-view` | TRACK+ZOOM | `quick.zoom` | keep both down | none | documented; code |
| M74 | `track.mutes`, `track.patterns` | ZOOM | `quick.zoom` | keep it down; in this mode it works without TRACK | none | documented; code; emulated (PATTERNS) |
| M75 | `live`, `live-armed`, `live-view`, `step.*`, `step-view`, `track.*`, `track-view`, `seq.*`, `seq-view` | TRACK+LENGTH | `quick.length` | keep both down | none | documented; code |
| M76 | `track.mutes`, `track.patterns` | LENGTH | `quick.length` | keep it down; in this mode it works without TRACK | none | documented; code; emulated (PATTERNS) |
| M77 | `live`, `live-armed`, `live-view`, `step.*`, `step-view`, `track.*`, `track-view`, `seq.*`, `seq-view` | TRACK+TIME | `quick.time` | keep both down | none | documented; code |
| M78 | `track.mutes`, `track.patterns` | TIME | `quick.time` | keep it down; in this mode it works without TRACK | none | documented; code; emulated (PATTERNS) |
| M79 | `quick.*` | let go | back |  | none | documented; code |
| M80 | `live`, `live-armed`, `live-view`, `step.*`, `step-view`, `track.*`, `track-view`, `seq.*`, `seq-view`, `seq-chain-add`, `seq-delay`, `chain-new-number`, `chain-new-length`, `chain-menu.*`, `chain-move`, `chain-number`, `chain-length` | FX | `fx.*` | the cursor is where it was left. An open chain page is closed, and an entry half added is dropped | none | documented; code |
| M81 | `assign.*`, `assign-pad.*`, `assign-cc`, `assign-effect`, `assign-param`, `assign-master`, `assign-octave`, `assign-y-axis`, `track-opt.*`, `track-name`, `track-call`, `track-cons` | FX | `fx.*` | closes that page | none | code |
| M82 | `fx.*` | FX | back |  | none | documented; code |
| M83 | `fx-add`, `fx-add-exit`, `fx-list.*`, `fx-list-exit`, `fx-edit` | FX | `fx.*` |  | none | code |
| M84 | `fx.*` | DATA left x4 | `fx.slot-1` |  | none | documented; code |
| M85 | `fx.*` | DATA right | next |  | none | documented; code |
| M86 | `fx.*` | DATA left | prev |  | none | documented; code |
| M87 | `fx.slot-1` | CLICK | `fx-edit` |  | none | documented; code |
| M88 | `fx.slot-2`, `fx.slot-3`, `fx.slot-4`, `fx.slot-5` | CLICK | `fx-add` | an empty slot | none | documented; code |
| M89 | `fx.slot-2`, `fx.slot-3`, `fx.slot-4`, `fx.slot-5` | CLICK | `fx-list.edit` | a slot that holds an effect | none | code |
| M90 | `fx-add` | DATA right to the end | `fx-add-exit` | turn until it stops | none | code |
| M91 | `fx-list.*` | DATA right to the end | `fx-list-exit` | turn until it stops | none | code |
| M92 | `fx-list.*` | DATA right | next |  | none | code |
| M93 | `fx-list.*` | DATA left | prev |  | none | code |
| M94 | `fx-list.edit` | CLICK | `fx-edit` |  | none | code |
| M95 | `fx-add` | CLICK | `fx-edit` | adds it | none | documented; code |
| M96 | `fx-list.effects` | CLICK | `fx-edit` | puts it in place of the one there | none | code |
| M97 | `fx-list.delete` | CLICK | `fx.*` | removes the effect and its settings | none | code |
| M98 | `fx-add-exit`, `fx-list-exit` | CLICK | `fx.*` |  | none | code |
| M99 | `fx-edit` | CLICK | `fx.*` |  | none | documented; code |
| M100 | `fx.*` | ENC 1 | `fx-edit` | pressed: the first slot; ENC 2–5 the others, if they hold an effect; on an empty slot they only move the cursor there | none | documented; code |
| M101 | `fx.*` | 2ND+ENC 1 | same | switches the first effect off or on; ENC 2–5 the others | none | documented; code |
| M102 | `fx.*` | 2ND+DATA right | same | moves the effect along the chain; slot 1 stays put | none | documented; code |
| M103 | `live`, `live-armed`, `live-view`, `step.*`, `step-view`, `track.*`, `track-view`, `seq.*`, `seq-view`, `fx.*`, `fx-add`, `fx-add-exit`, `fx-list.*`, `fx-list-exit`, `fx-edit` | ASSIGN+ENC 1 | `assign.midi-cc` | turn it; any of ENC 1–5, a CV input, or with the player stopped a CC, pitch bend or pressure arriving at MIDI IN | none | documented; code (stopped) |
| M104 | `live`, `live-armed`, `live-view`, `step.*`, `step-view`, `track.*`, `track-view`, `seq.*`, `seq-view`, `fx.*`, `fx-add`, `fx-add-exit`, `fx-list.*`, `fx-list-exit`, `fx-edit` | ASSIGN+touchpad | `assign-pad.midi-cc` | slide along X or Y | none | documented |
| M105 | `assign.*`, `assign-pad.*` | DATA right | next |  | none | documented; code |
| M106 | `assign.*`, `assign-pad.*` | DATA left | prev |  | none | documented; code |
| M107 | `assign.midi-cc`, `assign-pad.midi-cc` | CLICK | `assign-cc` |  | none | documented; code |
| M108 | `assign.effect-param`, `assign-pad.effect-param` | CLICK | `assign-effect` | for the current track: choose the track first | none | code; emulated |
| M110 | `assign-effect` | CLICK | `assign-param` |  | none | documented; code |
| M111 | `assign.effect-master` | CLICK | `assign-master` |  | none | documented; code |
| M112 | `assign-pad.smartpads` | CLICK | `assign-octave` |  | none | documented; code |
| M113 | `assign-octave` | CLICK | `assign-y-axis` |  | none | documented; code |
| M114 | `assign-cc`, `assign-param`, `assign-master`, `assign-y-axis` | CLICK | back | to the mode, assigned; on BACK..., where there is one, one list up | none | documented; code |
| M115 | `assign.remove`, `assign.cancel`, `assign-pad.remove`, `assign-pad.cancel` | CLICK | back |  | none | code |
| M116 | `assign.*`, `assign-pad.*`, `assign-cc`, `assign-effect`, `assign-param`, `assign-master`, `assign-octave`, `assign-y-axis` | ASSIGN | back |  | none | code |
| M117 | `step.*` | ASSIGN | same | encoder step edit on or off | none | documented; code |
| M118 | `live`, `live-armed`, `live-view`, `step.*`, `step-view`, `track.*`, `track-view`, `seq.*`, `seq-view`, `seq-chain-add`, `seq-delay`, `chain-new-number`, `chain-new-length`, `chain-menu.*`, `chain-move`, `chain-number`, `chain-length`, `fx.*`, `fx-add`, `fx-add-exit`, `fx-list.*`, `fx-list-exit`, `fx-edit`, `assign.*`, `assign-pad.*`, `assign-cc`, `assign-effect`, `assign-param`, `assign-master`, `assign-octave`, `assign-y-axis`, `settings.*`, `track-opt.*` | 2ND+FX | `settings.*` | the cursor is where it was left | none | documented; code (the cursor, from other pages) |
| M119 | `settings.*` | DATA left x5 | `settings.midi-in` |  | none | documented; code (stops there) |
| M120 | `settings.*` | DATA right | next |  | none | documented; code (the order) |
| M121 | `settings.*` | DATA left | prev |  | none | documented; code (the order) |
| M122 | `settings.midi-in` | CLICK | `midi-in.pyramidi` | the first line, because turning DATA on GENERAL SETTINGS resets the line; without a turn, the line last used | none | documented; code (which line) |
| M123 | `settings.midi-out` | CLICK | `midi-out.a-mode` | as for MIDI IN | none | documented; code (which line) |
| M124 | `settings.cv-pedal` | CLICK | `cv-pedal.cv-in-mode` | as for MIDI IN | none | documented; code (which line) |
| M125 | `settings.misc` | CLICK | `misc.live-looper` | as for MIDI IN | none | documented; code (which line) |
| M126 | `settings.info` | CLICK | `info.versions` | as for MIDI IN | none | documented; code (which line) |
| M127 | `settings.save` | CLICK | `settings-save.settings` | as for MIDI IN | none | documented; code (which box) |
| M128 | `midi-in.*`, `midi-out.*`, `cv-pedal.*`, `misc.*`, `info.*`, `settings-save.*` | DATA right | next |  | none | documented; code |
| M129 | `midi-in.*`, `midi-out.*`, `cv-pedal.*`, `misc.*`, `info.*`, `settings-save.*` | DATA left | prev |  | none | documented; code |
| M130 | `midi-in.*`, `midi-out.*`, `cv-pedal.*`, `misc.*` | CLICK | `setting-edit` |  | none | documented; code |
| M131 | `info.*` | CLICK | same | nothing | none | code |
| M132 | `setting-edit` | DATA right | same | the next value, acting at once | none | documented; code |
| M133 | `setting-edit` | CLICK | back | to the line; the value stays | none | code |
| M134 | `midi-in.*`, `midi-out.*`, `cv-pedal.*`, `misc.*`, `info.*`, `settings-save.*`, `setting-edit` | FX | `settings.*` | one level up, the cursor on the menu you were in | none | code |
| M135 | `settings.*` | FX | back | to the mode | none | documented; code |
| M136 | `settings.*`, `midi-in.*`, `midi-out.*`, `cv-pedal.*`, `misc.*`, `info.*`, `settings-save.*`, `setting-edit` | 2ND | back | to the mode, from any depth | none | code |
| M137 | `settings-save.settings` | CLICK | back | by the guide it **erases track names not yet saved** (H4) | none | documented; code (no question) |
| M138 | `settings-save.tracks` | CLICK | back | channels, names, PTRN and TRSP of the 64 tracks, for the next power-on | none | documented; code (no question) |
| M139 | `settings-save.reset-tracks` | CLICK | back | the saved track table is erased | none | documented; code (no question) |
| M140 | `settings-save.reset-settings` | CLICK | back | runs the same routine as FX at power-on: **the saved settings and the CV calibration are erased** | none | code |
| M141 | `live`, `live-armed`, `live-view`, `step.*`, `step-view`, `track.*`, `track-view`, `seq.*`, `seq-view`, `seq-chain-add`, `seq-delay`, `chain-new-number`, `chain-new-length`, `chain-menu.*`, `chain-move`, `chain-number`, `chain-length`, `fx.*`, `fx-add`, `fx-add-exit`, `fx-list.*`, `fx-list-exit`, `fx-edit`, `assign.*`, `assign-pad.*`, `assign-cc`, `assign-effect`, `assign-param`, `assign-master`, `assign-octave`, `assign-y-axis`, `settings.*`, `midi-in.*`, `midi-out.*`, `cv-pedal.*`, `misc.*`, `info.*`, `settings-save.*`, `setting-edit` | 2ND+TRACK | `track-opt.*` | the cursor is where it was left | none | documented; code (the cursor, from other pages) |
| M142 | `track-opt.*` | DATA left x5 | `track-opt.name` |  | none | documented; code (stops there) |
| M143 | `track-opt.*` | DATA right | next |  | none | documented; code |
| M144 | `track-opt.*` | DATA left | prev |  | none | documented; code |
| M145 | `track-opt.*` | 2ND | back |  | none | documented; code |
| M183 | `track-name` | DISP | back | with the mode's view switched on | none | code; emulated |
| M146 | `track-opt.*` | DISP | back |  | none | code |
| M147 | `track-name`, `track-call`, `track-cons` | 2ND+TRACK | back |  | none | code |
| M148 | `track-opt.name` | CLICK | `track-name` |  | none | documented; measured 5 Dec 2026 |
| M149 | `track-name` | CLICK | `track-opt.name` | on SAVE or CANCEL; on a letter it types | none | documented; code |
| M150 | `track-opt.call` | CLICK | `track-call` | only if a definition file was loaded | none | documented; code (the limit) |
| M151 | `track-call` | CLICK | `track-opt.call` | on a defined instrument | none | documented; code |
| M152 | `track-opt.cons` | CLICK | `track-cons` | the track must have something in it | none | documented; code (the limit) |
| M153 | `track-cons` | CLICK | `track-opt.cons` | **stops the player, goes to the start and plays**; writes the destination. On the current track the original is gone | none | documented (the replacement); code (the player) |
| M154 | `track-opt.run`, `track-opt.trsp`, `track-opt.ptrn` | CLICK | same | changes it | none | documented; code |
| M155 | `live`, `live-armed`, `live-view`, `step.*`, `step-view`, `track.*`, `track-view`, `seq.*`, `seq-view`, `seq-chain-add`, `seq-delay`, `chain-new-number`, `chain-new-length`, `chain-menu.*`, `chain-move`, `chain-number`, `chain-length`, `settings.*`, `midi-in.*`, `midi-out.*`, `cv-pedal.*`, `misc.*`, `info.*`, `settings-save.*`, `setting-edit`, `track-opt.*` | 2ND+SAVE/LOAD | `project.save` | always opens on SAVE. Needs an SD card, else a message | none | documented; code; emulated |
| M184 | `fx.*`, `fx-add`, `fx-add-exit`, `fx-list.*`, `fx-list-exit`, `fx-edit`, `assign.*`, `assign-pad.*`, `assign-cc`, `assign-effect`, `assign-param`, `assign-master`, `assign-octave`, `assign-y-axis`, `track-name`, `track-call`, `track-cons` | 2ND+SAVE/LOAD x2 | `project.save` | the first only closes the page. `track-call` and `assign-pad.*` weren't tried | none | code; emulated |
| M156 | `project.*` | DATA left x3 | `project.save` |  | none | documented; code (stops there) |
| M157 | `project.*` | DATA right | next |  | none | documented; code |
| M158 | `project.*` | DATA left | prev |  | none | documented; code |
| M159 | `project.save` | CLICK | back | the project has a name. **Stops playback** | none | documented |
| M160 | `project.save` | CLICK | `project-name` | it has none yet | none | documented; code |
| M161 | `project.save-as` | CLICK | `project-name` |  | none | documented; code |
| M162 | `project-name` | CLICK | back | on SAVE: saves and stops playback. A name that is on the card already is refused: NAME ALREADY EXISTS | none | documented; code (the refusal) |
| M163 | `project-name` | CLICK | `project.*` | on CANCEL | none | documented; code |
| M164 | `project.new` | CLICK | `project-new.no` |  | none | code |
| M165 | `project-new.no` | DATA right | `project-new.yes` |  | none | code |
| M166 | `project-new.yes` | DATA left | `project-new.no` |  | none | code |
| M167 | `project-new.no` | CLICK | `project.new` |  | none | code |
| M168 | `project-new.yes` | CLICK | `live` | **everything in the project is gone** | none | documented; code |
| M169 | `project.load` | CLICK | `project-list` |  | none | documented; code |
| M170 | `project-list` | DATA right | same | the next project | none | documented; code |
| M171 | `project-list` | CLICK | `live` | on a project: **loads at once; whatever wasn't saved is gone**, playback stops, and the unit goes to the mode that project was saved in, not always LIVE | none | documented; code (the mode) |
| M172 | `project-list` | 2ND+CLICK | `live` | the same, but keeps the present tempo | none | documented; code |
| M173 | `project-list` | CLICK | `project.*` | on BACK... | none | documented; code |
| M174 | `project-list` | 2ND+DELETE | same | **deletes that project from the card at once**; its copy in BACKUP stays | none | documented; code |
| M175 | `project.*`, `project-name`, `project-new.*`, `project-list` | SAVE/LOAD | back | leaves without doing anything, from any of these pages | none | documented (the first page); code |
| M176 | `project.*` | 2ND | back | not in the NEW question, the name editor and the project list | none | documented; code; emulated |
| M177 | `project.*`, `project-name`, `project-new.*`, `project-list` | LIVE x2 | `live` | the first closes the page, the second goes to LIVE mode | none | code |
| M178 | `project.*`, `project-name`, `project-new.*`, `project-list` | BPM | back | when let go. So do LIVE, STEP, TRACK, SEQ, FX, ASSIGN, DISP, PLAY, STOP, REC and `>`, without their own function | none | code |
| M179 | `live`, `live-armed`, `live-view`, `step.*`, `step-view`, `track.*`, `track-view`, `seq.*`, `seq-view` | LIVE+STEP+TRACK+SEQ | `doodle` | hold them in any order with SEQ last. The modes behind the picture change as the buttons come up | none | code |
| M180 | `doodle` | LIVE+STEP+TRACK+SEQ | `live` | if LIVE is let go last: you end in the mode of the last button let go | none | code; emulated |
| M181 | `doodle` | BPM | back |  | none | code |
| M182 | `error-box` | CLICK | back | the program goes on; until then other buttons act behind the box, unseen | none | code; emulated |
| M185 | `crash` | CLICK | back | only closes it and goes on | none | code |
| M186 | `step-view`, `track-view`, `seq-view` | remote: CC 66 | `live-view` | LIVE mode's view, with record on | `B0 42 7F` | code; emulated |
| M187 | `step-view`, `track-view`, `seq-view` | remote: CC 66 twice | `live-view` | the same, with record off again | `B0 42 7F B0 42 7F` | code; emulated |
| M188 | `live-armed` | remote: CC 0, another track | `live` | ends recording; nn = the track, 01–40 hex | `B0 00 nn` | code; emulated |
| M189 | `assign.*`, `assign-cc`, `assign-effect`, `assign-param` | remote: CC 0 | back | to the mode, for any track 1–64, the current one too; nothing is assigned | `B0 00 01` | code; emulated |
| M190 | `track-name` | remote: CC 0, another track | back | to the mode; what was typed and not saved wasn't checked; nn = the track, 01–40 hex | `B0 00 nn` | code; emulated |
| M191 | `fx-add`, `fx-edit` | remote: CC 0, another track | `fx.*` | the other track's effects; nn = the track, 01–40 hex | `B0 00 nn` | code; emulated |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | save the project | `project.save` | CLICK. It stops playback | documented; code |
| T2 | save it under another name | `project.save-as` | CLICK, type, go to SAVE, CLICK. 2ND+DATA jumps between rows | documented; code |
| T3 | load a project | `project.load` | save first; CLICK, choose, CLICK (M171). Hold 2ND with the last CLICK to keep the tempo | documented; code |
| T4 | start from nothing | `project.new` | CLICK, DATA right, CLICK (M168) | documented; code (the question) |
| T5 | select a track | any mode | hold TRACK, `<` `>` for the bank, pad | documented |
| T6 | set a track's output and channel | `quick.channel` | DATA: channel; CLICK held + DATA: output | documented |
| T7 | record a part | `live-armed` | PLAY; it records to the end of the loop. REC again keeps what is there safe from automation overdub | documented |
| T8 | program steps | `step.note` | DATA: note; pads: steps; `<` `>`: pages | documented |
| T9 | use patterns | `track-opt.ptrn` | CLICK; then 2ND, and `track.patterns`, or hold STEP and press a pad in any mode | documented |
| T10 | make a sequence | `track.mutes` | hold SEQ + pad to choose it, then mute and unmute tracks; with REC lit it is kept as you go | documented |
| T11 | jump to a sequence at once | any mode | hold SEQ + pad; for 17–32 `>` first | documented; code |
| T12 | chain sequences into a song | `seq-chain-add` | CLICK, number, CLICK, length, CLICK; repeat; then `seq.play`, CLICK, PLAY | documented |
| T13 | add an effect | `fx.slot-2` | CLICK on an empty slot, choose, CLICK | documented |
| T14 | name a track | `track-opt.name` | CLICK, type, SAVE. To keep names without a project: `settings-save.tracks` | documented; measured 5 Dec 2026 |
| T15 | keep changed settings | `settings-save.settings` | first `settings-save.tracks` if tracks have names (H4), then CLICK | documented; measured 29 Nov 2026 (lost without it) |
| T16 | let MIDI control tracks and sequences | `midi-in.pyramidi` | CLICK, choose a channel, CLICK; then save the settings | documented |
| T17 | see what arrives at MIDI IN | `info.midi-in` |  | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | M2 | FX held at power-on erases the saved settings and the CV calibration with no question. A saved project's own settings come back with the project; the calibration doesn't | documented (the defaults); code; emulated; inferred (what comes back) |
| H2 | M140 | RESET SETTINGS does the same from the menu, on one CLICK: the CV calibration is gone and has to be done again with a voltmeter. The other three boxes keep it. The box sits next to the harmless ones, at the far end of DATA | code; emulated |
| H3 | M139 | RESET TRACKS INFO erases the saved channels, names, PTRN and TRSP of all tracks, on one CLICK | documented; code |
| H4 | M137 | the guide says SAVE SETTINGS wipes track names that were not saved with SAVE TRACKS INFO. In 4.03 a typed name stayed when this was run, but save the tracks first all the same | documented; emulated |
| H5 | M168 | NEW empties the project. The question starts on NO | documented; code (the question) |
| H6 | M171, M172 | loading asks nothing: what wasn't saved is gone | documented; code |
| H7 | M174 | deletes a project from the card, asks nothing | documented; code |
| H8 | M153 | CONS onto the current track replaces it and its patterns for good and takes its effects off; on any track it starts the player | documented; code (the player) |
| H9 | M65 | removes a chain entry, asks nothing | code |
| H10 | `boot.update` | starts a firmware update if the card holds one. Don't switch off during it | documented; inferred (the warning) |
| H11 | `boot.calibration` | replaces the CV calibration; without a voltmeter the CV output ends up out of tune | documented; inferred (the result) |
| H12 | `boot.self-test` | unplug everything first: puts 5 V on the CV, ENV and gate outputs and sends Start and Stop. Only switching off leaves it | code (`0x0805F388`) |
| H13 | `crash` | CLICK closes the screen and the program goes on; what is lost isn't known. Save under another name and restart | code; inferred (the advice) |
| H14 | any page over a mode | the pads still work on the mode behind: with SETTINGS open in STEP mode a pad writes a step, in TRACK mode it mutes a track, and a sequence remembers the mute | documented (FX); code |
| H15 | DELETE with 2ND in LIVE and STEP | acts at once on the track's notes and automation, or on the page. 2ND+UNDO brings back the last change only | documented; inferred (the undo) |
| H16 | hold REC and slide the touchpad in EFFECTS or CC | draws over the automation that was there | documented |
| H17 | REC left on in LIVE | automation in the track is wiped as the loop passes, even if nothing is turned | documented |
| H18 | changing a setting | acts at once but is gone at power-off unless SAVE SETTINGS is done | measured 29 Nov 2026 |
| H19 | going through EUCLID with STEP+DATA | only letting STEP go on EUCLID changes what plays, so turning past it is safe | documented; code |

## Remote navigation

**In stock firmware, no: a script can't press the controls or read where it is.** PYRAMiDi, Squarp's remote control
by CC and note, works on tracks, sequences, record and mutes, not on menus. (Our [PyraOS 4.03-M1](pyraos-4.03-m1.md)
patch lifts both limits — it injects any button, pad, transport key or chord and reads the screen over MIDI; the
rows below are stock PyraOS 4.03.)

| ID | Point | Fact | Tag |
|---|---|---|---|
| N1 | set up once by hand | SETTINGS > MIDI IN > PYRAMIDI: a channel. Messages here are written for channel 1 (`B0`, `90`); it is off by default | documented |
| N2 | what can be reached | **LIVE mode**, as a side effect of the record messages (N3); and CC 0 closes a few pages (N4). STEP, TRACK, SEQ, every menu and every page need a hand | code |
| N3 | CC 66, CC 70 | any value, 0 too. In LIVE mode: REC, or hard record, on or off, as the button would. In another mode: first LIVE mode, which turns record off, then record **on**. So `B0 42 7F` twice from STEP, TRACK or SEQ ends in LIVE with record off; from LIVE it ends as it began. From a mode with DISP on it ends in LIVE's view | documented (record); code; emulated (the mode) |
| N4 | CC 0 | selects the track, and on some pages more: any track closes the assign pages; **another** track ends recording, closes the track name editor, and takes an effect's page back to the manager. SETTINGS, the track options, the chain pages and SAVE/LOAD stay. In STEP mode the new track shows its own stepmode | documented (the track); code; emulated |
| N8 | what changes without moving | CC 1–64 and notes 36–99: mutes; CC 65: solo; CC 67, 68, 69: sequences. They work in every mode and leave the screen on its page; the [message list](midi-documented.md) has the values | documented; code; emulated (the screen) |
| N5 | transport | clock and, with START STOP on, Start, Stop and Continue, work in every state, also while SAVE/LOAD is open | documented; code; emulated (Start in SAVE/LOAD) |
| N6 | reading back | in stock, nothing: no screen read, no status reply, no identity reply (the [PyraOS 4.03-M1](pyraos-4.03-m1.md) patch reads the screen by PEEK-ing the framebuffer) | code |
| N7 | when lost, by hand | **press BPM, then LIVE.** BPM closes any page, view or question except the chain pages, which LIVE leaves (in SAVE/LOAD nothing is saved or loaded; a half-typed name is lost), LIVE goes to LIVE mode and ends recording. If a box asks for the menu encoder, CLICK first. The self-test and the calibration need the power switch | code; emulated; documented (parts) |

### Traps for a script

| ID | Trap | Why | Can a script get in | Way out | Tag |
|---|---|---|---|---|---|
| X1 | `fx.*`, `settings.*`, `track-opt.*`, `setting-edit` | no message presses a button. CC 66 closes these pages only when the mode behind isn't LIVE, and turns record on with it. The assign pages do close, with CC 0 (N4) | no | by hand: BPM | code; emulated |
| X2 | `project.*`, `project-name`, `project-list`, `project-new.*` | no message closes SAVE/LOAD; CC 66 changes the mode behind it unseen | no | by hand: SAVE/LOAD | code |
| X3 | `error-box`, `crash` | they wait for the menu encoder, while buttons and messages keep acting behind them | unknown | by hand: CLICK | code; emulated |
| X4 | `boot.*` | started only with a button held at power-on | no | switch off and on | documented; code |
| X5 | PYRAMIDI off, or another channel | nothing can be controlled. It is off unless someone set and saved it, and a loaded project brings its own value | no: no message changes it | by hand: `midi-in.pyramidi` | documented; code |

## Open questions

| ID | Question |
|---|---|
| Q1 | The top-level states (tagged `measured, 17 Dec 2026`) were reached on a unit over the [PyraOS 4.03-M1](pyraos-4.03-m1.md) patch; the deeper pages are not yet. Rows tagged `code` or `emulated` come from PyraOS 4.03, the rows tagged only `documented` from a guide written for 3.2. Most wanted next: the leaving table, BPM+`<` `>`, how long a short press may be, the four-button picture, and CC 66 and CC 0 from another page |
| Q2 | The touchpad's pages (`assign-pad.*`) and `track-call`, which the emulator couldn't reach |
| Q3 | When does UNDO DISABLED show instead of NOTHING TO UNDO? |
| Q4 | Does the BACKUP copy of a project survive 2ND+DELETE in the list, as the guide says? |
| Q5 | What happens while the player runs: bar-timed mutes, launches and refusals were read, not run |


# Squarp Pyramid: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| Z1 | Pyramid midi implementation chart | V4.0 (file dated 19 February 2021) | [squarp.net, PDF](https://squarp.net/static/PYRAMiDi-7094a08cfe1165baf6db2b8207409fbe.pdf) | the message tables and PYRAMiDi |
| Z2 | Pyramid online manual | read 17 December 2026 | [squarp.net](https://squarp.net/legacy/pyramid/manual/) | settings, project files, power-on keys |
| Z3 | Pyramid User Guide | for PyraOS 3.2, 1 April 2019 | [squarp.net, PDF](https://squarp.net/static/PYRAMID_SEQUENCER_USER_GUIDE_V32-8e0c0723b78c416b783363d27969b793.pdf) | ports, limits, settings |
| Z4 | PyraOS firmware page | read 17 December 2026 | [squarp.net](https://squarp.net/legacy/pyramid/firmware/) | versions, dates, the update steps |

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | PyraOS 4.03, 10 October 2023 | 567,504 bytes | `d81eb2e7be582c41dd7ede38075c4cb47e3dcc6e9ad085bba9c0273255266472` | the copy on the examined unit's own card. Squarp offers [4.03](https://squarp.net/pyraOS/403/PyraOs.bin) at the same size; that copy wasn't hashed |

## Tools

Ghidra with its built-in Arm Cortex support, loaded at `0x08010000`, and a short script that puts the text of each string
back into the decompiled code (Ghidra's raw loader doesn't link them).

## Prior art

No other write-up of the `core.pyr` format or of PyraOS's internals turned up (searched 30 November and 17 December 2026). Related
projects:

| ID | Project | What it covers |
|---|---|---|
| A1 | [damian0815/reaper-pyramid-reclock](https://github.com/damian0815/reaper-pyramid-reclock) | adds Song Position to the Pyramid's clock for a DAW; reports that the Pyramid doesn't send it |
| A2 | [vt100-music/pyramid_backup](https://github.com/vt100-music/pyramid_backup) | backs up the card's projects to a git repository |
| A3 | [shwanton/squarp-pyramid-template](https://github.com/shwanton/squarp-pyramid-template) | a template project |
| A4 | [oO/Pyramid-cc-definitions](https://github.com/oO/Pyramid-cc-definitions), [bboc/squarp-pyramid-instruments](https://github.com/bboc/squarp-pyramid-instruments), [pierluigi/pyramid-definition-files](https://github.com/pierluigi/pyramid-definition-files) | instrument definition files (note and CC names) |
