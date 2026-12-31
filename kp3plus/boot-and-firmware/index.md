# KP3+: boot and firmware

## Firmware images

The update ships as a **`KORG SYSTEM FILE`** (a `.VSB` file inside the updater), and the device's own update
function writes its payload to the on-chip flash.

| ID | Field | Value | Tag |
|---|---|---|---|
| B1 | Container | 256-byte ASCII header, then the payload | code |
| B2 | Header | the magic `KORG SYSTEM FILE`, a product name, `SYSTEM`, a version field (`00 00 01 04` for 1.04) and the three-byte model ID `00 01 1A` (the same bytes as the SysEx header) | code |
| B3 | Payload | 256 KB — the H8S on-chip flash, vectors at offset 0, code from `0x210`; **not encrypted or compressed** | code (entropy ≈ 6.9 bits/byte) |

## Interesting strings

From System Updater 1.04 ([FW1](https://wiki.jamtronix.com/kp3plus/sources/index.md#FW1)); curated, not every string. Addresses are the payload's own, which
is the on-chip flash at 0 ([J3](#J3)). The display words are four-character fields, most followed by a flag byte whose
low bits put a dot after a character ([hardware](https://wiki.jamtronix.com/kp3plus/hardware/index.md)); the longer words are the text that scrolls over the pad.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x200 | version | KORG, then the bytes `01 04` | a tag just before the reset code at `0x210`; the two bytes match version 1.04 (inferred) |
| W2 | 0x255F0 | status | GENERIC KORG KP3 R/W    0010 | fixed-width vendor, product and revision fields of the kind a USB storage device answers with (inferred) |
| W3 | 0x25F7A | menu | USb, CtrL, SurE, SAVE, End | display words for the USB and control modes and the card's save and done pages |
| W4 | 0x25F9E | menu | Card Info?, Free Area?, Format?, Prog Memory, Global Data, ALL Data, SoundFile ->A … ->D | the card menu's items as they scroll over the pad ([J5](#J5)) |
| W5 | 0x26015 | parameters | Clock, Program Chg, Control Chg, Note, System Ex, Glob MIDIch, SampleBank-A … Level Slider, [MUTE], [HOLD], Program Name, Illumination, Scroll Speed, Looper Type, USB Mode, Ext.Ctrl Mode | the setup items' scrolled names; "Looper Type" is the PAD LED page the knob can't reach ([menu-map](https://wiki.jamtronix.com/kp3plus/menu-map/index.md)) |
| W6 | 0x267D2 | algorithms | FLt1 … FL20, Eq 1, Mod1, LFO1, dLY1, rEV1, Grn1, LoP1, SMp1, CrS1, drM1, Syn1, Voc1 … Voc5 | the programs' display names, five bytes each: four characters and the dot flags ([hardware](https://wiki.jamtronix.com/kp3plus/hardware/index.md)) |
| W7 | 0x27F13 | algorithms | MorphFilt, 72dB LPF, LPF&Delay, VowelFilt, PhoneFilt, Isolator, VinylBreak, DigiTalk, Decimator, PitchShift, Slicer … | the programs' longer names that run over the pad, each at the start of its program's record |
| W8 | 0x26ACD | menu | oFF, on, no, YES, DiS, EnA, InFo, FrEE, ForM, CLOC, notE, SYSE, GLCh, ILLu, Scrl, LooP, tYP1 … tYP8, SLow, FASt, rdY, buSY | the four-character words of the setup and card pages; "DiS" and "EnA" are the auto power-off choice ([menu-map S30](https://wiki.jamtronix.com/kp3plus/menu-map/index.md#S30)) |
| W9 | 0x26C30 | test mode | C C#D D#E F F#G G#A A#B, wrt, ShFt, Pwr, Encd, PG-1 …, tAP, Auto, PADM, MUtE, SMPL, HoLD, SB-A … SB-D, FxdP, SLdr | the factory test's names for the buttons and controls to press or move ([menu-map F7, F9](https://wiki.jamtronix.com/kp3plus/menu-map/index.md#F7)) |
| W10 | 0x27D60 | test mode | PASS, Err, Poff, Cins, Cpul, Upul, DIRE, SEND, CAL1 … CAL4 | factory test and calibration words: the card and USB steps, the CONNECTION switch's two positions ([menu-map S35, S38, F5, F6](https://wiki.jamtronix.com/kp3plus/menu-map/index.md#S35)) |

## Boot sequence

From reset (`0x210`) the startup code writes the on-chip I/O registers, configures the bus controller (a write to
the wait-control register `0xFFFED2`), and clears on-chip RAM from `0xFFB000` to `0xFFEFC0` — a `0x3FC0` span that
matches the part's 16 KB of RAM. [code]

**The DSP program lives in this H8S flash and is streamed to the DSP over the host port at boot** — not from a
separate flash or the SD card. The `0x71` MIDI service command (see [midi-undocumented.md](https://wiki.jamtronix.com/kp3plus/midi-undocumented/index.md))
exposes the same host-port load mechanism. [code; the host-port identity inferred] What it loads is in [dsp.md](https://wiki.jamtronix.com/kp3plus/dsp/index.md#programs-in-the-flash).

## Buttons held at power-on

Early in the start-up (`0x0E40`) the firmware reads all the buttons and looks the pattern up in a table at `0x1E7A`: a tag
and three bytes, one bit per button, 0 = pressed. The pattern must match exactly; the power button and the CONNECTION
switch are left out. With no match the unit starts normally. [code]

| ID | Held | What it opens | Tag |
|---|---|---|---|
| P1 | SAMPLING + SAMPLE BANK C + D | the update loader at `0x334`, display "IPL" | documented (the updater's ReadMe); code; measured 26 Dec 2026 |
| P2 | SHIFT | the auto power-off setting | documented (owner's manual); code |
| P3 | TAP/RANGE + PROGRAM MEMORY 1 to 7 | the factory test program at `0xDA1A`, with seven choices of where it starts and what it leaves out; nothing happens until CONNECTION is at SEND | code |
| P4 | TAP/RANGE + SAMPLING | the system version, with CONNECTION at SEND | code; measured 26 Dec 2026 |
| P5 | PROGRAM MEMORY 1 + 2 + SAMPLING | "PrLd": SAMPLE BANK D **writes the factory defaults**, including a standard touch pad calibration; C leaves without | code |
| P6 | TAP/RANGE + PROGRAM MEMORY 8 | checks the touch pad's calibration, stores nothing | code |
| P7 | PROGRAM MEMORY 7 + 8 + SAMPLING | calibrates the touch pad **and stores it** | code |
| P8 | AUTO BPM + SAMPLING | the same, then shows the four values | code; measured 26 Dec 2026 (that it opens) |
| P9 | PROGRAM MEMORY 1 | a test of the DSP's memory; ends only at power-off | code |
| P10 | PROGRAM MEMORY 2 | a program for the DSP that shows "thru"; ends only at power-off | code |
| P11 | HOLD + SAMPLE BANK A + B | LED patterns | code |

What each page shows, its keys and the list of tests are in [menu-map.md](https://wiki.jamtronix.com/kp3plus/menu-map/index.md). Korg's
[KP3 service manual](https://www.manualslib.com/manual/1061558/Korg-Kp3.html?page=7) lists P1, P3, P4, P5 and P7 for the older KP3.

## Firmware update

The update is a plain public download from the maker (no form, no login); the Windows updater sends the `.VSB`
payload to the unit, which writes it to flash. The image carries no CRC or signature field of its own, but its 16-bit words add up to zero, and test 2 of the factory
test program checks that. [code / documented]

**In update mode the unit is not a MIDI device.** It is USB `0944:1001` with one vendor-specific interface, bulk in `0x82`, bulk out `0x02`, 64-byte packets. The
messages are SysEx-shaped all the same, `F0 42 23 00 01 1A <cmd> … F7`. [code; measured 26 Dec 2026]

| ID | Cmd | Message | Answer | Tag |
|---|---|---|---|---|
| UP1 | `00` | are you there | `01 00 08 00 01` | code; measured 26 Dec 2026 |
| UP2 | `02` | which version | `03`, then the two version bytes | code; measured 26 Dec 2026 |
| UP3 | `04` | start: `01 00`, the new version (`0x40` added to its first byte lets the same or an older one in) | `05 00` | code; measured 26 Dec 2026 |
| UP4 | `06` | one of 256 blocks: number, 1,024 bytes, 8-bit sum | `05 00` once it is written | code; measured 26 Dec 2026 |

| ID | Fact | Tag |
|---|---|---|
| UF1 | the first eight blocks stay in RAM until the end, so nothing is erased before the ninth arrives | code |
| UF2 | an update to the version already there leaves the first 8 KB, with the loader, as it is. From another version the last step rewrites it, and power lost in that moment may leave no update mode | code; inferred (the loss) |
| UF3 | a block with a wrong sum is refused, and the display says "Err6" | code; measured 26 Dec 2026 |
| UF4 | the 256 blocks take 65 to 75 seconds, and "End" on the display closes it | measured 26 and 27 Dec 2026 |
| UF5 | once the loader has been spoken to, the power button no longer works until the end; pulling the adapter does | code |
| UF6 | `01`, `03` and `05` are answered with an error; the loader does not check the number of any other command and jumps to a stray address | code |
| UF7 | on Windows 11, Korg's own updater could not be used: the system blocked its 2012 driver (Code 39) | measured 26 Dec 2026 |
| UF8 | power lost in the middle (the adapter pulled at block 101 of 256) left a unit that no longer started, but its update mode still opened and a whole update brought it back. The eight program memories were kept | measured 27 Dec 2026 |
| UF9 | a Mac needs no driver for it: the unit shows up as "KP3+ Version up mode" | measured 27 Dec 2026 |

1.02 was updated to 1.04 this way on a unit. [measured 26 Dec 2026]

## An unofficial firmware: kpand0ra

[kpand0ra](https://kpand0ra.jamtronix.com) ([source](https://github.com/jonnosan/kpand0ra)), by the author of these pages, is an addition to Korg's 1.04. It is a **patch for the owner's own copy
of Korg's file, never an image**: the page makes the firmware in the browser and sends it with the update protocol above.

| ID | What | Tag |
|---|---|---|
| AF1 | up to eight new effects take the place of programs of the owner's choice, until power-off. They come from a file `00.syx` on the SD card at power-on, or over MIDI. MUTE held at power-on leaves the card's effects alone | measured 27 Dec 2026 |
| AF2 | the display and the pad show the new effects' own names | measured 27 Dec 2026 |
| AF3 | ten effects come with it, and a [kit](https://github.com/jonnosan/kpand0ra/tree/main/effects) in Python, with a simulator, for writing others | measured 27 Dec 2026 (eight of the ten) |
| AF4 | it answers SysEx that reads flash and RAM, writes RAM and calls routines ([messages](https://github.com/jonnosan/kpand0ra/tree/main/firmware#what-it-answers)); the stock firmware has nothing like it | code; measured 26 Dec 2026 (reading) |
| AF5 | it fits in erased flash behind Korg's code and changes eleven places in it. The first 8 KB, with the update mode, stay Korg's | code |
| AF6 | the page puts Korg's 1.04 back the same way, also on a unit that no longer starts | measured 26 and 27 Dec 2026 |
| AF7 | the page updates 1.02 to 1.04 as well, and has a demo unit that needs no hardware | measured 26 Dec 2026 (the update) |

Tried on one unit, from Windows and from a Mac.

## Ghidra quick start

For your own session on your own copy of System Updater 1.04 ([FW1](https://wiki.jamtronix.com/kp3plus/sources/index.md#firmware-builds-read)). The labels file
is [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/kp3plus/ghidra-labels.csv) (9 routines, tables and RAM addresses), loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the `.VSB` file from the maker's 1.04 updater (262,400 bytes): drop its 256-byte `KORG SYSTEM FILE` header ([B1](#B1), [B2](#B2)) to get the 262,144-byte payload, whose SHA-256 is FW1's; not encrypted or compressed ([B3](#B3)) | code |
| J2 | Language | `h8s:BE:32:advanced` with compiler spec `default`, from the [Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare) H8 module (Ghidra has no H8 of its own); raw binary loader | code |
| J3 | Memory blocks | the payload at `0x000000`–`0x03FFFF` (on-chip flash); uninitialised blocks for the DSP host port `0x200000`–`0x20000F`, the panel matrix latches `0x400000` and `0x600000`, the USB controller from `0xC00000`, on-chip RAM `0xFFB000`–`0xFFEFC0` and the on-chip I/O registers up to `0xFFFFFF` ([memory map](https://wiki.jamtronix.com/kp3plus/hardware/index.md#memory-map)) | code; inferred (the panel and USB blocks) |
| J4 | Entry points | the vector table at 0 (64 four-byte vectors); reset `0x210`; 37 of the vectors share the default handler `0x1A8`; the update loader `0x334` and the factory test `0xDA1A` are reached from the power-on button check ([P1](#P1), [P3](#P3)) | code |
| J5 | Where to start | the SysEx receive state machine `0x400A` (state in RAM `0xFFDFEE`) and the handler it installs for the `0x21` header, `0x122D6` ([midi-undocumented.md](https://wiki.jamtronix.com/kp3plus/midi-undocumented/index.md)); the power-on button read `0xE40` and its pattern table `0x1E7A`; the DSP host-port load at boot ([dsp.md](https://wiki.jamtronix.com/kp3plus/dsp/index.md#programs-in-the-flash)); the `.p3a` chunk tags `0x2540D` and the pad's scrolled labels `0x25F9E` | code |
| J6 | Traps | the on-chip RAM and I/O registers are reached with the `:16` and `:8` absolute modes, which sign-extend to `0xFFxxxx`: without blocks there, those references dangle; the DSP's programs sit in the flash as data, streamed out through the host port, so a linear sweep decodes them as H8 code; the `0x21` header's handler never checks the MIDI channel | code |

## Open questions

- What the power-on combinations other than P1 and P4 look like on a unit.
- The exact SD-card interface and its command path.
