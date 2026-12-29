# DSP1000P VP303 3.03: a bass synth and drum machine firmware with a SysEx monitor

**VP303 3.03** ([virtualizer-303](https://github.com/jonnosan/virtualizer-303)) is a newly written replacement firmware
for the Behringer Virtualizer Pro DSP1000P: both its 8051 host program and its TMS57002 DSP programs are ours. It turns
the effects unit into a TB-303 style bass synth with 606 and 808 style drum kits, a step sequencer that follows MIDI
clock, the live input through the 303's filter, drive and delay, 8 stored setups, a DSP program of your own stored in the
unit, and a SysEx monitor with a remote panel; the stock effects and presets are not in it. It is not a Behringer
release. It goes on a new EPROM chip in the socket, the original chip is the way back, and the images (with no Behringer
code) are in release [v3.03](https://github.com/jonnosan/virtualizer-303/releases/tag/v3.03); the web editor at
[vp303.jamtronix.com](https://vp303.jamtronix.com) plays and edits it, with a demo unit. Tried on one unit, 21–28 Dec 2026.

| ID | Link | What is there |
|---|---|---|
| L1 | [vp303.jamtronix.com](https://vp303.jamtronix.com) | the web editor: every control, setups as files, the panel mirrored, a MIDI log, the install steps, DSP programs of your own, a demo unit that runs the released image |
| L2 | [jonnosan/virtualizer-303](https://github.com/jonnosan/virtualizer-303) | the source and build, the [manual](https://github.com/jonnosan/virtualizer-303/blob/main/MANUAL.md), the [install guide](https://github.com/jonnosan/virtualizer-303/blob/main/INSTALL.md), the images and their checksums |

A different firmware for the same unit, our [firmware 2.0](https://wiki.jamtronix.com/dsp1000p/firmware-2.0/index.md), keeps the stock effects and adds MIDI-clock
sync, freeze, tap tempo and a SysEx monitor; it is its own page.

> **Back up the presets first.** VP303 keeps its setups and a program of your own in the same 1 KB EEPROM as the stock
> presets: one saved setup spoils up to 24 of the 100 presets, and a full set of eight spoils them all
> [documented]. Fitting the chip means opening a mains-powered unit.

## Versions

| ID | Version | Date | What it is | Tag |
|---|---|---|---|---|
| V1 | 3.03, build 5 | 23 Dec 2026 | VP303, written from scratch: the bass synth, kits and sequencer, program 5, the SysEx monitor and DSP loading | [v3.03](https://github.com/jonnosan/virtualizer-303/releases/tag/v3.03) |

Its builds 0 to 5 went on the unit from 21 to 23 Dec 2026; the ping answers the build number
(5) [measured 23 Dec 2026].

## What it is

| ID | Program Change (from 0) | OUT L | OUT R | Tag |
|---|---|---|---|---|
| P0 | 0 | full 303 voice with drive and delay | second oscillator | documented; measured 23 Dec 2026 |
| P1 | 1 | 303 voice, saw | 606 kit (or 808, page `bo`) | documented; measured 23 Dec 2026 |
| P2 | 2 | 808 kit, left | 808 kit, right | documented; measured 23 Dec 2026 |
| P3 | 3 | 303 voice, square | 606 kit (or 808) | documented; measured 23 Dec 2026 |
| P4 | 4 | big 606 kit with clap and drive, left | the same, right | documented; measured 23 Dec 2026 |
| P5 | 5 | a DSP program of your own, stored in the EEPROM | | documented; measured 23 Dec 2026 |
| P6 | 6 | 808 kit | 606 kit, played and sequenced by itself | documented; measured 23 Dec 2026 |
| P7 | 7, 8 | 303 voice, saw or square | 808 kit | documented; measured 23 Dec 2026 |
| P8 | 9 | the live input through the 303's filter, drive and delay | | documented; measured 23 Dec 2026 |
| P9 | 10 | the live input in place of the 303's oscillators, gated by the notes or the sequencer: −102 dB between notes | | documented; measured 23 Dec 2026 |

The 303 voice has saw or square, a resonant low-pass filter with its envelope, accent that builds up over repeated
accented notes, slide by overlapping notes, and drive; the sequencer has 8 bass and 8 drum patterns (8 is empty) and 127
random ones of each, and follows MIDI clock or runs by itself; two LFOs, free or synced, have 14 targets; the panel has
28 pages of settings. MIDI OUT carries only the monitor's answers. The manual has every page, CC and the MIDI
implementation chart [documented].

Every voice of programs 0–4 and 6, both outputs, was played over MIDI, recorded and compared with a simulation of the
DSP: average levels within 1 dB, the clap's noise within 2 dB [measured 23 Dec 2026].

## Checking which version is running

At power-on the display shows ` 3.` and ` 03` for about 0.8 s each, then ` --` [documented; measured 21 Dec 2026]. Over
MIDI, ping `F0 00 20 32 7F 07 48 00 F7` answers `F0 00 20 32 ch 07 08 40 03 03 05 0F F7`: version 3.03, build 5, feature
bits `0F` (below); `ch` is the 303's MIDI channel − 1, or `0F` when that channel is 0 (off). It answers whatever the
channel settings are [documented; measured 23 Dec 2026]. The stock program ignores command `48`.

## Installing

The [install guide](https://github.com/jonnosan/virtualizer-303/blob/main/INSTALL.md) and the editor's Firmware tab give
the steps [documented]:

1. With the stock chip in, back up the EEPROM: send `F0 00 20 32 7F 07 4F F7` and keep the 1,184-byte reply
   ([midi-undocumented.md](https://wiki.jamtronix.com/dsp1000p/midi-undocumented/index.md)). The stock unit answers no SysEx with its MIDI channel set to `-`.
2. Take the stock chip out (the socketed 28-pin EPROM with the DSP1000P revision label), read it twice as a 27C256 and
   keep the read and the chip. Never erase or program it.
3. Burn an image as it is: it already has data lines D3 and D4 exchanged for this board ([hardware.md](https://wiki.jamtronix.com/dsp1000p/hardware/index.md)).
4. Fit it the same way round as the original, close the unit, power on: ` 3.`, ` 03`, ` --`.

| ID | Image | For | Size | Sum of bytes | SHA-256 | Tag |
|---|---|---|---|---|---|---|
| K1 | `dsp1000p-303-3.03-27c512.bin` | 27C512, W27C512 (the 32 KB image twice) | 65,536 bytes | `0063C14E` | `4dc6475bd4301b8ebdfdb27ad8c332fbb49814d043bb2f5cdba94b07a9a4bc21` | documented; measured 23 Dec 2026 (a W27C512) |
| K2 | `dsp1000p-303-3.03-27c256.bin` | 27C256 | 32,768 bytes | `0031E0A7` | `b84f9379b4d34b33d237cb58746c8da765cb58a9d602f1023fe000437c18e1a6` | documented; not tried on a unit |

**The first start** looks for its signature `33 CC` at EEPROM 0x3FA–0x3FB. Without it the settings are another
firmware's, and it sets them once: the 303's channel kept if 1 to 16, else 1; the drum channel kept if 1 to 16, else 10;
program and control changes received; the start-up switch off. The presets are not touched until a setup is saved
[documented; code].

**Going back**: fit the original chip. Presets spoiled by saved setups stay wrong until the backup is sent back or a
factory reset is done [documented].

## The SysEx monitor

```
request  F0 00 20 32 dd 07 48 op args... F7      (dd: 7F, any of 20-3F or 60-7F, or the 303's channel - 1 in the low nibble)
reply    F0 00 20 32 ch 07 08 op|40 ...  F7      (op 7F = refused, then the refused op)
```

At most 17 bytes between F0 and F7; send one request at a time and wait for its answer [documented].

| ID | Op | Request | Reply | Does | Tag |
|---|---|---|---|---|---|
| M0 | `00` ping | | `40 03 03 05 0F` | version 3.03, build 5, feature bits | measured 23 Dec 2026 |
| M1 | `01` peek | `sp a0 a1 a2 n` | `41 sp a0 a1 a2 n` + 2n nibbles, high first | reads n bytes, up to 64 | measured 23 Dec 2026 |
| M2 | `02` poke | `sp a0 a1 a2 hi d0..d3` | `42 sp a0 a1 a2 sum` | writes 1–4 bytes; `hi` bit i = bit 7 of d_i; `sum` = the bytes read back, low 7 bits | measured 23 Dec 2026 |
| M3 | `03` call | `a0 a1 a2 hi A B` | `43 hi A B` | calls 8051 code with A and B, returns them (`hi` bit 0 = A.7, bit 1 = B.7) | documented |
| M5 | `05` program load | `a0 a1 a2 nlo nhi` | `45 a0 a1 a2` | loads nlo + 128 × nhi DSP words from the EEPROM | documented |
| M6 | `06` note | `k n g` | `46 k n g` | note n's pitch to coefficient k (only `10`, the 303 voice's), gate g to k + 1 | documented |
| M8 | `08` sound reload | | `48` | the running program again with the whole power-on default sound | documented |
| M9 | `09`, `0A`, `0B` | load begin, 129 frames of two words, load end | `49`, `4A i`, `4B` | a DSP program straight from SysEx, not stored (below) | measured 28 Dec 2026 (through the editor) |

Addresses are `a0` + 128 × `a1` + 16384 × `a2` [documented].

| ID | Space `sp` | Range | Notes | Tag |
|---|---|---|---|---|
| A0 | 0 IRAM | `00`–`FF` | the 8051's internal RAM | documented |
| A1 | 1 code | `0000`–`7FFF` | the program as the CPU sees it (D3/D4 straight); read only | documented |
| A2 | 2 EEPROM | `000`–`3FF` | the setups, program 5 and the settings (below); **a poke writes it directly** | documented; measured 28 Dec 2026 (channels set and read back) |
| A3 | 3 DSP | coefficients | byte address = 4 × word + byte, high byte first; a poke must write one whole word | documented |

| ID | Feature bit (ping's last byte) | Means | Tag |
|---|---|---|---|
| B0 | 1 | program 5 and the SysEx upload exist, and only coefficients such a program reads are written | documented |
| B1 | 2 | the big 606 kit has a clap (note 39) | documented |
| B2 | 4 | the kit of programs 1 and 3 can be chosen (page `bo`, CC 119) | documented |
| B3 | 8 | program 6, Program Changes 7 to 10, and the settings signature | documented |

| ID | EEPROM | Holds | Tag |
|---|---|---|---|
| E1 | `0x000`–`0x17F` | the eight setups, 48 bytes each; setup 0 is the power-on sound | documented |
| E2 | `0x180`–`0x3E7` | a program of your own (program 5) | documented |
| E3 | `0x3E8` | the 303's channel, 0 = off | documented |
| E4 | `0x3EA`, `0x3EB` | bit 0: receive program changes; receive control changes | documented |
| E5 | `0x3F8` | a start-up switch: `0xA3` loads a DSP program from EEPROM address 0, `0x00` loads no sound program | documented |
| E6 | `0x3F9` | the drum channel, 1–16 (anything else means 10) | documented |
| E7 | `0x3FA`, `0x3FB` | `33 CC`: the settings are this firmware's | documented |

### A remote panel through the monitor

VP303 keeps what the panel shows in IRAM and takes key presses and wheel steps from IRAM, so the monitor is enough for
a remote panel; the editor's mirrored panel works this way [code; measured 28 Dec 2026 (keys, wheel, display through the
editor)]:

| ID | To | Do | Tag |
|---|---|---|---|
| R1 | read the display | peek IRAM `44`–`4B`: `44` the half digit, `45` `46` the two digits, `47`–`49` the key LEDs, `4A` `4B` the level ladders (a 0 bit lights) | code |
| R2 | press a key | poke the key's code into IRAM `22` (a new press, taken once); the codes are the stock board's ([hardware.md](https://wiki.jamtronix.com/dsp1000p/hardware/index.md#keys)) | code; measured 28 Dec 2026 |
| R3 | turn the wheel | poke a signed step count into IRAM `54` | code; measured 28 Dec 2026 |

### Loading a DSP program

Ops `09`, `0A`, `0B` put a TMS57002 program into the DSP without the EEPROM: `09`, then 129 frames `0A i hi d0..d5`
(two 24-bit words each: ST0, ST1, then 256 instructions, zero-filled), then `0B`, about 1.3 s waiting for each answer.
A lost or repeated frame is refused (`7F 0A`) and changes nothing; if the frames stop, the unit's own program comes back
2 s after the last good one. Afterwards notes, CCs, the LFOs and the sequencer write the coefficients they write in
program 0, as far as the new program reads them. A program change brings the normal programs back
[documented; measured 28 Dec 2026 (a bass program loaded, played and recorded, and the way back)]. **Program 5** is such a program stored in
EEPROM `0x180`–`0x3E7` and chosen like the others [documented; measured 23 Dec 2026].

A coefficient that the running program never reads keeps a host write pending, and the next write lands with its data;
reading the slot back clears it. VP303 writes only coefficients a program reads, and its poke reads each one back at
once [measured 22 Dec 2026; documented]. More about the DSP: [hardware.md](https://wiki.jamtronix.com/dsp1000p/hardware/index.md).

## Known limits

| ID | Limit | Tag |
|---|---|---|
| N1 | A program change takes about 20 ms (to program 5 up to 0.19 s); more than 63 MIDI bytes in that time are lost | documented; measured 23 Dec 2026 |
| N2 | After lost bytes the unit ignores everything up to the next status byte | documented |
| N3 | Saving a setup takes about 0.3 s, loading 30–50 ms; storing program 5 makes a running sequencer's timing uneven until it is done | documented |
| N4 | Drum controls and pans are not stored; velocity does not change the kits' loudness; no pitch bend, no polyphony, no pattern editor | documented |
| N5 | Below 60 BPM the sequencer follows the clock, but the tied delay and the internal tempo don't take its tempo | documented |

## On the unit (21–28 Dec 2026)

One DSP1000P with a W27C512 in the program socket.

| ID | Test | Result | Tag |
|---|---|---|---|
| T1 | Boots, ping | ` 3.` ` 03` ` --`; ping `40 03 03 05 0F` | measured 23 Dec 2026 |
| T2 | Voices | programs 0–4 and 6, both kits of programs 1 and 3, the clap, the pans, both outputs, within 1 dB of the simulator | measured 23 Dec 2026 |
| T3 | Program 5 | stored, chosen, played, removed: one synth program with three sets of values, levels within 1 dB | measured 23 Dec 2026 |
| T4 | Programs 9 and 10 | the live input as an effect, and gated: −102 dB between notes, −41 / −34 / −28 dB at velocity 40 / 90 / 127 | measured 23 Dec 2026 |
| T5 | Panel hardware | every key, both wheel directions, every key light and both ladders | measured 22 Dec 2026 |
| T6 | Delay memory | echoes at 0.25 to 5.0 s within the recording's jitter | measured 21 Dec 2026 |
| T7 | Through the editor | connecting, channels set and read back, keys and wheel from the page, programs 0–4 and 6–10, 21 sound controls read back, the eleven drums recorded, start and stop, every LFO control, a setup saved and erased, all setups to files, a DSP program uploaded and played | measured 28 Dec 2026 |

Not tried on a unit: the 27C256 image, setup 0 after a power cycle (emulator only), a DSP program started at power-on,
reading or restoring a stock unit's presets from the editor [documented]. The project's
[status table](https://github.com/jonnosan/virtualizer-303#status) and the editor's
[table](https://github.com/jonnosan/virtualizer-303/blob/main/web/README.md#what-has-been-tried-on-a-real-unit) say
what was tried, part by part [documented].

## How it is built

`python build.py` with Python 3 and SDCC's `sdas8051` and `sdld` builds both images and fails unless they are byte for
byte the released ones; 1,088 tests run the image on an 8051 board emulator and the DSP programs on a TMS57002 simulator
[documented]. What the hardware fixes is the same as in the stock program (port addresses, the DSP's command bytes and
their order, key codes, the baud rate), and every DSP program starts with the stock setup words ST0, ST1 and ends with
the same five instructions; no long stretch of the two images is in common [documented]. The TMS57002 instruction
semantics come from [MAME](https://www.mamedev.org/)'s TMS57002 core [documented].

## Open questions

| ID | Question |
|---|---|
| Q1 | The 27C256 image on a unit |
| Q2 | Setup 0 coming back after a power cycle, on a unit |
