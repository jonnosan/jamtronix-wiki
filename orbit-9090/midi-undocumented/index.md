# Orbit 9090: undocumented MIDI

Everything OS V2.00 accepts over MIDI that the Orbit's own manuals don't describe. Firmware addresses are for V2.00.

## Summary

| ID | Find | What it gives you | Tag |
|---|---|---|---|
| X1 | **Screen dump** `F0 18 0A dd 17 F7` | the LCD's 32 characters, the cursor position and the LEDs | measured 10 Dec 2026 |
| X2 | **Switch press** `F0 18 0A dd 19 0s F7` | Master, Edit, Enter, Cursor, data wheel down/up, as real presses | measured 10 Dec 2026 (Cursor); code (the rest) |
| X3 | **Master volume** `14` / `16` | set and read the front-panel master volume | code |

X1 and X2 together are a complete remote panel for the Master and Edit menus: a computer can mirror the real screen
and drive the Orbit's own pages, which can't drift out of step with the unit. These are the commands E-mu [documented
for the **Proteus SoundEngine Music Module**](https://dosdays.co.uk/media/e-mu/Proteus%20technical.txt) (product `04`, a module with no screen), and the Orbit accepts product
`04` as well as `0A` [documented for the SoundEngine; code].

## Messages

All take the Orbit header `F0 18 0A dd` (or `F0 18 04 dd`), with `dd` the unit's device ID exactly (`7F` is not
accepted); the handler (0x79EE) checks it, then jumps through the command table at 0x7A42. A reply goes out as
soon as the request's bytes are read and carries the product byte the request used [code].

| ID | Message | Reply / effect | Tag |
|---|---|---|---|
| R1 | `F0 18 0A dd 17 F7` | **screen dump**: `F0 18 0A dd 18 <32 characters> <cursor> <LEDs> F7`. Characters run from top left to bottom right (characters 0–7 are the LCD's custom glyphs). Cursor = position 00–1F; any larger value means no cursor. LED byte: bit 0 Master, bit 1 Edit, bits 2–3 Enter (off / on / flashing). Round trip about 16 ms. No answer while the demo plays, and the two menu LED bits blink at each repeat of a playing beat ([menu-map.md](https://wiki.jamtronix.com/orbit-9090/menu-map/index.md), H4 and N2) | measured 10 Dec 2026; code |
| R2 | `F0 18 0A dd 19 0s F7` | **switch press** (press and release, through the current mode's handler, as if pressed): s = 0 Master, 1 Edit, 2 Enter, 3 data wheel −1, 4 Cursor, 5 data wheel +1 (3 and 5 call the current mode's wheel handler with −1 / +1). Other values of s do nothing. No reply; read the screen to see the result | measured 10 Dec 2026 (s = 4); code |
| R3 | `F0 18 0A dd 14 vv F7` | set the master volume, 0–127: **one raw byte**, not a 14-bit pair, applied through the volume knob's own routine (0x6E88) | code |
| R4 | `F0 18 0A dd 16 F7` | request the master volume: the reply is a `14` message | code |

Measured on 10 Dec 2026: the screen request returned exactly what the LCD showed; repeated Cursor presses stepped the
cursor 16 → 1 → 7 → 15 → 16, so **the cursor wraps** from the last field back to the page title.

## How it was found

Reading the V2.00 image as 68000 code: the SysEx receive handler (0x79EE) accepts product `0A` or `04`, checks the
device ID and jumps on the command byte through a 52-entry table (commands `00`–`33`, at 0x7A42). Every entry was
followed. Besides the commands in the Orbit manual, only `14`, `16`, `17` and `19` lead anywhere; their behaviour
matches note 9 of [E-mu's Proteus SoundEngine MIDI specification](https://dosdays.co.uk/media/e-mu/Proteus%20technical.txt) exactly, LED bits included. No Orbit-specific mention
of them was found online [reported: searched 9 Dec 2026]. The screen dump and Cursor press were then tried on a unit.

The whole image was then read in Ghidra to rule out anything else: every handler in the table, the parameter-number
decoder (every number it accepts is in the manual), the control-change handler (no RPN or NRPN, no unlisted CC)
and every writer of the MIDI-out queue. Nothing further is hidden; the code-level details of the documented
messages are in [midi-documented.md](https://wiki.jamtronix.com/orbit-9090/midi-documented/index.md), "Where the unit differs" [code].

### Practical notes

| ID | Note | Tag |
|---|---|---|
| T1 | **One Cursor button is enough.** The Orbit has two cursor buttons, the protocol one (s = 4); either moves the cursor to the next field. Pages are chosen by putting the cursor on the page title and turning the wheel; values by putting it on the value and turning the wheel. So R2 with s = 4, 3 and 5 reaches every field of the Master and Edit menus | documented (the manual's cursor controls); measured 10 Dec 2026 (wrap) |
| T2 | "Cursor back" can be faked by pressing forward until R1's cursor byte shows the previous field | inferred |
| T3 | Lost over SysEx: holding a cursor while turning the wheel (a remote press is press-and-release), the Beats button, and two-button chords | code |
| T4 | **The Beats screen can't be reached remotely.** Only the physical Master + Edit chord opens or closes it (the button-scan routine detects it, 0x6B60 → 0x6C7E sets panel mode 5); R2 calls single-button handlers and bypasses that check, and nothing else sets mode 5. On the Beats screen, Master and Edit alone do nothing (their handlers are a bare `rts`) | code |
| T5 | Once the Beats screen is open by hand, the remote works on it: Enter starts and stops, cursor and wheel choose the beat or Song, tempo, X-Factor and preset. The Beats settings in the Master menu are ordinary pages, so editable remotely | code |
| T6 | The ROM's instrument names (12 characters), ROM preset names, filter types, LFO shapes and tuning names are all in the OS image, so a host can label things without asking the unit; the documented name lists (S10 in [midi-documented.md](https://wiki.jamtronix.com/orbit-9090/midi-documented/index.md)) cover user presets too | code |
| T7 | Every edit page is stored in the OS as a 32-character template (both lines, blanks where values go): 79 of them in a row, Master pages first, then the preset pages in front-panel order. That is the page list a remote editor would mirror | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Master, Edit, Enter and the wheel (s = 0, 1, 2, 3, 5) not yet tried on a unit |
| Q2 | Which of the two physical cursor buttons s = 4 corresponds to |
| Q3 | R3/R4 (master volume) not tried |
| Q4 | Whether the V1 firmware has the same commands (only V2.00 was read) |
