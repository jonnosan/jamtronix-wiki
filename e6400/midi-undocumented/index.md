# E6400: undocumented MIDI

Everything EOS 4.62 accepts or sends over MIDI that E-mu's EOS documents don't describe. Firmware addresses are
for EOS 4.62 (Classic). The E-mu manufacturer ID is `18`; `dd` is the unit's device ID.

## Summary

| ID | Find | What it gives you | Tag |
|---|---|---|---|
| X1 | **Remote front panel** ("PEPtalk"), E-mu product `7F` (`F0 18 7F dd ss cc …`). Session, keys, wheel, screen and LED read were public before this page (see below) | press any button, turn the wheel, read the screen, read/set LEDs, forward the unit's own key and wheel events to the remote, show messages: the whole UI from a computer | measured 11–14 Dec 2026 (main commands); code (the rest) |
| X2 | **Remote disk** commands `05`, `06`, `07` under product `21` | list drives/folders/banks/items; load a bank, preset, sample or sequence; save the RAM bank; audition from disk | code (also in 4.10a) |
| X3 | Screen read in the editor command space (`55 00 00 04`) | the LCD as 10 messages, with a settable pause | code |
| X4 | Open-loop preset dump (`55 0F`) and a fifth dump subcommand (`55 0D 05`) | preset dumps over a one-way cable | code |
| X5 | `55 77` | re-selects the current sequence when stopped | code |
| X6 | Product `21` commands `00`–`03` | three empty hooks and a level setting | code |
| X7 | MIDI over SCSI (SMDI `0200`, E-mu `F202`) | all of the above from a SCSI host | code; measured 23 Dec 2026 (`F202`: the remote panel) |
| X8 | **Sent** on preset select for each external MIDI link: CC 7, CC 10 and controllers A–D | an external module's level, pan and controllers set from the preset | code |

With X1 and the documented editor protocol, stock EOS 4.62 can be operated entirely from a computer: every screen
can be read and every button pressed. Anything the documented SysEx can't reach (arming a track, sequencer setup
pages, naming, sampling) can be done by stepping through the screens.

## Messages

### Remote front panel: product `7F` (`F0 18 7F dd ss cc … F7`)

