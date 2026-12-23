# Squarp Pyramid: documented MIDI implementation

What Squarp documents, restated. Rows say what the code adds.

## Sources

Squarp's MIDI implementation chart V4.0, the online manual and the v3.2 user guide ([sources.md](https://wiki.jamtronix.com/pyramid/sources/index.md)).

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
| D2 | CC 66 and CC 70 first switch the unit to LIVE mode if it is in another mode | code (`0x0806FA2C`); emulated ([what that means](https://wiki.jamtronix.com/pyramid/index.md)) |
| D3 | On the PYRAMiDi channel, CC 71–119 and notes outside 36–99 are swallowed: not played, recorded or passed to the track | code (`0x0806FA2C`, `0x0806F3AC`) |
| D4 | Song Position Pointer isn't in the chart. On DIN, position 0 returns to the start if CLOCK SYNC is on; any other position is ignored. USB input has no handling for it | code |
| D5 | Stop sends All Notes Off (CC 123) on all 16 channels, and Start sends again each track's tick-0 bank select, program change and CCs from its MIDI file | measured 5 Dec 2026 |
| D6 | With START STOP on, Start and Stop received on MIDI IN are passed on to the outputs set to send them | measured 29 Nov 2026 |
| D7 | Loading a project sends the tracks' default bank and program | measured 7 Dec 2026 |
| D8 | Switching CLOCK SYNC off for USB also drops Start, Stop and Continue from USB | code (`0x0806F2B0`) |
| D9 | The third press of STOP also sends Song Position 0, and Active Sensing is sent in the TURBO modes ([midi-undocumented.md](https://wiki.jamtronix.com/pyramid/midi-undocumented/index.md#also-sent)) | code |
| D10 | CC 0 does more than select a track. Any track number closes the pages that assign a control; **another** track's number ends recording, closes the track name editor, and takes an effect's page back to the effect list. The [menu map](https://wiki.jamtronix.com/pyramid/menu-map/index.md#remote-navigation) has the details | code; emulated |
