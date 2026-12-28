# ESI: undocumented MIDI

## Summary

The ESI's MIDI command surface is larger than E-mu's chart, which marks System Exclusive "no" in both directions and
lists only the sample dump ([midi-documented.md](https://wiki.jamtronix.com/esi/midi-documented/index.md)). A headless 68000 disassembly of OS 3.02 shows
the unit receives two SysEx families behind a device-id gate — an E-mu manufacturer frame with a six-command set, and
the full MIDI Sample Dump Standard — into a 511-byte bounded receive buffer (drop-on-overflow). One of the E-mu
commands replies. A 2001 report of editing an ESI "over SysEx", zones excepted, is consistent with this
([Sound On Sound, Dec 2001](https://www.soundonsound.com/techniques/emu-esi-samplers-masterclass)).

The surface is structurally identical in OS 1.04, 2.10, 3.0 and 3.02; only addresses move. Two further undocumented
items sit beside it: a Program-Change "REMOTE LOAD" bank load, and a debug monitor that is compiled in but dormant.

**No remote front panel is exposed over MIDI**: nothing reads the display and nothing injects key presses, unlike EOS
on the [E6400](https://wiki.jamtronix.com/e6400/index.md). The nearest is a partial "remote data knob" (cmd 2 below), which sets the value of whatever
field is already selected on the unit, but cannot choose the field and returns nothing.

Nothing was tried on a unit.

## Messages

The unit receives two SysEx families behind a device-id gate, and beside them sit a Program-Change bank load and
a debug monitor that is present but, in 3.02, never armed.

### E-mu manufacturer SysEx and the Sample Dump Standard

The SysEx dispatch at `0x671a0` routes an incoming System Exclusive message to one parser. For the E-mu family the
frame is the manufacturer byte `18`, a product byte `20`, a device-id byte (compared with the stored device id at
`0xf85264`), then a command number; the parser accepts command numbers 0 to 5 only (`buf[3] < 6`). The Sample Dump
Standard arrives on the separate universal `F0 7E` path.

| ID | Command | Bytes | Replies | What it does | Tag |
|---|---|---|---|---|---|
| M1 | cmd 0 / cmd 1 | `F0 18 20 dev 00` or `… 01` | no | accepted but do nothing; never implemented in any OS version | code |
| M2 | cmd 2 — set selected field value ("remote data knob") | `F0 18 20 dev 02 lo hi` | no | sets the value of the field already selected on the unit; cannot select a field, no readback | code |
| M3 | cmd 3 — master volume | `F0 18 20 dev 03 lo hi` | no | sets master volume | code |
| M4 | cmd 4 — clear edit flag | `F0 18 20 dev 04` | no | clears the edit flag | code |
| M5 | cmd 5 — catalogue / name dump | `F0 18 20 dev 05 sub …` | yes: `F0 18 20 dev 12 sub {name records} F7` | returns the names of drives, banks, presets or samples (by sub-command) | code |
| M6 | Sample Dump Standard | `F0 7E ch {01 header / 02 data / 03 request / 7C–7F handshake}` | yes (a request is answered with `02` data packets) | universal MIDI SDS; the channel byte is not compared on this path | code |

The catalogue dump (M5) is a transmit path, so "receive only" understates the unit: it answers a name request with a
`12` reply frame.

### MIDI Program-Change bank load ("REMOTE LOAD")

Separate from SysEx, and not a host data push. A Program Change whose number equals a configurable magic value (the
stored number at `0xf85279`, less one) arms a flag (`0xf8527c`); the next Program Change received then loads that bank
number from the sampler's **own attached SCSI or floppy drive**. No SysEx, no host payload. It is entry 6 of the MIDI
dispatch table (`0x34422` → the loader at `0x2fe08`), labelled by the string "REMOTE LOAD" at `0x2fde6`. In OS 1.04
the string reads "REMOTE COMMAND" and the handler is a different routine (at `0x2C730`), reached when the dispatch byte is `0x13` (19); the "REMOTE LOAD" form, with the
loader at `0x2FE08`, runs from OS 2.10 onward.

| ID | Item | What is known | Tag |
|---|---|---|---|
| R1 | REMOTE LOAD | arm with a magic Program Change, then a Program Change loads that bank from the unit's own drive; no host transfer | code |

### A dormant 68000 debug monitor

The image carries a complete GDB-like debug monitor (help text at `0x64100`): read/write CPU registers, read memory in
byte/word/long and write it back, continue, single-step, dump the two sound-chip register sets, dump sound memory, all
with `$…#checksum` framing. It installs on the CPU exception vectors (several TRAPs, trace, the autovectors and the
exception range) so that a trap would break into its REPL at `0x65252`. **It is never armed in 3.02**:
its single arming routine at `0x63566` — which configures the mailbox, installs the vectors and breaks in — has zero
references anywhere in the 512 KB image, confirmed by an exhaustive scan for every kind of reference (call, jump,
pushed address, data pointer, immediate). So 3.02 enters it over no interface; only a development build, a
debug-ROM variant or a RAM patch jumping to `0x63566` would reach it.

Its transport would be a passive dual-port-RAM mailbox at physical address `0x7F000` (64-byte blocks, 60-byte payload,
status words in shared RAM), which nothing else in the image touches — not the SCSI controller, not the sound chips.
`0x7F000` lies in the top 4 KB of the 0–`0x7FFFF` EPROM window, so it cannot be a plain EPROM decode: the mailbox is a
separate dual-port-RAM device, and how its decode relates to the EPROM space, and which connector answers there, is not
known (it needs the schematic). The monitor code and mailbox are present and byte-identical in all four OS versions; the
scan for callers was run on 3.02 only, so that the monitor is dormant in 1.04, 2.10 and 3.0 too is inferred from the
byte-identity. It is not reachable over MIDI.

| ID | Item | What is known | Tag |
|---|---|---|---|
| D1 | Debug monitor | compiled in, byte-identical in all four versions, installs on the exception vectors; in 3.02 its only arming routine has no callers, so it is dormant there | code; inferred (dormant in 1.04, 2.10 and 3.0, from the byte-identity) |
| D2 | Mailbox | the monitor's transport is a separate dual-port-RAM device at `0x7F000`, inside the EPROM window, untouched by the rest of the image | code; the hardware behind `0x7F000` is inferred |

### Cross-version

| ID | Item | What is known | Tag |
|---|---|---|---|
| V1 | Same surface everywhere | the SysEx command set (cmd 0–5 plus SDS), the device-id gate, the 511-byte buffer, the catalogue reply, REMOTE LOAD and the dormant monitor are all present in OS 1.04, 2.10, 3.0 and 3.02; only addresses move | code |
| V2 | No growth | cmd 0 and cmd 1 are accepted no-ops in every version, and no command of 6 or higher exists in any version | code |

## How it was found

The SysEx dispatch, the command parser, the Program-Change handler and the debug-monitor code were read from a
headless 68000 disassembly of OS 3.02, with the same regions in OS 1.04, 2.10 and 3.0 compared to confirm the
surface does not change across versions. The monitor was shown to be dormant by scanning the whole 512 KB image
for any reference to its arming routine and finding none. Nothing was tried on a unit.

## Open questions

| ID | Question |
|---|---|
| Q1 | Which connector, if any, physically decodes the debug mailbox at `0x7F000`, an address inside the 512 KB program window, and how that decode relates to the EPROMs (needs the ESI schematic) |
| Q2 | The full set of sub-commands the catalogue dump (cmd 5) answers, beyond drives, banks, presets and samples |
| Q3 | Whether the diagnostics' serial test sends anything a connected device would act on |
| Q4 | Whether 1.04, 2.10 and 3.0 also leave the monitor's arming routine uncalled, by a caller scan of each image |