E-mu called this protocol **PEPtalk** and described it in a 1996 document that has not been published
[reported: [lentferj/eosed](https://github.com/lentferj/eosed)]. None of E-mu's public EOS documents covers it.
[Ray Bellis](https://www.emu.tools/#/e-remote) has since reverse-engineered and extended that document against EOS
firmware (his updated *SMDIPepTalk*, W14 in [sources.md](https://wiki.jamtronix.com/e6400/sources/index.md)); the fuller decode of the graphics commands
(P5, [below](#graphics-commands-30)) is from it. Its everyday commands were worked out from traffic before this
page, mostly on Ultra units:

All rows: reported (the linked projects), unless a row says otherwise.

| ID | Earlier public work | What it covers |
|---|---|---|
| E1 | [midimachines, "Talking SysEx with E-MU Ultra" (2016)](https://midimachines.wordpress.com/2016/04/30/arduino-midi-and-sampler-ultra-series/) | the session open (`10`) and its `7F 11 00 08` reply, close, and key press/release messages, captured between an Ultra and a Windows program called E-remote |
| E2 | [Ray Bellis's e-remote on emu.tools](https://www.emu.tools/#/e-remote) | a browser front panel over Web MIDI: session open and close, key and rotary events, LED read, full and run-length-coded screen reads (`10`, `11`, `40`, `43`, `50`–`52`, `60`/`61`, `7F` status) |
| E3 | [chrispurusha/EmuUtility](https://github.com/chrispurusha/EmuUtility) | a macOS front-panel app (GPL-3.0): session, keys, rotary events, full and delta screen reads; notes from an E5000 |
| E4 | [lentferj/eosed](https://github.com/lentferj/eosed) | a terminal editor whose front-panel mode drives keys, wheel and the 240×64 screen (full and delta reads), reverse-engineered on an E4XT Ultra (EOS 4.70); the key map and screen captures are in the repo |

The E-mu Proteus 2000 family's published SysEx specification has a related remote-control set (open and close
session `10`/`11`, button, rotary and LED events) under its own product ID and framing [documented: W6 in
[sources.md](https://wiki.jamtronix.com/e6400/sources/index.md)]. The tables below come from reading the 4.62 receive handler, so they also list the
commands those clients don't use.

| ID | Rule | Tag |
|---|---|---|
| R1 | Accepted only when `dd` is the unit's own device ID (**not** `7F`) | code |
| R2 | `ss` is any byte; the unit echoes it in its replies, which have the form `F0 18 7F ss dd …` | code (0xF1DD5E); measured 11 and 14 Dec 2026 |
| R3 | Until a session is open, only `10` and `14` are accepted (a screen request before `10` or after `11` gets no reply) | code; measured 14 Dec 2026 |
| R4 | Handler 0xAEC6A queues the message; 0xAEE88 runs it; registered at boot from 0xAEC40 | code |

| ID | `cc` and arguments | Function | Tag |
|---|---|---|---|
| P1 | `00 ch note` | note off, straight to the voice allocator | code |
| P2 | `01 ch note vel` | note on, straight to the voice allocator | code |
| P3 | `10` | **open a session**: turns on the panel mirror (below) and sets a flow-control window of 0x400 bytes. Replies at once `F0 18 7F ss dd 7F 11 00 08 F7`, in 8–40 ms | measured 11 and 14 Dec 2026 |
| P4 | `11` | close the session | code; measured 14 Dec 2026 |
| P5 | `30 …` | **draw on the LCD** (E-mu's "Graphics Command"): a stream of canvas drawing operations — a 14-bit sub-command then 14-bit arguments, most starting with a canvas ID — run by EOS's own canvas code. The sub-command set is detailed [below](#graphics-commands-30). **Confirmed on our unit**: a filled or outlined rectangle drawn on canvas 1 appears on the live 240×64 screen and reads back through the `51` dump | code; decode [Ray Bellis, W14](https://wiki.jamtronix.com/e6400/sources/index.md); measured 19 Dec 2026 |
| P6 | **`40 kL kH p`** | **press (p = 1) or release (p = 0) front-panel key k** (14-bit, codes in the table below). Press then release is a real button press; there is no auto-repeat. Nothing is sent back for remote presses | measured 11 Dec 2026 (Master, soft keys, EXIT, cursors, Inc/Dec, and many more since) |
| P7 | `41 00 00 dL dH` | turn the **data wheel** by d (only the low 8 bits, signed, are used) | code |
| P8 | `41 01 00 vL vH` | set a 14-bit level (also reachable as `F0 18 21 dd 03`); probably the volume setting | code |
| P9 | `42 n f` | front-panel **LED** bit n of the LED latch: **f = 0 sets the bit, f = 1 clears it** (`f = 2` is inert; which bit value lights the LED is not checked). [Ray Bellis's doc (W14)](https://wiki.jamtronix.com/e6400/sources/index.md) models `42` instead as `<led-id> <Off/On/Flash>`, but reading the latch back with `60` shows plain set/clear on our unit | code; measured 19 Dec 2026 |
| P10 | `43 c vL vH` | post a **data-entry event** with code c and a signed 14-bit value (c = 1 is the data wheel) | code |
| P11 | **`51`** | **screen dump**. Reply `F0 18 7F ss dd 50 01 01 xL xH yL yH wL wH hL hH <bitmap> F7`, 2,212 bytes: x 0, y 0, w 240, h 64 as 14-bit LSB-first pairs, then the 240×64 bitmap as a stream of **7 bits per byte, MSB first, row by row**, 1 = dark pixel. Complete 0.73–0.75 s after the request on an idle unit (MIDI speed) | measured 11 and 14 Dec 2026 |
| P12 | `52` | compressed screen dump: same header; the bitmap as run lengths of alternating colour (`FF` = run continues) or the raw bitmap if that is smaller, 7-in-8 packed. A busy screen doesn't compress (2,212 bytes, 0.90 s) | code; measured 14 Dec 2026 |
| P13 | `60` | read the LEDs: reply `… 61 lL lH F7` | measured 11 and 14 Dec 2026 |
| P14 | `62` | read the level: reply `… 63 vL vH F7` | measured 14 Dec 2026 |
| P15 | `7F 00` / `7F 01` | toggle the panel's **input-event forwarding** flag (`0xF023D6` on our 4.63 build; reads `01` after `7F 00`, `00` after `7F 01`). [Ray Bellis's doc (W14)](https://wiki.jamtronix.com/e6400/sources/index.md) describes it as forwarding the unit's own key/wheel events back to the remote (the panel mirror, Q1/Q2); the mirror with keys pressed *on the unit* is still unobserved (Q9) | code; measured 19 Dec 2026 |
| P16 | `7F 09 v n ms` | repeat a data-wheel step n times, ms apart. v: bits 4–5 = step size 0–3, bit 6 = direction (set = up) | code |
| P17 | `7F 0B <text>` | show a **message box** with the text (< 128 characters) | code |
| P18 | `7F 0C` | close the message box | code |
| P19 | `7F 10 <6 labels>` | draw custom **soft-key labels**: six labels, up to 32 characters each as 14-bit pairs, in the six 40-pixel boxes along the bottom of the screen | code |

**What the unit sends while a session is open** [code]:

All rows: code (EOS 4.62), unless a row says otherwise.

| ID | Message | When |
|---|---|---|
| Q1 | `F0 18 7F ss dd 40 kL kH p F7` | every key press and release **on the unit's own panel** (the panel mirror) |
| Q2 | `F0 18 7F ss dd 43 class vL vH F7` | every wheel or other UI event on the unit |
| Q3 | `F0 18 7F ss dd 7F 11 nL nH F7` | flow control: the unit sums `(message length + 2)` over received messages and sends this once the total passes 512, with `n` = the accumulated count, then resets (measured `n` = 518). The mechanism is detailed in [Ray Bellis's doc (W14)](https://wiki.jamtronix.com/e6400/sources/index.md) (code; measured 19 Dec 2026) |

**Front-panel key codes** (rack model; from the key table at 0xDDB2A and the Panel Test names) [code; the mode keys,
soft keys, ENTER, EXIT, cursors and Inc/Dec measured 11–14 Dec 2026]:

All rows: code; the mode keys, soft keys, ENTER, EXIT, cursors and Inc/Dec also measured 11–14 Dec 2026, unless a row says otherwise.

| ID | Code | Button | ID | Code | Button |
|---|---|---|---|---|---|
| K1 | 88 | Preset Manage | K11 | 98, 100, 102, 104, 106, 108 | F1–F6 |
| K2 | 89 | Sample Manage | K12 | 105 / 107 | Previous / Next Page |
| K3 | 90 | Preset Edit | K13 | 109 | ENTER |
| K4 | 91 | Sample Edit | K14 | 110 / 111 / 112 / 113 | cursor up / left / right / down |
| K5 | 92 | Master | K15 | 114 / 115 | Decrement / Increment |
| K6 | 93 | Disk | K16 | 116–124, 126 | keypad 1–9, 0 |
| K7 | 94 | EXIT | K17 | 125 / 127 | keypad − / . |
| K8 | 95 / 96 / 99 | Assignable Keys 1–3 | K18 | 81–87, 97, 103 | unused |
| K9 | 101 | Audition | K19 | below 81 | **never send**: keyboard note codes on keyboard models; the table is indexed with code − 81 |

The buttons are read by E-mu's keyboard scanner chip as key numbers 80–127 of a keyboard matrix (see
[hardware.md](https://wiki.jamtronix.com/e6400/hardware/index.md)). Transport, Sequencer and Controls/FX events exist for the keyboard models but have no
button on the rack [code]. [Ray Bellis's doc (W14)](https://wiki.jamtronix.com/e6400/sources/index.md) gives the transport buttons as codes 0x51–0x57
(81–87; Play 0x55, Stop 0x54). On our rack unit, with a sequence in RAM and the Memory screen showing, a remote
`40` press of 0x55 did not start the sequence, while MIDI Start (`FA`) started it from the same screen
[measured 20 Dec 2026, by recording the outputs]: to start the sequencer remotely, send MIDI Start.

#### Graphics commands (`30`)

The `30` command is a general drawing interface to EOS's own canvas code: `F0 18 7F dd ss 30 <sub-command> <args…>
F7`, where the sub-command and every argument are 14-bit, LSB first. The sub-command set below is from
[Ray Bellis's updated *SMDIPepTalk*](https://wiki.jamtronix.com/e6400/sources/index.md) (W14), reverse-engineered against EOS firmware; the rows marked
*confirmed* were checked on our own unit (EOS 4.63) by drawing and reading the result back with the `51` screen dump.

Most sub-commands take a leading **canvas ID**; shape commands then take a **mode** (0 = erase with the background
pattern, 1 = outline with the pen pattern, 2 = fill with the fill pattern) and coordinates. A separate
**compositing mode** (copy, OR, invert, XOR, AND) and the three 8-byte fill/pen/background patterns can be set first.

| Sub | Draws | Tag |
|---|---|---|
| `02` | box around the canvas rectangle | Ray's doc (W14) |
| `03` | rectangle (mode, xmin, ymin, xmax, ymax) | **confirmed** (fill and outline) |
| `04` | line (mode, x0, y0, x1, y1) | Ray's doc (W14) |
| `05` | ellipse (mode, cx, cy, w, h) | Ray's doc (W14) |
| `06` | pixel line (packed 1-bit-per-pixel data) | Ray's doc (W14) |
| `07` / `16` | 32×32 / 16×16 bitmap (canvas, x, y, first-pixel): the bitmap inline, or, when the first value is 0x100 or more, a stored bitmap by index. **Index 0x100 + id draws the user bitmap with that id** (below) | **confirmed** (inline and by index) |
| `08` / `09` / `0A` | set the fill / pen / background pattern (8-byte tile) | Ray's doc (W14) |
| `0B` | set the canvas font | Ray's doc (W14) |
| `0C` | draw a string (canvas, x, y, text) | **confirmed** — with the default font; setting font 0 (`0B`) blanks it |
| `0D` | word-wrapped string in a rectangle (alignment, compositing override) | Ray's doc (W14) |
| `0E` | set the compositing mode | Ray's doc (W14) |
| `0F` | delete a canvas | Ray's doc (W14) |
| `10` | lock / unlock a screen for update (screen 1–3) | Ray's doc (W14); **optional** for a single draw on our unit |
| `11` | create a canvas (screen, canvas ID, rectangle) | Ray's doc (W14) |
| `12` | set the canvas clip rectangle | Ray's doc (W14) |
| `13` | rounded rectangle (mode, rectangle, corner radii) | Ray's doc (W14) |
| `17` / `18` | define a 32×32 / 16×16 user bitmap (layout below) | **confirmed** |

On our unit the visible 240×64 screen is **canvas 1**: a fill drawn there appears and reads back, while the same
draw on canvas 0, canvas 2–4 or a freshly created canvas changed nothing. A scribble stays until a screen change
repaints the whole LCD (a cursor key only repaints the region it touches). Confirmed on our unit: rectangles (fill
and outline), the string (`0C`, with the default font — setting font 0 blanks it), the 16×16 and 32×32 bitmaps
inline and by index, and the user bitmaps; the lock/unlock (`10`) is not needed for a single draw. Not yet checked:
whether `30` behaves the same on stock EOS 4.62 (ours ran 4.63, whose changes don't touch the drawing code [code]).

**User bitmaps.** A bitmap defined with `18` or `17` is drawn by `16` or `07` with first-pixel **0x100 + id**
[measured 20 Dec 2026]. Every value below is a 14-bit pair, LSB first, as in the rest of `30`:

| ID | Message (after `F0 18 7F dd ss 30`) | Meaning | Tag |
|---|---|---|---|
| B1 | `18 id <32 data values>` | define 16×16 user bitmap id 0–15: 32 data bytes, one bit per pixel; a 1 bit is a dark pixel | measured 20 Dec 2026 (ids 0 and 5); id range Ray's doc (W14) |
| B2 | `17 id 0 0 0 <128 data values>` | define 32×32 user bitmap id 0–7: three zero values after the id, so the data starts at byte 8 of the arguments; 128 data bytes, one bit per pixel | measured 20 Dec 2026 (id 0); id range Ray's doc (W14) |
| B3 | `16 canvas x y 0x100+id` / `07 canvas x y 0x100+id` | draw 16×16 / 32×32 user bitmap id at (x, y). Defining id 0 (and id 5) all blank made its index draw nothing; defining a corner block made the index draw exactly that block (32 of 256 pixels, and 128 of 1,024 for the 32×32) | measured 20 Dec 2026 |
| B4 | indices past the user ids | `16` drew something for every index tried, 0x100–0x117, and `07` for 0x100–0x113: the draw-by-index path works on our unit, although [Ray Bellis's doc (W14)](https://wiki.jamtronix.com/e6400/sources/index.md) wonders whether it works only on 4.62. Past 0x10F (`16`) it draws whatever lies beyond the user-bitmap store | measured 20 Dec 2026; inferred (what lies beyond) |

### Remote disk: product `21`, commands `05`–`07` (`F0 18 21 dd cc sub …`)

Fields after the subcommand: drive `d` (0–8, `7F` = current), then 14-bit LSB-first folder `f`, bank `b`, item `i`
and destination `t`. Queued like the editor messages; registered at boot (0xAE38A) and dispatched by 0xADF48 [code].

| ID | Message | Function | Tag |
|---|---|---|---|
| L1 | `05 00` | list drives | code; measured 23 Dec 2026 (answers) |
| L2 | `05 01 d` | list the drive's folders | code; measured 23 Dec 2026 (answers) |
| L3 | `05 02 d fL fH` | list the folder's banks | code; measured 23 Dec 2026 (answers) |
| L4 | `05 03` / `04` / `05 d fL fH bL bH` | list that bank's presets / samples / sequences | code |
| L5 | `05 06 d fL fH bL bH` | presets, samples and sequences together | code |
| L6 | `05 07 d` | the whole drive: its name, every folder, every bank in each, in one reply | code |
| L7 | `06 01 d fL fH bL bH` | **load a bank** (the same call as Magic Load). Tried once: no reply, and the RAM bank was unchanged seconds later; why is not known | code; measured 23 Dec 2026 (no effect seen) |
| L8 | `06 02 d f f b b iL iH tL tH` | load preset i from that bank into t (−1 = default) | code |
| L9 | `06 03 …` / `06 04 …` | load a sample / a sequence (same layout) | code |
| L10 | `06 11 d fL fH bL bH` | **save the RAM bank** to that drive, folder and bank number (the same save as the panel's) | code |
| L11 | `06 12` / `13` / `14 d f f b b iL iH` | save one preset / sample / sequence as a bank | code |
| L12 | `07 01 d f f b b iL iH t` | **audition** a preset (t = 0) or a sample from disk, until stopped | code |
| L13 | `07 02` | does nothing | code |

Replies [code]:

All rows: code (EOS 4.62), unless a row says otherwise.

| ID | Reply | Form |
|---|---|---|
| L14 | list | `F0 18 21 dd 12 tt`, then entries `09 L n n n 20 <16-character name>` (L = a type letter, D/F/B/P/S…; nnn = three ASCII digits; samples above 999 use x or y), then `F7` |
| L15 | error | `F0 18 21 dd 11 ee F7` |

### Other product-`21` commands outside the editor set (`F0 18 21 dd cc …`)

| ID | Message | Function | Tag |
|---|---|---|---|
| H1 | `00 kk` / `01 kk` | reach an **empty** function (0x10FCA4) with (0xC3 or 0xC0, kk): a stubbed button hook, superseded by product `7F`. [EOS 4.63](https://wiki.jamtronix.com/e6400/eos-4.63/index.md) hooks it (G4) | code |
| H2 | `02 vL vH` | reaches an empty function (0x10A16E) with a 14-bit value. [EOS 4.63](https://wiki.jamtronix.com/e6400/eos-4.63/index.md) hooks it (G5) | code |
| H3 | `03 vL vH` | sets a 14-bit level, the same as P8 (probably master volume) | code |

### Editor-protocol extras (`F0 18 21 dd 55 …`)

| ID | Message | Function | Tag |
|---|---|---|---|
| N1 | `55 00 xx 04` | **screen read**: the unit sends the 240×64 bitmap (1,920 bytes, 7-in-8 packed) as 10 messages `55 00 00 03 nn …`. A Proteus 2000-family "LCD Screen Dump" does the same with different bytes | code |
| N2 | `55 00 xx 05 vL vH` / `55 00 xx 06` | set / read the pause between N1's 10 messages, in ms (0–47, clamped; 47 at power-on). The read replies `55 00 00 05 vL vH`. A full read takes about 1.2 s at 47, 0.8 s at 0 | code (0xF045FE) |
| N3 | `55 00 xx 03 …` | screen data (the reply form; ignored when received) | code |
| N4 | `55 0D 05` | a fifth preset-dump subcommand; resets the dump state | code (0xF1C3C) |
| N5 | `55 0F …` | **the preset dump receiver without handshakes**: no ACK/NAK replies for the old format (for a one-way cable). The new format always replies. The Proteus 2000 family documents open-loop dumps | code |
| N6 | `55 77` | re-selects the current sequence when the sequencer is stopped (purpose unclear) | code |

### SysEx over SCSI (SMDI)

EOS is an SMDI target only: it never starts a SCSI conversation with anything but a disk. A host on the bus sends
SCSI SEND/RECEIVE carrying an `SMDI` header, a message ID and a 3-byte length (entry 0xB1AA2, table at 0x139FE0)
[code]. What was tried on a unit is in [scsi-smdi.md](https://wiki.jamtronix.com/e6400/scsi-smdi/index.md).

All rows: code (EOS 4.62), unless a row says otherwise.

| ID | SMDI message | Handler | Function |
|---|---|---|---|
| S1 | `0000` Master Identify | 0xB0D46 | replies Slave Identify |
| S2 | `0103`, `0105`, `0110`, `0120`, `0121`, `0122` | 0xAFAE6 | sample transfer state machine (next packet, abort, data packet, header request, header, begin) |
| S3 | `0123` | 0xB0D9A | send a sample to the host |
| S4 | `0124`, `0125` | 0xB0EFC, 0xB10CE | `0124` deletes a sample (measured 22 Dec 2026); `0125` not tried |
| S5 | **`0200` MIDI message** | 0xB1464 | up to 512 bytes of raw MIDI fed into the MIDI input ring as if from a port; E-mu `18 7F` and `18 21` SysEx gets the unit's own device ID patched in. So notes, CCs and every message in these files work over SCSI |
| S6 | `F200`, `F204` | 0xB158E, 0xB1A04 | E-mu extensions (not decoded) |
| S7 | **`F202`** | 0xB16B8 | E-mu SysEx over SCSI **with the replies returned over SCSI** (explicit cases for Identity and the panel's `51`, `60`, `62`); measured 23 Dec 2026, [scsi-smdi.md](https://wiki.jamtronix.com/e6400/scsi-smdi/index.md) (E1–E7) |

### Sent on preset select: external links

The manual says a MIDI (external) link sends a program change on its channel when the preset is selected, and that
its fades scale the MIDI volume it sends [documented, W2]. The preset-select code (0xFAB4A) also sends, for every
external link (a link element whose +0x19 holds its MIDI channel; [file-formats.md](https://wiki.jamtronix.com/e6400/file-formats/index.md), L7), **CC 7,
CC 10 and the preset's initial values of controllers A–D** (P7 there). A controller mapped to 0x20 or 0x21 goes out
as pitch bend or channel pressure instead of a CC [code; untried].

## How it was found

The 4.62 image was loaded into Ghidra as 68020 code at 0x10000 (7,056 functions after analysis). The MIDI parser's
SysEx path leads to a dispatcher (0x111BAE) that takes `F0 18 21 dd …` and a table of handlers registered at boot
by command byte; following every registration found the `05`–`07` and `55` handlers. A second registration, for E-mu
product `7F`, leads to the panel handler. Each command's bytes were read from its comparison, not guessed.

The panel protocol was then tried on a unit over MIDI (11 Dec 2026): a session opened with exactly the predicted
reply, and key presses, screen dumps and LED reads worked. A survey on 14 Dec 2026 timed every reply.

The command bytes agree with [Ray Bellis's e-remote](https://www.emu.tools/#/e-remote) (its command table, read from the page's code), and the screen format with [lentferj/eosed](https://github.com/lentferj/eosed)'s (240×64, seven bits per byte).

**It is almost certainly E-mu's EOS Link protocol** [inferred]. EOS Link (shipped October 1999) was Mac/PC
software that showed the sampler's front panel and operated it over SCSI, for any E4 with EOS 4.01 or later
[reported: [Sonicstate, 26 Oct 1999](https://sonicstate.com/news/1999/10/26/e-mu-ships-eos-link-software/)]. The SCSI path above carries exactly this SysEx with its replies, and 4.62 also
accepts it over MIDI. A compiled-out graphics stream in the drawing code (a queue at 0x37334 feeding three empty
stubs, 0xB37DC/E4/EC) looks like the sending half of P5, removed from release builds [code; inferred].

### Practical notes from driving a unit this way

| ID | Note | Tag |
|---|---|---|
| T1 | **A screen reply waits for the redraw.** After a key that changes the page, a `51` reply arrives 1.5 s (Master), 1.9 s (a soft key opening a settings page) or 2.4 s (EXIT) after the key, whenever it was requested; six or seven page changes 0.3 s apart delay it 3–6 s. A cursor key costs nothing | measured 14 Dec 2026 |
| T2 | **A reader that gives up early goes one screen behind**: the late reply is taken for the next request's. Wait 8 s, drain the port, and read until two dumps agree | measured 14 Dec 2026 |
| T3 | A request sent while the unit is busy (a screen change, a drive scan, a take being processed) can go unanswered: retry | measured 11 Dec 2026 |
| T4 | Pause 0.25–0.4 s between key presses that change pages; 0.12 s is enough for Inc/Dec on one field | measured 11 Dec 2026 |
| T5 | Values stop at their ends, so "Decrement many times, then Increment n times" sets a list field to its n-th value from anywhere | measured 11 Dec 2026 |
| T6 | **While sampling is armed or recording, no remote command runs**: the arm loop polls only the local panel (and a PC keyboard), and the queue waits. A take armed on a threshold that never triggers locks remote control out until a sound arrives or EXIT is pressed on the unit; keys sent meanwhile run afterwards | measured 11 Dec 2026; code (0x11FF10, 0x11FF68) |
| T7 | How a take ends: armed → recording when either input passes the threshold (Force starts at once); F1, F6, ENTER or EXIT cancel an armed take; F1, F5, F6, ENTER or EXIT stop a recording and keep it; otherwise it stops when Length runs out. Nothing ends a take on silence, and MIDI can't stop it, so **Length decides when an automated take ends** | code (state 0xF06C6E, loop 0x1202EA) |
| T8 | **Don't ask an armed unit for its screen**: a screen request while armed made takes start about 165 ms early or not end on time | measured 12 Dec 2026 |
| T9 | Placing a take: the "Place" option needs the target preset to exist; it adds a voice with one zone. In the placement mode stored as −1 the key range comes from **the last MIDI note-on received** (stepping on if it repeats the previous take's key), so a synth played over MIDI is placed on its own key | code (0x6B17C, 0x1295DA) |
| T10 | New Sample takes the current sample's number if that slot is empty, otherwise the lowest free number 1–999 | code (0x12022C) |
| T11 | **A running diagnostics test also locks remote control out**: the tests run outside the main loop that takes SysEx from its queue. A remote can enter the password and start a test, but not leave it | code; measured 12 Dec 2026 (RAM test); untested for the others |
| T12 | Read the soft-key labels from the screen before each F key: the same key differs by row, and some of them erase. The EOS 4.0 manual's text gives wrong F numbers in places; its screen pictures agree with the code. See [menu-map.md](https://wiki.jamtronix.com/e6400/menu-map/index.md) | documented; code |

## Open questions

| ID | Question |
|---|---|
| Q4 | Whether `30`, user bitmaps included, behaves the same on stock EOS 4.62 (confirmed on 4.63) |
| Q5 | Which LED each P9 bit drives, and whether 0 or 1 lights it |
| Q6 | What P8/H3's level is (master volume is the likely answer) |
| Q7 | Of the remote disk commands (X2) only the drive, folder and bank lists have worked on a unit; why the bank load (L7) did nothing is open, and the rest are untried |
| Q8 | What `55 77` and `55 0D 05` are for |
| Q9 | The panel mirror (Q1, Q2) with keys pressed on the unit has not been observed |
| Q10 | The SMDI extensions `F200` and `F204` |
| Q11 | Whether the transport key codes 0x51–0x57 do anything on the rack, for example from the sequencer's own pages (only tried from the Memory screen) |
