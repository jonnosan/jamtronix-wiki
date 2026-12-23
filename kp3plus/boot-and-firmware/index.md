# KP3+: boot and firmware

## Firmware images

The update ships as a **`KORG SYSTEM FILE`** (a `.VSB` file inside the updater), and the device's own update
function writes its payload to the on-chip flash.

| ID | Field | Value | Tag |
|---|---|---|---|
| B1 | Container | 256-byte ASCII header, then the payload | code |
| B2 | Header | the magic `KORG SYSTEM FILE`, a product name, `SYSTEM`, a version field (`00 00 01 04` for 1.04) and the three-byte model ID `00 01 1A` (the same bytes as the SysEx header) | code |
| B3 | Payload | 256 KB — the H8S on-chip flash, vectors at offset 0, code from `0x210`; **not encrypted or compressed** | code (entropy ≈ 6.9 bits/byte) |

## Boot sequence

From reset (`0x210`) the startup code writes the on-chip I/O registers, configures the bus controller (a write to
the wait-control register `0xFFFED2`), and clears on-chip RAM from `0xFFB000` to `0xFFEFC0` — a `0x3FC0` span that
matches the part's 16 KB of RAM. [code]

**The DSP program lives in this H8S flash and is streamed to the DSP over the host port at boot** — not from a
separate flash or the SD card. The `0x71` MIDI service command (see [midi-undocumented.md](https://wiki.jamtronix.com/kp3plus/midi-undocumented/index.md))
exposes the same host-port load mechanism. [code; the host-port identity inferred]

## Buttons held at power-on

Early in the start-up (`0x0E40`) the firmware reads all the buttons and looks the pattern up in a table at `0x1E7A`: a tag
and three bytes, one bit per button, 0 = pressed. The pattern must match exactly; the power button and the CONNECTION
switch are left out. With no match the unit starts normally. [code]

| ID | Held | What it opens | Tag |
|---|---|---|---|
| P1 | SAMPLING + SAMPLE BANK C + D | the update loader at `0x334`, display "IPL" | documented (the updater's ReadMe); code |
| P2 | SHIFT | the auto power-off setting | documented (owner's manual); code |
| P3 | TAP/RANGE + PROGRAM MEMORY 1 to 7 | the factory test program at `0xDA1A`, with seven choices of where it starts and what it leaves out; nothing happens until CONNECTION is at SEND | code |
| P4 | TAP/RANGE + SAMPLING | the system version, with CONNECTION at SEND | code |
| P5 | PROGRAM MEMORY 1 + 2 + SAMPLING | "PrLd": SAMPLE BANK D **writes the factory defaults**, including a standard touch pad calibration; C leaves without | code |
| P6 | TAP/RANGE + PROGRAM MEMORY 8 | checks the touch pad's calibration, stores nothing | code |
| P7 | PROGRAM MEMORY 7 + 8 + SAMPLING | calibrates the touch pad **and stores it** | code |
| P8 | AUTO BPM + SAMPLING | the same, then shows the four values | code |
| P9 | PROGRAM MEMORY 1 | a test of the DSP's memory; ends only at power-off | code |
| P10 | PROGRAM MEMORY 2 | a program for the DSP that shows "thru"; ends only at power-off | code |
| P11 | HOLD + SAMPLE BANK A + B | LED patterns | code |

What each page shows, its keys and the list of tests are in [menu-map.md](https://wiki.jamtronix.com/kp3plus/menu-map/index.md). Korg's
[KP3 service manual](https://www.manualslib.com/manual/1061558/Korg-Kp3.html?page=7) lists P1, P3, P4, P5 and P7 for the older KP3.

## Firmware update

The update is a plain public download from the maker (no form, no login); the Windows updater sends the `.VSB`
payload to the unit, which writes it to flash. The image carries no CRC or signature field of its own, but its 16-bit words add up to zero, and test 2 of the factory
test program checks that. [code / documented]

## Open questions

- What the power-on combinations look like on a unit; none has been tried.
- The exact SD-card interface and its command path.
