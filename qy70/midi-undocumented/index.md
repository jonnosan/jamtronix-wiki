# Yamaha QY70: undocumented MIDI

Everything the Ver 1.10 firmware accepts that no Yamaha document for the QY70 describes. The headline findings are a SysEx
message that restarts the unit in its factory **test mode**, and one that **sends the contents of the display**, but only after
a start with three keys held. **Nothing here has been tried on a unit**, and several of these messages destroy data.

## Summary

- **A factory test-mode entry over SysEx**: `F0 43 10 18 5A 00 F7`. The handler sets a flag in battery-backed RAM
  (at `0x600ee1`) and reboots; with the RAM magic present, the unit comes up in test mode [code]. Read from the
  code, **untested on hardware**, and in no maker document. The same mode is also entered by a **power-on key
  combination** (SONG + PATTERN + the ▶▶ forward key) [reported: [Yamaha's FAQ](https://faq.yamaha.com/usa/s/article/U0003450)].
- **A screen dump, gated**: `F0 43 10 18 5A 01 F7` is answered with the display contents, but only if the unit was switched on with
  OCT DOWN, OCT UP and the leftmost white key (E) held. **The firmware then uses part of the song memory as its screen
  buffer, so stored songs and styles can be damaged: back up first.** The leftmost black key (F#) instead of E erases
  everything [code; the erase also reported: [QY-70 FAQ](https://www.emmerling.it/xp-30/downloads/The_Yamaha_QY-70_FAQ.pdf)].
- **No message presses a key**: no path leads from a received message to the key handler [code].
- **A clear-everything command** in bulk mode, missing from the List Book [code].

## Messages

### SysEx receive dispatch

The receive handler (`FUN_03ccbc`) keys on the Yamaha manufacturer ID `43` at message byte 1 and branches by the
model/form byte:

| ID | Incoming | Handler | What it is | Tag |
|---|---|---|---|---|
| U1 | `F0 43 2n 4C <addr> F7` | `0x48a3a` | XG **dump request** (documented XG, model `4C`); answered only with `XG PARM OUT` on | documented; code |
| U2 | `F0 43 3n 4C <addr> F7` | `0x48b3e` | XG **parameter request**; answered only with `XG PARM OUT` on | documented; code |
| U3 | `F0 43 <device> 5F …` | `0x5ce14` | native sequencer bulk dump / receive (documented, model `5F`, 147-byte SEQ blocks) | code; documented |
| U5 | **`F0 43 10 18 5A 00 F7`** | sets flag `0x600ee1 = 1`, then **reboots** | **undocumented test-mode entry** (see below) | code; untested on hardware |
| U6 | **`F0 43 10 18 5A 01 F7`** | `0x76476` | **screen dump, gated** by the three-key start. Answer: `F0 43 30`, 1408 bytes (64 lines of 22 bytes, six pixels a byte, left pixel in bit 5; the last four columns are padding), `F7`, then two stray bytes `00 23`; on MIDI OUT or TO HOST, whichever HOST SELECT picks | code; untested on hardware |
| U7 | **`F0 43 10 5F 08 02 00 dd F7`** | `0x5debe` | in bulk mode: **clears all songs, all styles and the settings**, with no question and no undo | code; untested on hardware |

(The Universal Identity Request `F0 7E 0g 06 01 F7` is also handled, replying with the device identity — that one
is documented, and so is Section Control, `F0 43 7E 00 ss 7F F7`: see [midi-documented.md](https://wiki.jamtronix.com/qy70/midi-documented/index.md).)

### The test-mode entry (U5)

| ID | Item | Value | Tag |
|---|---|---|---|
| T1 | Message | `F0 43 10 18 5A 00 F7` | code |
| T2 | Effect | the handler writes `1` to the test-entry flag at `0x600ee1` (in the 32 KB battery-backed work RAM) and reboots | code |
| T3 | Result | the unit restarts on the test mode's **MIDI** screen instead of normally | code |
| T4 | Risk | there, polyphonic aftertouch on MIDI IN channel 1 starts the tests: **`A0 30 00` runs Factory Set without a question**; `A0 31 00` leaves test mode | code |

What the test mode shows and does, and the second (panel) way in, are in
[boot-and-firmware.md](https://wiki.jamtronix.com/qy70/boot-and-firmware/index.md).

## How it was found

- The 2 MB main-CPU mask ROM (Ver 1.10) was read in Ghidra with the H8/300H module. The SysEx receive handler
  `FUN_03ccbc` branches on the manufacturer ID `43` and then on the model/form byte; the branch targets above were
  read from that dispatch [code].
- The `7E` handler (`0x03cede`) maps its data byte to event codes `0x0A`–`0x10` and puts them in the UI task's event queue, which
  the sequencer and MIDI code also feed. The key scanner doesn't use this queue: keys are handled by a direct call [code].
- The `18 5A 00` branch does not reach any tone-generator or sequencer code: it writes the test-entry flag at
  `0x600ee1` (in the battery-backed work RAM `0x600000`–`0x607FFF`, so it survives the reboot) and triggers a
  reboot [code]. The `10 18 5A 01` branch reaches
  `0x76476`, guarded by a flag that is set only when the three keys are held at power-on [code].
- The key names come from the panel test's own name table, and agree with the note numbers the scanner gives the same keys [code].
- The panel entry (SONG + PATTERN + ▶▶ at power-on) is corroborated by prior art: [Yamaha's factory-reset FAQ](https://faq.yamaha.com/usa/s/article/U0003450),
  and [a MAME change](https://github.com/mamedev/mame/pull/16906) that pinned the boot-time key check to a read of `0x480000` [reported].

## Open questions

| ID | Question |
|---|---|
| Q2 | Confirm on a unit that `F0 43 10 18 5A 00 F7` enters test mode: send it, observe the screen, and run **no** write or Factory-Set item (read-only) |
| Q3 | Does the screen dump (U6) answer on a unit, and is a dark dot a 1 or a 0? |
| Q4 | The code answers XG requests only with `XG PARM OUT` on, which is off after a factory reset. Does that explain the quirk reported by [ryanmgilmore/schwung-qy70-editor](https://github.com/ryanmgilmore/schwung-qy70-editor), that `4C` requests are ignored? |
| Q5 | Read the MAIN and SUB ROM versions off a real unit (the test mode shows them); is it the 1.10 studied here? |
| Q6 | The sub-CPU ROM, which would map the tone-generator command path and the SWP00 driver, has not been read. What the main CPU sends it is in [hardware](https://wiki.jamtronix.com/qy70/hardware/index.md), K1 to K8 |
