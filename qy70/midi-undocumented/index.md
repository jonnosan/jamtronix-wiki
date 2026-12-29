# Yamaha QY70: undocumented MIDI

Everything the Ver 1.10 firmware accepts that no Yamaha document for the QY70 describes. The headline findings are a SysEx
message that restarts the unit in its factory **test mode**, and one that **sends the contents of the display**, but only after
a start with three keys held. The native sequencer's command set is listed whole, documented forms included, for what
the code adds to them. **Nothing here has been tried on a unit**, and several of these messages destroy data.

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
- **The native sequencer command set (model `5F`) has 13 receive forms**: twelve are the List Book's bulk dumps,
  requests, clears and bulk-mode switch, with detail the code adds; one, clear-all, is in no document. All but the
  bulk-mode switch and its request are ignored until bulk mode is on, and bulk mode is taken only on six stopped play
  pages [documented; code]. The [bulk protocol](#native-sequencer-bulk-protocol) has a two's-complement checksum and a
  per-block reply whose bytes on the wire are not yet pinned [documented; code].

## Messages

### SysEx receive dispatch

The receive handler (`FUN_03ccbc`) keys on the Yamaha manufacturer ID `43` at message byte 1 and branches by the
model/form byte:

| ID | Incoming | Handler | What it is | Tag |
|---|---|---|---|---|
| U1 | `F0 43 2n 4C <addr> F7` | `0x48a3a` | XG **dump request** (documented XG, model `4C`); answered only with `XG PARM OUT` on | documented; code |
| U2 | `F0 43 3n 4C <addr> F7` | `0x48b3e` | XG **parameter request**; answered only with `XG PARM OUT` on | documented; code |
| U3 | `F0 43 00/10/20/30 5F …` | `0x05ce14` | native sequencer (model `5F`): bulk dumps, requests, clears and bulk mode, entered from the model test at `0x03ce1c`; the 13 forms are in [the command-set table](#the-native-sequencer-command-set-model-5f) | code; documented |
| U5 | **`F0 43 10 18 5A 00 F7`** | sets flag `0x600ee1 = 1`, then **reboots** | **undocumented test-mode entry** (see below) | code; untested on hardware |
| U6 | **`F0 43 10 18 5A 01 F7`** | `0x76476` | **screen dump, gated** by the three-key start. Answer: `F0 43 30`, 1408 bytes (64 lines of 22 bytes, six pixels a byte, left pixel in bit 5; the last four columns are padding), `F7`, then two stray bytes `00 23`; on MIDI OUT or TO HOST, whichever HOST SELECT picks | code; untested on hardware |
| U7 | **`F0 43 10 5F 08 02 00 dd F7`** | `0x05debe` | in bulk mode: **clears all songs, all styles and the settings**, with no question and no undo ([N7](#N7)) | code; untested on hardware |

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

### The native sequencer command set (model `5F`)

Every form the dispatcher `FUN_05ce14` acts on. It reads the parse buffer at `0x605276` (byte 1 = `43`, byte 2 = the
command byte, byte 3 = `5F`) and compares the whole command byte with `00`, `10`, `20` or `30`, the values the List Book
prints (device-number nibble `0`); it then tells the forms apart by the high address byte (message byte 6 for a bulk dump, byte 4
for the rest) [code]. The List Book's address table and message formats are summarised in
[midi-documented.md](https://wiki.jamtronix.com/qy70/midi-documented/index.md#native-sequencer-model-5f); here each form has what the code adds. `ss` is a
song (`00`–`13`, 20 songs), `pp` a user pattern, shown as a style on the panel (`00`–`3F`, 64), `cc` the checksum.
**None of it has been sent to a unit.**

| ID | Message | Handler | What it does | In the List Book | Tag |
|---|---|---|---|---|---|
| N1 | `F0 43 00 5F 01 13 01 ss aa <147 data bytes> cc F7` | `0x05d3ba` | receive one block of song `ss`; `7E` addresses the current song, `7F` all songs. A new song number clears that song before its first block is stored | yes: song bulk dump | documented; code (`7E`, the clear) |
| N2 | `F0 43 00 5F 01 13 02 pp aa <147 data bytes> cc F7` | `0x05dba4` | receive one block of pattern `pp`; `7E` = current pattern, `7F` = all; cleared first in the same way | yes: pattern bulk dump | documented; code (`7E`, the clear) |
| N3 | `F0 43 00 5F 00 25 03 00 00 <37 data bytes> cc F7` | `0x05ddac` → `0x05ec2c` | receive the setup block. The List Book gives it 32 bytes; the code counts 37 (`00 25`) in the frame, which is what 32 bytes become after 7-bit packing | yes: setup bulk dump | documented; code (37); inferred (the packing) |
| N4 | `F0 43 10 5F 00 00 00 dd F7` | `0x05ddbc` | bulk mode: `dd` not `00` sets the flag at `0x600ee4`, but only on an allowed page (`0x05de5e`: the song and pattern play, voice and effect pages, stopped, not in a demo song); `00` clears it and resets the block counters (`0x05ddfe`). Taken in any state | yes: bulk mode on/off | documented; code (the gate, the pages) |
| N5 | `F0 43 10 5F 08 00 00 ss F7` | `0x05debe` | clear song `ss`, or all songs with `7F`; no question | yes: clear song | documented; code (the number, `7F`) |
| N6 | `F0 43 10 5F 08 01 00 pp F7` | `0x05debe` | clear pattern `pp`, or all with `7F`; no question | yes: clear pattern | documented; code (the number, `7F`) |
| N7 | **`F0 43 10 5F 08 02 00 dd F7`** | `0x05debe` | **clear all**: every song, every pattern and the settings, in three stages (`0x05bedc`, `0x05be34`, `0x05c042`); no question, no undo ([U7](#U7)) | **no** | code |
| N8 | `F0 43 20 5F 01 ss 00 F7` | `0x05df3c` → `0x05cf06` | send song `ss`, or all songs with `7F`; an invalid number is answered with an error code | yes: song request | documented; code (the error) |
| N9 | `F0 43 20 5F 02 pp 00 F7` | `0x05df64` → `0x05e59c` | send pattern `pp`, or all with `7F` | yes: pattern request | documented; code |
| N10 | `F0 43 20 5F 03 00 00 F7` | `0x05df7a` → `0x05e9d4` | send the setup block (`F0 43 00 5F 00 25 03 00 00 …`) | yes: setup request | documented; code |
| N11 | `F0 43 20 5F 04 00 00 F7` | `0x05df7e` → `0x05df80` | send everything: all songs, all patterns, then the setup block | yes: all request | documented; code |
| N12 | `F0 43 20 5F 05 00 00 F7`, `… 05 01 00 F7`, `… 05 01 01 F7` | `0x05dfae` | send the song information (`0x05dfde`, a 320-byte frame, count `02 40`), or the information for patterns 1–32 or 33–64 (`0x05e24c`, 512 bytes, count `04 00`) | yes: information request | documented; code |
| N13 | `F0 43 30 5F 00 00 00 F7` | `0x05e47c` → `0x05e484` | answered with `F0 43 10 5F 00 00 00 dd F7`, `dd` = `01` in bulk mode, `00` not. Taken in any state | yes: bulk mode request | documented; code |

Two details are in the code only: after a clear, `0x05e510` sends `F0 43 10 5F 08 <op> 00 00 F7`, though the
List Book marks the clear commands as not transmitted; and N1 and N2 take `7E` as "the current one" [code; untested
on hardware].

### Native sequencer bulk protocol

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | Frame | `F0 43 00 5F bb bb aa aa aa <data> cc F7`: byte count (high, low), three address bytes, data, checksum. The code rebuilds the count as `bb_high × 128 + bb_low` | documented; code |
| P2 | Packing | the 8-bit data is carried 7 bits a byte (`0x05d0e0` packs it on the way out). A song or pattern block is 147 bytes on the wire (count `01 13`), which is what one 128-byte block of user memory becomes, 7 bytes to 8; the setup block's 37 bytes are 32 the same way | documented (147, the conversion); code (the packer, the 128-byte blocks); inferred (the arithmetic) |
| P3 | Checksum | two's complement, 7 bits: count, address, data and checksum add to a number whose low 7 bits are zero. Sending, the sum builds up at `0x605bb6` and `0x05d294` writes `(−sum) & 7F`, then `F7`. Receiving, the sum at `0x605bb8` starts from the two count and three address bytes, takes each data byte, and is compared with the last byte (`0x05ec2c`, `0x05d58e`); a mismatch drops the block | documented (the rule, in the List Book's XG section, and the checksum byte in every `5F` frame); code |
| P4 | Bulk mode first | every form except N4 and N13 returns at once unless the flag at `0x600ee4` is set, so a host sends N4 (on), the data or requests, then N4 (off). A QY70's own dump sends bulk mode on first | code; documented (the Data Filer's "Now Bulk Mode" display) |
| P5 | Blocks | the last song and pattern block numbers received are kept at `0x600ee5` and `0x600ee8` (`FF` when idle); a new object number clears that object before its data is stored, and `7F` closes the transfer | code |
| P6 | No reply on the wire | receiving a block sends nothing back. The codes written to `0x606849` are screen messages, shown by `0x06ef6a` through the table at `0xc6a62`: `17` Checksum Error, `18` MIDI Data Error, `0C` Memory Full, `2A` Completed !, `2C` Transmitting.., `2D` Receiving... On a bad block `0x05d510` shows the message, empties the receive buffers and stops the transfer; no MIDI goes out on that path (code; "nothing sent" is inferred from the absence of any serial write there) | code; inferred |
| P7 | Memory full | while the sequencer memory in use (`0x601ff6`) is `0x677` or more, a block is refused and `Memory Full` is shown (code `0C`) | code |
| P8 | Refused, silently | bulk mode on, sent while the unit is on any other page, playing or recording, gets no answer, and the data after it is dropped too ([menu map](https://wiki.jamtronix.com/qy70/menu-map/index.md#X4)) | code |
| P9 | Output ports | the table at `0x13ce` (8 entries, chosen by `0x605b7b`) picks the routine that queues bytes to one of the CPU's two serial channels, MIDI OUT or TO HOST, a whole buffer or one byte; it passes the bytes through unchanged | code |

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
- The `5F` forms were read from the whole branch tree of `FUN_05ce14`, with the bulk-mode gate, the checksum and
  the song and pattern limits (20 and 64) checked byte by byte in the listing; each form was then matched against
  the List Book's address table [code; documented].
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
| Q7 | When the QY70 sends a dump, does it wait for anything between blocks? A capture of a QY70-to-QY70 or Data Filer transfer would show it |
| Q8 | Is the setup block really packed 32-into-37 (N3, P2), and does a dump of it from a unit carry count `00 25`? |
| Q9 | Does a unit accept `7E` ("current") as the song or pattern number in a bulk dump (N1, N2), and what does it send after a clear (the `08` reply)? |
