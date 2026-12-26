# Alesis QuadraVerb Plus: boot and firmware

From the Plus OS EPROM read off line. **Nothing here has been tried on a unit.**

## Firmware images

| ID | Item | Value | Tag |
|---|---|---|---|
| F1 | Store | the OS is a single socketed EPROM, a 27C512, holding the whole 8051 code space (64 KB). The "Plus" *is* this EPROM: a Plus is an EPROM swap into original QuadraVerb hardware | documented; code |
| F2 | Image format | a raw 8051 image, 65,536 bytes, no header. **The archived dumps are scrambled**: address bits A0–A7 are reversed, data bits are straight. Byte `a` of the program is at `(a & FF00h) \| bit-reverse(a & FFh)` in the file. The last two bytes are a checksum: 01FEh plus the sum of bytes `0x0000`–`0xFFFD`, high byte first | code |
| F3 | Builds read | 2.03, and one labelled v2.00 that shows `NUMBER: 2.01`. Most bytes differ in place because code was inserted and everything after it moved. The page lists, the power-on buttons and the 90 factory programs are the same; the scrolling credits of 2.01 are blank in 2.03. SHA-256 in [sources.md](https://wiki.jamtronix.com/quadraverb/sources/index.md) | code |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | Reset at `0x0000` is `LJMP 0x00E0` | code |
| B2 | `0x00E0`: stack, timers, serial port, internal RAM cleared, display set up (`0x0FF2`), MIDI settings read (`0x7D37`) | code |
| B3 | The buttons are scanned once (`0x03C9`, called at `0x0186`): BYPASS with STORE, PROGRAM or CONFIG branches off (next table) | code |
| B4 | Otherwise two marker bytes in the battery-backed RAM are checked (`0x83C6` = D5, `0x83C7` = 37); if they are wrong, the settings are initialised as with BYPASS + STORE | code |
| B5 | Programs without the Plus parameters (byte 25 is 0) get default values for them (`0x0213`) | code |
| B6 | Start-up screens, then the effect is loaded from the edit buffer (`0xA1E6`) and the page that was showing is drawn (`0x34F8`); main loop at `0x0282` | code |

### Buttons held at power-on

| ID | Hold | What it does | Tag |
|---|---|---|---|
| K1 | BYPASS + STORE | edit buffer and MIDI settings to their defaults (`0x01E0`); the 100 programs stay | code; untried |
| K2 | **BYPASS + PROGRAM** | **overwrites all 100 programs** (`0x0198`): 00–89 factory, 90–99 `BLANK PROGRAM`; also resets the settings. Nothing asks, and nothing on the display says so. PROGRAM is right next to STORE | code; untried |
| K3 | BYPASS + CONFIG | diagnostics / self-test (`0xC0EF`); the programs stay ("The self-test") | code; untried |

A footswitch that is closed in the BYPASS jack at power-on counts as BYPASS, so STORE or PROGRAM alone is then enough [code; untried].

### The self-test

BYPASS + CONFIG runs the factory diagnostic (`0xC0EF`). It is the only self-test — the normal boot runs no
RAM or ROM check, only the marker-byte check (B4) and program defaulting. It is non-destructive (the 100 programs
stay) and names each step on the display (code, 23 Dec 2026):

| ID | Step | Detail | Tag |
|---|---|---|---|
| T1 | RAM test | walk the external RAM `0x8000`–`0xFFFF`, write a stepping pattern, read it back, restore; a mismatch stops with a failure message | code |
| T2 | EPROM checksum | sum the bytes `0x0000`–`0xFFFD` and compare against the stored word at `0xFFFE`/`0xFFFF` | code |
| T3 | LED test | cycle 13 three-byte patterns (table at `0xC34D`) to the output latches `0x0800`/`0x0600`/`0x0400` | code |
| T4 | MIDI loopback | send `0x55` and require it back — **needs a cable from MIDI OUT to IN** — then a pass/fail message | code |
| T5 | Clip LED | the test continues to the clip-LED check | code |

## Firmware update

| ID | Item | Value | Tag |
|---|---|---|---|
| U1 | Update path | **none in the field**: no MIDI firmware-update message, no loader. The firmware is the socketed EPROM | code; inferred |
| U2 | Changing it | a different firmware (a factory revision, or a custom build) means burning a new 27C512 and swapping the socketed chip — which is exactly what going from a QuadraVerb to a QuadraVerb Plus is | code; inferred |
| U3 | Recovery | reverting is the same operation in reverse: swap the EPROM | inferred |

## Open questions

| ID | Question |
|---|---|
| Q1 | The effects chip's number formats: accumulator width, rounding and overflow. The instruction format itself was decoded by [Lemus](https://github.com/lemus-dev/lemus/blob/al-fx-quadgt-v0.1.7/machines/qv/docs/dasp24.md) ([sound-chip.md](https://wiki.jamtronix.com/quadraverb/sound-chip/index.md)) |
| Q2 | What else changed between 2.01 and 2.03, apart from the credits |
| Q3 | Whether other Plus EPROM revisions exist beyond 2.01 and 2.03 |
