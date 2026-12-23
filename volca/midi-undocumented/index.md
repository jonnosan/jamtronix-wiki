# Korg volca bass and volca beats: undocumented MIDI

## Summary

Korg's charts for both models mark every Transmitted column ✕ and System Exclusive ✕ / ✕. The firmware of both
has:

- a **MIDI transmitter** feeding an unpopulated MIDI OUT;
- answers to the **Identity Request** and Korg's **Search Device** request;
- a **pattern librarian** of four SysEx functions: request or load the current pattern, request or load one of
  the eight memories.

Everything here is read from the firmware; on the beats the SysEx path was also run in a CPU emulator. Nothing was
sent to a unit. The two loads are receive-only, so they should work on a stock unit through MIDI IN; every dump
and reply needs a MIDI OUT fitted.

`g` below is the unit's MIDI channel minus 1. `mm` is the model byte: `1F` volca bass, `1E` volca beats.

## Messages

### Transmitted

| ID | Message | When | Model | Tag |
|---|---|---|---|---|
| U1 | `F8` Timing Clock | from the internal clock | both | code |
| U2 | `FA` Start, `FC` Stop | transport | both | code |
| U3 | `F2` Song Position | position (beats: behind a flag) | both | code |
| U4 | `FE` Active Sensing | sent by the application | both | code |
| U5 | `9g nn 7F` Note On, `8g nn 00` Note Off | every sequencer step that sounds | bass | code |
| U6 | `Bg cc vv`, cc 40–48 | knob movements | bass | code |
| U7 | SysEx replies and dumps | below | both | code |

Clock and SysEx share one transmit queue, so a dump captured while the clock runs can have `F8` or `FE` bytes
inside it: strip bytes of `F8` and above before unpacking.

### SysEx

Header `F0 42 3g 00 01 mm`. A message whose `g` is not the unit's own channel is ignored with no reply. After the
header exactly four function bytes are accepted. (The bass's factory test, once entered by hand, listens for
`F0 42 22 22 03 nn F7` instead; see [menu-map.md](https://wiki.jamtronix.com/volca/menu-map/index.md), N4.)

| ID | Message | Length | What the unit does | Tag |
|---|---|---|---|---|
| U8 | `… 10 F7` | 8 | sends U10 from the working pattern | code |
| U9 | `… 1C nn F7`, nn 0–7 | 9 | sends U11 from memory nn | code |
| U10 | `… 40 <data> F7` | bass 301, beats 594 | as a load: stops the sequencer when `40` arrives, writes the bytes into the working pattern as they come, replies U12, then applies the pattern. No memory is written | code |
| U11 | `… 4C nn <data> F7` | bass 302, beats 595 | as a load: writes the bytes into memory nn (RAM) as they come, replies U12. The working pattern is not refreshed, even if nn is the selected memory, and playback continues | code |
| U12 | `… 23 F7` | 8 | reply: data load completed | code |
| U13 | `… 26 F7` | 8 | reply: data format error. Sent for any other function byte, nn above 7, `F7` before the last data byte, or a data byte after the last | code |
| U14 | `F0 7E <g or 7F> 06 01 F7` | 6 | Identity Reply `F0 7E 0g 06 02 42 mm 01 00 00 01 00 vv 00 F7` (vv = `02` on bass 1.02, `04` on beats 1.04) | code |
| U15 | `F0 42 50 00 ee F7` | 6 | Search Device reply `F0 42 50 01 0g ee mm 01 00 00 01 00 vv 00 F7` | code |

`<data>` is one pattern (bass 256 bytes, beats 512; layouts in [file-formats.md](https://wiki.jamtronix.com/volca/file-formats/index.md)) in Korg's usual
7-bit packing: each group of up to seven data bytes is preceded by one byte holding their top bits, bit 0 for the
first. The last group is short, not padded: 256 bytes become 293, 512 become 586. There is no checksum.

The function bytes are the ones Korg documents for other products (`10` / `40` current pattern, `1C` / `4C` one
pattern: [volca fm2 MIDI implementation](https://www.korg.com/us/support/download/manual/0/892/4952/)). The
status replies (`23` load completed, `26` format error) and the 7-bit packing are also in the
[volca sample2 MIDI implementation](https://www.korg.com/us/support/download/manual/0/867/4951/).

### What a load does and does not check

| ID | Point | Behaviour | Tag |
|---|---|---|---|
| U16 | Validation | none beyond the channel, nn and the byte count. No magic, range or checksum test | code |
| U17 | Staging | none: bytes land as they arrive, so a message cut short leaves a partly written pattern (and gets U13) | code |
| U18 | Cut before any data | `40 F7` gets no reply on either model and has already stopped the sequencer; on the beats `4C F7` and `1C F7` also get none (bass: not read) | code |
| U19 | Other status bytes inside a message | real-time bytes pass through; any other status byte below `F0` ends the message silently | code |
| U20 | `40` while the sequencer is started again during the transfer | U12 is sent and the bytes are stored, but the derived state (active steps, flags, group) is not refreshed | code |
| U21 | Persistence | memories are written to flash only in the power-off sequence. At the next power-on a stored pattern is accepted only with correct framing; otherwise that memory returns to its previous contents or the factory pattern | code |
| U22 | A `10` dump | carries a few fields as they were at the last select, write or load, not as currently edited (bass: VCO group and active steps; beats: flags, stored PCM speeds, active steps) | code |

There is no message for the global settings, and no "all data" message.

## How it was found

The receive state machine of each image was read in full, from the header match (`42` then `50` or `3g`; `7E …
06 01`) to the `F7` dispatch that builds each reply, and the transmit side from the queue routine and each status
byte it is called with. For the pattern functions two readers worked independently, one from the sequencer's
reads and one from the edit, save and load writes, and a third re-read every claim in a fresh disassembly. On the
beats the receive and reply routines were also run in a CPU emulator with crafted messages (peripherals as plain
memory, no interrupts).

Pitfall worth knowing: the update stream has "fill" packets (see [boot-and-firmware.md](https://wiki.jamtronix.com/volca/boot-and-firmware/index.md)). A
decoder that skips them produces a bass image that is correct only below `0xB800`.

## Open questions

- Whether a stock unit acts on U10 / U11 as the code reads, including at full MIDI speed (the receiver takes one
  byte per main-loop pass from a 256-byte ring).
- Byte-exact dumps from a unit with the MIDI OUT fitted, stopped and playing.
- What the beats sends besides clock and transport. A single read of its image found a Note On per trigger and
  CCs from the level and PCM-speed knobs; that read was not re-checked. Notes are also reported in the comments of
  a [MIDI OUT modification write-up](http://blog.utopianlabs.com/2013/09/korg-volca-beats-midi-out/).
- A Gearspace thread ([Volca (sample) firmware hack?](https://gearspace.com/threads/volca-sample-firmware-hack.1232112/))
  is reported to say that the fm, sample, kick and beats have undocumented SysEx pattern dumps needing a MIDI OUT
  modification. (reported; known here from search excerpts only, the thread itself was not read)
