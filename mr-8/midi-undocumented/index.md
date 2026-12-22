# Fostex MR-8: undocumented MIDI

Everything the firmware sends that no maker's document for this device describes. The MR-8 is **transmit only**, so
this is all outbound: there is no received-message surface to document.

## Summary

The MR-8's MIDI OUT is a sync-master port, and it does more than the retail "MTC / MIDI clock sync" line says:

- It transmits **transport** (Start, Continue, Stop), **Song Position Pointer**, **MTC quarter-frame**,
  **24-PPQN MIDI clock (`0xF8`)**, and two **Universal Real-Time SysEx** messages — **MIDI Machine Control** and an
  **MTC Full Message**.
- The `Midi Sync Out` setting (Off / On / MTC) picks the mode: **On** makes the MR-8 a 24-PPQN **MIDI-clock master**
  (clock + transport + Song Position Pointer); **MTC** makes it an MTC master (quarter-frame + Full Message). So the
  maker's "MTC / MIDI clock sync out" line is accurate.
- There is **no proprietary Fostex SysEx**: the only two SysEx builders in the image are the two Universal
  Real-Time ones below.

None of this can be used to control the MR-8: there is no MIDI IN, and the USB interface carries only the card's
files (no MIDI, HID, CDC or SCSI class, and no inbound command parser was found). So the value here is
documentation of what a sync master puts on the wire, not a remote-control capability.

## Messages

All transmit. Every byte goes out through the on-chip serial port; the send primitive is `FUN_8c4207d2(buf, len)`,
which waits for the transmit-ready bit (`0xA4000158 & 0x20`) and writes each byte to the data register
(`0xA4000156`). Transport and locate are dispatched through a table of sender function pointers at `0x8C40d240`.

| ID | Message | When it is sent | Builder | Tag |
|---|---|---|---|---|
| U1 | Start `0xFA` | play started from the top of the song | `FUN_8c4206e8` (single real-time byte) | code |
| U2 | Continue `0xFB` | play started from a locate point (after an SPP) | `FUN_8c4206e8` | code |
| U3 | Stop `0xFC` | transport stopped | `FUN_8c4206e8`, via the stop handlers (e.g. `FUN_8c40d80c`) | code |
| U4 | Song Position Pointer `0xF2 lsb msb` | before a Continue, and on locate | `FUN_8c420c2e`; the position is a bar:beat:tick → MIDI-clock count over the tempo map (`FUN_8c412754`) | code |
| U5 | MTC quarter-frame `0xF1` ×8 | running timecode while playing (MTC mode); the frame-rate bits ride in the last frame | `FUN_8c420818` | code |
| U5b | MIDI Clock `0xF8` | 24 PPQN while playing, when `Midi Sync Out = On` (clock mode) | `FUN_8c420b9a`, called from the sync tick `FUN_8c41345c`; it writes `0xF8` straight to the transmit data register (`0xA4000156`) rather than through the send primitive | code |
| U6 | MTC Full Message `F0 7F 7F 01 01 <hr> <mn> <sc> <fr> F7` | on locate (a jump to a new position) | `FUN_8c420d10` | code |
| U7 | MIDI Machine Control `F0 7F 7F 06 <cmd> F7` | the builder takes the command byte as its argument and is called from exactly two sites, so the only MMC commands emitted are **STOP (`01`)** and **PLAY (`02`)** | `FUN_8c42074c` | code |

U6 and U7 are **Universal Real-Time SysEx** (`F0 7F 7F …`): sub-ID `01` is MTC (`01` = Full Message, the hours byte
carrying the frame-rate bits), sub-ID `06` is MIDI Machine Control. The MR-8 is the transport master, so it sends
only MMC STOP and PLAY — it never emits a locate, record or other MMC command.

The **MTC frame rate** (the `MTC FrameRate` setup item) selects among the four standard rates (24 / 25 / 29.97-drop /
30 fps). The chosen rate's bits are held in a table indexed by the setting and OR'd into the hours byte of the last
quarter-frame and of the Full Message, in the standard MTC positions (bits 5–6).

## How it was found

Read from the v1.21 image in Ghidra 12.2 (SuperH, little-endian), with the image based at its runtime address
`0x8C400000` so that the internal pointers resolve. The serial transmit primitive and the sender pointer table were
followed to every caller:

- The transmit surface was enumerated from both the send primitive's callers *and* the transmit data register: the
  sync tick `FUN_8c41345c` has two branches — a clock branch (`FUN_8c420b9a`, which writes `0xF8` directly to the
  data register) and an MTC branch (`FUN_8c420818`) — so the clock and the MTC quarter-frame are alternatives chosen
  by the `Midi Sync Out` setting. Enumerating senders only through the shared send helper would miss the clock
  branch, which writes the register itself.
- The only two functions that build a SysEx frame feeding the serial port are `FUN_8c420d10` (MTC Full) and
  `FUN_8c42074c` (MMC); there is no manufacturer SysEx.
- No MIDI-receive state machine exists (consistent with the hardware having no MIDI IN): the byte-compare sites that
  looked like a status-byte parser are in a data region, not code.

## Open questions

| ID | Question |
|---|---|
| Q1 | `Bar Offset` (a setup-menu setting handled inside the menu engine `FUN_8c42e2d8`) shifts the bar number assigned to the song start, so the transmitted SPP/MTC bar is offset. Its exact arithmetic was not traced — a short bench check (set it, watch the SPP/bar) is cheaper than reversing the menu table |
| Q2 | Confirm the transmit set on a real unit (which messages appear for play-from-top vs play-from-locate, and the MMC command bytes actually used) |
