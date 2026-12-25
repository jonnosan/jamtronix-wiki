# Novation Drum Station: undocumented MIDI

Read from the v1.3 program with a recursive-descent disassembly over
[MAME's MN1880 decoder](https://github.com/mamedev/mame/blob/master/src/devices/cpu/mn1880/mn1880d.cpp). About
40% of the 32 KB program is reached that way (seeding the main loop's task table as well as the vectors);
the rest is data tables, the ADSP-2181 download image, and code reached only through further indirect jumps. All
code lives in `0x0000`–`0x7FFF` and the program space is big-endian (see [hardware.md](https://wiki.jamtronix.com/drum-station/hardware/index.md)); data
addresses are the CPU's internal/RAM space.

## Summary

- MIDI in is handled by a UART-receive interrupt that fills a 32-byte ring buffer; a running-status parser
  consumes it (code).
- SysEx uses Novation's manufacturer ID `00 20 29` after a fixed `F0 00 20 29 02 01 <command>` header, and a
  nibble-split payload (each image byte sent as two MIDI bytes, high nibble first). Two commands are read from the
  code: `0x22` (single-program dump) and `0x11` (bulk dump). Each is both received and transmitted, but
  transmission is triggered only from the panel's dump function, not by any received message, so there is **no
  dump-request command and the unit does not reply to one** (code).
- Against the usual targets: **test/service mode** — none found, after checking the four places one could live
  (the power-on key test, the SysEx command set, the key decoder, and the main loop's task scheduler — see
  [boot-and-firmware.md](https://wiki.jamtronix.com/drum-station/boot-and-firmware/index.md)); **screen read** — none (the display is two 7-segment digits and
  eight LEDs, multiplexed from RAM); **button-press inject** — none (code).

## Messages

### MIDI receive path (code)

| ID | Item | What | Tag |
|---|---|---|---|
| R1 | Receive interrupt | the UART-receive ISR reads the incoming byte and, if it is `<= 0xF7`, stores it in a **32-byte ring buffer** (separate write and read pointers, power-of-two wrap, an overflow flag) | code (20 Dec 2026) |
| R2 | Real-time bypass | bytes `> 0xF7` (System Real-Time, `0xF8`–`0xFF`) are **not buffered**: they are dispatched immediately from the ISR, so clock and start/stop are handled even inside a SysEx stream | code (20 Dec 2026) |
| R3 | Parser | the main loop pulls one byte at a time and runs a **running-status** state machine, then dispatches on the status byte; `0xF0` and `0xF7` go to the SysEx start and end/commit handlers, and SysEx data bytes are nibble-accumulated | code (20 Dec 2026) |
| R4 | Send one byte | a small routine waits for the UART transmit-ready flag, then writes one byte to the serial data register — the primitive every transmitted dump is built from | code (20 Dec 2026) |

### SysEx handler (code)

A state machine consumes the SysEx bytes two at a time and checks a fixed header before any command byte:

| ID | Header bytes | Meaning | Tag |
|---|---|---|---|
| H1 | `F0` | start of SysEx | documented (MIDI) |
| H2 | `00 20 29` | Novation's manufacturer ID | code (checked byte-by-byte) |
| H3 | `02 01` | fixed bytes after the ID (a model / protocol pair); any other value makes the handler ignore the message | code (20 Dec 2026) |
| H4 | `<command>` | the command byte (below) | code (20 Dec 2026) |

The header is matched in **pairs** — `00 20`, then `29 02`, then `01 <command>` — and anything that fails a check
puts the handler into an "ignore until EOX" state. At the command step only one value is tested, `0x22`; **any
other command byte is treated as the bulk dump**. So the receive side has exactly two shapes (single program and
bulk) and no further command is looked for — there is no hidden or test SysEx command (code).

#### Commands

| ID | Command | Payload | Notes | Tag |
|---|---|---|---|---|
| U1 | `0x22` | **140 data bytes**, nibble-split → a 288-byte wire message (`F0 00 20 29 02 01 22` + 140×2 nibble bytes + `F7`). This is exactly the one published dump. | a single program. On receive it lands in a RAM buffer; at EOX the program number is checked against 25 (`0x19`, the factory/user slot boundary) and stored only into a user slot | code (20 Dec 2026) |
| U2 | `0x11` | **2048 data bytes**, nibble-split | a bulk / all-programs dump (the manual's "SA" save type carries the MIDI channels too). `0x11` is the byte the transmitter sends; on receive, bulk is the "not `0x22`" default | code (20 Dec 2026) |

Each command has both a receive path and a transmit routine, but they are **independent**: the receive path
stores an incoming dump into RAM at EOX, and the transmit routines are each called from exactly one place — the
**panel's dump function** (a save-type flag chooses single vs bulk). No received message reaches a transmitter, so
there is **no dump-request command**, and the unit **does not reply** to one: it sends a dump only when the user
runs a SysEx dump from the panel, as the manual describes (code).

#### Nibble split (code)

Each image byte is carried as **two MIDI bytes, high nibble first**, each in the range `0x00`–`0x0F`. The handler
rebuilds a byte by swapping the nibbles of the first and OR-ing the second (`xch4` then `or`), which is why every
payload byte of a dump file is `0x00`–`0x0F`. The layout is in [file-formats.md](https://wiki.jamtronix.com/drum-station/file-formats/index.md).

## How it was found

By disassembling the v1.3 program ROM (read from one unit's EPROM) from its interrupt and reset vectors with a
recursive-descent pass over MAME's MN1880 decoder, following calls and branches so data between routines does not
throw the listing out of step. An unofficial firmware that adds commands is in [firmware-1.4.md](https://wiki.jamtronix.com/drum-station/firmware-1.4/index.md).

## Open questions

| ID | Question |
|---|---|
| Q1 | The byte layout inside the 140-byte program and the 2048-byte bulk dump |
| Q2 | What the receive path does with the System Real-Time bytes it dispatches immediately (clock / start / stop), given the unit has no sequencer |
