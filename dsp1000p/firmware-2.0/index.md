# DSP1000P firmware 2.0: tempo sync, freeze, tap tempo and a SysEx monitor

**2.0 is not a Behringer release.** It is the stock DSP1000P program **REV 1.0a** (the only build) with our own
code added in space the stock program leaves empty. Everything stock does, 2.0 does the same way; the additions
are:

All rows: code (the 2.0 build), unless a row says otherwise.

| ID | Addition | In short |
|---|---|---|
| F1 | SysEx monitor | ping, peek, poke, call over the 8051's RAM, the program, the settings EEPROM and the DSP's coefficients; with it, a remote panel (read the display, press keys) |
| F2 | Tempo sync | every delay follows MIDI clock: a new MIDI-menu page **t** turns it on, and Edit A becomes a note value (16th to two bars, dotted and triplet) |
| F3 | Meter stream | the stock meter reply sent by itself every 32, 64 or 128 ms |
| O1 | Synced LFOs | on the ten modulation effects, Variation picks a cycle length in bars and notes |
| O2 | Beat light | the right decimal point flashes on each beat while a clock runs |
| O3 | Freeze | CC 64 (a sustain pedal) holds the delay's repeats; release lets them die away |
| O6 | Tempo by CC | CC 31 sets the tempo (60 + value BPM) when no clock runs |
| P1 | Half / double time | page t = 2 or 3: every synced delay and LFO at half or double the tempo |
| P2 | Freeze on the reverb combinations | CC 64 also holds the delay inside 21, 28 and 29 |
| P3 | Tap tempo | hold EDIT A + EDIT B and tap EQ LO |

The power-on version display (hold EFFECT at power-on) shows **`2.0`** instead of `1.0`.

The DSP1000P has no in-field update: its program is a socketed 27C256 EPROM, so 2.0 is installed by **burning a
new chip and swapping it in** ([boot-and-firmware.md](https://wiki.jamtronix.com/dsp1000p/boot-and-firmware/index.md)). The original chip is the way back.
Like our [EOS 4.63](https://wiki.jamtronix.com/e6400/eos-4.63/index.md) for the E-mu E6400, [PyraOS 4.03-M6](https://wiki.jamtronix.com/pyramid/pyraos-4.03-m6/index.md) for
the Squarp Pyramid and [V2.07](https://wiki.jamtronix.com/sr18/firmware-v2.07/index.md) for the Alesis SR-18, 2.0 is distributed as a **patch
you apply to a read of your own chip, never as an image**: the [patcher](#the-patcher) holds only our added bytes
and the addresses they go to, refuses anything that isn't REV 1.0a, and checks its own result against a SHA-256.
A host CLI that talks to the monitor, and builds the image, is
[jonnosan/jtx-remote](https://github.com/jonnosan/jtx-remote)'s `dsp1000p` plugin.

## Status

Built off line, run in an emulator of the board (the 8051 with the DSP's host port, the EEPROM, the display and
key matrix, and the UART), then burned and fitted to one DSP1000P. Every row below was confirmed on that unit on
**19 Dec 2026** unless its tag says otherwise. Audio was timed from 48 kHz recordings of the unit's outputs with
test clicks and tones played through it and MIDI clock sent from a computer.

| ID | Item | Result | Tag |
|---|---|---|---|
| T1 | Boots | the 2.0 chip boots and runs; EFFECT held at power-on shows `2.0` | measured 19 Dec 2026 |
| T2 | Monitor | ping answers `version 2.0`; peek of all four spaces, poke of IRAM and call answered as specified; the CPU's Timer2 counts (ping flag bit 0), so the part is an 8032-class 8051 | measured 19 Dec 2026 |
| T3 | Stock SysEx | identify, state, meters and the whole-unit dump answer exactly as the code says ([midi-undocumented.md](https://wiki.jamtronix.com/dsp1000p/midi-undocumented/index.md)); 2.0 passes stock frames on unchanged | measured 19 Dec 2026 |
| T4 | Clock measurement | 120 BPM clock measured as a beat of 15,627 units of 32 µs (120.0 BPM) | measured 19 Dec 2026 |
| T5 | Delay sync | effect 10 quarter at 120 / 90 BPM: 0.5000 / 0.6668 s; effects 11, 20, 31: 0.500 s; 28, 29 eighth: 0.2500 s. All within 0.5 ms of the measured beat | measured 19 Dec 2026 |
| T6 | Variation as right-side ratio | effect 10, Variation 2: right 0.3751 s against left 0.5002 s (× 0.750) | measured 19 Dec 2026 |
| T7 | Half / double time | 0.9997 / 0.2503 s for a quarter at 120 BPM | measured 19 Dec 2026 |
| T8 | Synced LFOs | effect 20, one bar / a quarter: 2.017 / 0.501 s; effect 28, one bar: 2.009 s (tremolo cycle from the recorded envelope, within 1 %) | measured 19 Dec 2026 |
| T9 | Tempo by CC | CC 31 = 40 → 100 BPM → a quarter of 0.6000 s | measured 19 Dec 2026 |
| T10 | Freeze | effects 10, 11, 21, 29: the held repeats stay within 0–1.4 dB for 4 s, and fall 20–26 dB in the 2 s after release | measured 19 Dec 2026 |
| T11 | Tap tempo | taps at 120 BPM give a tempo 0.4 % slow | measured 19 Dec 2026 |
| T12 | Beat light | the decimal point flashes once a beat at 120 BPM | measured 19 Dec 2026 |
| T13 | Remote panel through the monitor | display read from RAM and key presses by the virtual key (the tap test above pressed EQ LO that way) | measured 19 Dec 2026 |
| T14 | DSP programs | every program the unit loads (boot, between effects, dump receive, all six effect programs) is word for word stock's, though 2.0's loaders make the trailing zero words instead of reading them | code (emulator) |
| T15 | Release blip on 21, 28, 29 | releasing freeze reloads the effect, which may click | untested |

## Checking which version is running

Hold **EFFECT** at power-on: 2.0 shows `2.0`, stock `1.0` [measured 19 Dec 2026 (2.0); code (stock)]. Over MIDI, send ping,
`F0 00 20 32 7F 07 48 00 F7`: 2.0 replies `F0 00 20 32 ch 07 08 40 02 00 00 ff F7` (`ch` = the unit's MIDI
channel − 1, `ff` the flags below); stock ignores command `48` and says nothing [measured 19 Dec 2026]. The unit's MIDI channel
(MIDI menu page `c`) must be a number: **with channel `-` the unit answers no SysEx at all**, stock replies
included [measured 19 Dec 2026].

## Installing

1. Read your chip: the 28-pin socketed EPROM labelled "DSP1000P REV 1.0a" (a 27C256). A read as a
   27C256 (32 KB) or as a 27C512 (64 KB, two identical halves) both work. Keep the read and the chip.
2. Save the [patcher](#the-patcher) as `dsp1000p-2.0-patch.py` and run
   `python3 dsp1000p-2.0-patch.py stock.bin dsp1000p-2.0.bin` (add `--27c512` for a 64 KB image with 2.0 in both
   halves). It refuses anything but REV 1.0a and checks its own output. The output is already **D3/D4-exchanged**
   for this board (it crosses those two data lines between the EPROM and the CPU; see
   [hardware.md](https://wiki.jamtronix.com/dsp1000p/hardware/index.md)), so burn it as it is.
3. Burn a blank 27C256, or a 27C512 with the 64 KB image (pin 1 is A15 on a 27C512 and VPP on a 27C256; with 2.0
   in both halves it doesn't matter what the board ties it to). Read it back and compare.
4. Power off, unplug, swap the chip (notch the same way), power on holding EFFECT: `2.0`.

**Revert** by fitting the original chip. The presets and settings live in the separate 1 KB EEPROM and are
untouched either way; 2.0's own settings sit in EEPROM bytes the stock program never reads (`0x3EC`–`0x3EE`) [code].

**Resulting images** (from REV 1.0a): plain 32 KB `28dda6fbf209d2cd16392409f06465fef5da7ec37444e2f76fe5417ce62398af`;
as burned, 32 KB `72092c412d0f3baffbb4bd97eb8f52d016fdb8949e5b44658932554ad8a95e38`; as burned, 64 KB doubled
`341e3a83530706e26381e1a138fac7cf1f607626911513fc9d9db781e0242531`.

## Using it

### Tempo sync (F2) and half / double time (P1)

The MIDI menu (hold IN/OUT, then STORE) gets a new page **t** between `S` and `d`, shown `0t` to `3t`: **0** off
(stock behaviour exactly), **1** sync, **2** half time, **3** double time. It is saved with the other MIDI pages
[measured 19 Dec 2026].

With t ≠ 0, **Edit A** on the delay effects is a note value, and the delay follows MIDI clock [measured 19 Dec 2026]. The
display shows the note in place of the milliseconds [code]:

All rows: code (the 2.0 build), unless a row says otherwise.

| ID | Edit A | Display | Length |
|---|---|---|---|
| EA0 | 0 | `16` | a 16th |
| EA1 | 1 | `8t` | an eighth triplet |
| EA2 | 2 | `16.` | a dotted 16th |
| EA3 | 3 | `8` | an eighth |
| EA4 | 4 | `4t` | a quarter triplet |
| EA5 | 5 | `8.` | a dotted eighth |
| EA6 | 6 | `4` | a quarter |
| EA7 | 7 | `2t` | a half triplet |
| EA8 | 8 | `4.` | a dotted quarter |
| EA9 | 9 | `2` | a half |
| EA10 | 10 | `2.` | a dotted half |
| EA11 | 11 | `1` | a bar |
| EA12 | 12 | `1.` | a dotted bar |
| EA13 | 13 and up | `2b` | two bars |

| ID | Effects | Which Edit A sets the delay | Tag |
|---|---|---|---|
| E1 | 10 Delay, 11 Echo | Edit A L sets the left side; the right side is the left × a ratio picked by **Variation**: 1 ×1, 2 ×3/4, 3 ×2/3, 4 ×1/2, 5 ×4/3, 6 ×3/2, 7 ×2; 8–28 repeat those seven, 29–32 are ×1. Edit A R shows `--` | measured 19 Dec 2026 (V 1, 2), code |
| E2 | 20 Tremolo & Delay; 30–32 the echo combinations | Edit A R, both sides | measured 19 Dec 2026 |
| E3 | 21 Delay & Reverb, 28 Tremolo / Reverb, 29 Delay / Reverb | Edit A L. On 28 and 29 the delay is on the left side only (the right side is the reverb); on 21 the delay feeds the reverb | measured 19 Dec 2026 |

A delay too long for its line is halved until it fits: under 5.59 s on effects 10–20 and 30–32, under 0.70 s on
21, 28 and 29, so at 60 BPM a quarter on 28 plays as an eighth [code]. The time is written where stock writes
the milliseconds value, so stock's short gain dip around a change still applies [code].

**The clock.** Each beat is the sum of 24 clock intervals timed by the CPU's Timer2 (1 µs). Slower than about
40 BPM is ignored; Start, Continue and Stop restart the measurement; no clock for 0.5–0.75 s counts as stopped. The
tempo in use changes only when a new beat differs by more than 0.2 % [code]. Each beat is measured on its own, so
one late clock byte (tens of ms) moves the delay for that beat and the next beat puts it back [measured 19 Dec 2026]: a steady
clock source doesn't show it.

**No clock.** The last tempo is kept, and saved to the EEPROM 5 s after the clock stops if it changed, so it
survives power-off [code]. At power-on a saved value outside about 40–250 BPM means 120 BPM. A unit whose EEPROM
bytes there were never written reads `0x66` (not `0xFF`) on the unit we have, which passes that check: such a unit
starts at 71.5 BPM until a tempo is first set by clock, CC 31 or tapping [measured 19 Dec 2026].

**Tempo view.** Hold **EDIT A + EDIT B**: the display shows the tempo in BPM, rounded, until you let go [measured 19 Dec 2026].
That key pair has no stock function [code].

### Synced LFOs (O1)

With t ≠ 0, **Variation** ("Mod. Frequency" in the manual) on the ten modulation effects (18 Flanger, 19 Chorus,
20 Tremolo & Delay, 23 and 26 Flanger & / / Reverb, 24 and 27 Chorus & / / Reverb, 28 Tremolo / Reverb, 31
Flanger / Echo, 32 Chorus / Echo) picks a cycle length, shown in place of the number [measured 19 Dec 2026 (on 20 and 28), code
for the rest; the displays code]:

All rows: code (the 2.0 build; cycles measured 19 Dec 2026 on effects 20 and 28), unless a row says otherwise.

| ID | Variation | Display | Cycle | At 120 BPM |
|---|---|---|---|---|
| LV1 | 1, 2, 3 | `8b` `4b` `2b` | 8, 4, 2 bars | 0.0625, 0.125, 0.25 Hz |
| LV2 | 4, 5 | `1.` `1` | 1½ bars, 1 bar | 0.333, 0.5 Hz |
| LV3 | 6–10 | `2.` `2` `4.` `2t` `4` | dotted half … quarter | 0.667–2 Hz |
| LV4 | 11–16 | `8.` `4t` `8` `16.` `8t` `16` | dotted eighth … 16th | 2.67–8 Hz |
| LV5 | 17–32 | `16` | a 16th | 8 Hz |

The phase can't be set from the CPU, so a cycle starts wherever it is, not on the downbeat. The flangers' depth
still follows the Variation number, as in stock; on the choruses only the voice stock's Variation moves follows
the clock [code].

### Beat light (O2)

While a clock runs, the right digit's decimal point lights for the first 3 clock ticks of each beat (62 ms at 120
BPM), on every screen [measured 19 Dec 2026].

### Freeze (O3, P2)

**CC 64** on the unit's channel (a sustain pedal): 64 and up holds, below 64 releases. It works on 10, 11, 20,
21, 28, 29 and 30–32 and is ignored elsewhere; a preset load releases it [code; measured 19 Dec 2026 (on 10, 11, 21, 29)].
Holding closes the delay line's input and sets its feedback to unity, so the dry signal still passes and the
repeats circulate. Delay (10) and the delays inside 21, 28, 29 hold (no measurable loss over 4 s); Echo, 20 and 30–32 keep stock's
1 kHz low-pass in the loop, so their frozen repeats darken and fade (a 250 Hz tone holds within 1.4 dB for 4 s, a
2 kHz click dies away) [measured 19 Dec 2026]. Releasing restores every word stock would have set [code].

### Tempo by CC (O6) and tap tempo (P3)

**CC 31** on the unit's channel sets the tempo to 60 + value BPM (60–187) while no clock runs [measured 19 Dec 2026].
**Tap tempo**: hold EDIT A + EDIT B and tap **EQ LO**. From the second tap the tempo is the taps' average spacing,
shown as you tap; a pause of 1.5 s or more starts a new run; a run ends after 32 taps; a running clock wins
[code; measured 19 Dec 2026 (at 120 BPM)]. Both are saved like a clock tempo.

CC 31 and CC 64 need controller receive on (MIDI menu page `C` = 1 or 3), as the stock CCs do [measured 19 Dec 2026].

## The SysEx monitor protocol (F1, F3)

```
request  F0 00 20 32 dd 07 48 op args... F7      (any dd, as stock)
reply    F0 00 20 32 ch 07 08 op|40 ...  F7      (ch = MIDI channel - 1; op 7F = refused, then the refused op)

00 ping                           -> 40 02 00 00 flags   version 2.0.0; flags: bit 0 Timer2 counts,
                                                         bit 1 sync on, bit 2 a clock is running
01 peek sp a0 a1 a2 n  (n <= 64)  -> 41 sp a0 a1 a2 n <2n nibbles, high first>
02 poke sp a0 a1 a2 hi d0..d3     -> 42 sp a0 a1 a2 sum7   (hi: bit i = bit 7 of d_i; sum of the bytes read back)
03 call a0 a1 a2 hi A B           -> 43 hi A B             (A, B after the call; hi bit 0 = A.7, bit 1 = B.7)
04 stream rate                    -> 44 rate               (0 off, 1 / 2 / 3 = a meter frame every 32 / 64 / 128 ms)
```

Addresses are 16 bits, three 7-bit bytes least significant first [measured 19 Dec 2026].

| ID | Space `sp` | Range | Notes | Tag |
|---|---|---|---|---|
| A0 | 0 IRAM | `00`–`FF` | the 8051's internal RAM, registers and bit space | measured 19 Dec 2026 |
| A1 | 1 code | `0000`–`7FFF` | the program as the CPU sees it (D3/D4 already straight); read only, a poke is refused | measured 19 Dec 2026 |
| A2 | 2 EEPROM | `000`–`3FF` | presets and settings ([file-formats.md](https://wiki.jamtronix.com/dsp1000p/file-formats/index.md)); a poke writes it (3 ms a byte) | measured 19 Dec 2026 (peek); code (poke) |
| A3 | 3 DSP | `000`–`3FF` | the DSP's coefficient words: byte address = 4 × word + byte, most significant first; a poke must be one whole word (address a multiple of 4, four bytes) | measured 19 Dec 2026 (peek); code (poke) |

Why the frame is so small: the stock receive ring is 16 bytes, and the UART interrupt shows a SysEx frame to the
main loop only once its `F7` is in it, so a request carries at most 11 bytes after the command byte. Hence 7-bit
packing for poke data (one whole DSP word fits) and nibble pairs only in replies [code].

The **meter stream** sends stock's own meter reply, `F0 00 20 32 ch 07 04` + 8 bytes `F7`, once a period (5.1 ms
on the wire); it is off at every power-on [measured 19 Dec 2026]. The 8 bytes are 7 bytes as one most-significant-first bit
string, 7 bits a byte: the top 16 bits of DSP words `0xFA` and `0xFB` (the input meters), then zeros [code].

### A remote panel through the monitor

The stock firmware keeps everything the panel shows in IRAM and reads its keys into a latch, so the monitor is
enough for a remote panel [measured 19 Dec 2026]:

| ID | To | Do | Tag |
|---|---|---|---|
| R1 | read the display | peek IRAM `44`–`53`: the three digits' segments, both level ladders and the button LEDs ([hardware.md](https://wiki.jamtronix.com/dsp1000p/hardware/index.md)) | measured 19 Dec 2026 |
| R2 | press a key | poke a key code into IRAM `29`, wait at least 100 ms, poke `00`. Holds and two keys of one row work the same way (codes in [hardware.md](https://wiki.jamtronix.com/dsp1000p/hardware/index.md#keys)) | measured 19 Dec 2026 |
| R3 | turn the wheel | poke a signed step count into IRAM `54`, which the wheel interrupt adds to | code (emulator) |

## How it is spliced in

The added code lives in space the stock program doesn't use, all `0x00` in stock [code]:

All rows: code (the stock image and the 2.0 build), unless a row says otherwise.

| ID | Space | Size | Used |
|---|---|---|---|
| G1 | the unused gap `0x6377`–`0x6B1B` | 1,957 bytes | 1,909 |
| G2 | the zero tails of two short DSP programs (`0x6BDC`–`0x6C1B`, `0x6CE2`–`0x6D1B`), which their loaders never read | 122 bytes | 38 |
| G3 | the zero words at the ends of seven DSP programs (`0x6B3A`, `0x6C43`, `0x6D88`, `0x707F`, `0x72E6`, `0x7994`, `0x7CDC`): 2.0's loaders send the same number of zero words without reading them, so the DSP gets the same stream | 888 bytes | 791 |

RAM is scarcer: 2.0 uses the five IRAM bytes nothing in stock refers to (`20`–`23`, `29`), the stock SysEx
parser's reply scratch (`64`–`6C`, main-loop only), and the top of the stack area (`F5`–`FF`); stock sets the
stack pointer to `D0`, and the stack, with everything running at once, peaks at `EB` in the emulator [code].

Each hook replaces a few stock bytes with a jump or call into the added code, which does the stock work it
displaced and returns. The patcher checks the stock image by its SHA-256, so every hook site holds exactly these
bytes [code]:

All rows: code (the stock image and the 2.0 build), unless a row says otherwise.

| ID | Site | Stock bytes | What the hook does |
|---|---|---|---|
| H1 | `1473` SysEx parser | `64 F7 70 BE` | command `48` to the monitor; any 5-byte stock frame carries on |
| H2 | `18D7` key scan (Timer0 interrupt) | `F4 60 06` | ORs the virtual key (IRAM `29`) into each scan; tempo view and taps |
| H3 | `1995` reset | `12 19 A7` | UART init, then start Timer2, load page t and the tempo |
| H4 | `1A09` UART interrupt | `20 E3 F6` | stock drops `F8`–`FF` here; 2.0 times `F8` and handles Start / Continue / Stop |
| H5 | `08F4` main loop | `12 11 85` | stop detection, retiming, tempo save and view, taps, meter stream; then stock's MIDI dispatch |
| H6 | `1D30` number formatter | `20 65 51` | note names and the tempo on the display |
| V1 | `1DF3` version display | `79` | `24`: the first digit shows `2.` |
| S1 | `4B1E` effects 10, 11 left delay time | `78 B6 12` | the synced time when t ≠ 0, else the stock code |
| S2 | `4B0A` effects 10, 11 right delay time | `78 BB 12` | as S1, with the Variation ratio |
| S3 | `4B76` effects 30–32 echo time | `78 BB E6` | as S1 |
| S4 | `4965` effect 20 delay time | `78 BB E6` | as S1 |
| S5 | `5406` effects 21, 28, 29 delay time | `78 B6 E6` | as S1, on the second delay line |
| N1 | `17B4` MIDI menu page table | `90 17 A3` | a table with page t added |
| N2 | `17F2` menu page count | `64 06` | seven pages |
| N3 | `17F8` page d index | `64 05` | d is now the seventh |
| N4 | `159D` back from page d | `75 3D 05` | to the new index |
| N5 | `180C` next page | `05 34 02 08 F4` | through t |
| N6 | `181B` previous page | `15 34 02 08 F4` | through t |
| N7 | `1823`, `1836` menu exits | `12 2F AA` | also save page t and retime |
| D1 | `32F1` effect load (all parameters) | `E5 5E 14` | stock, then the LFO rate; releases freeze |
| D2 | `3301` one parameter's handler | `14 C3 33` | stock, then the LFO rate |
| C1 | `1234` CC range check | `B4 0B 00` | CC 31 tempo, CC 64 freeze; every other CC outside 20–30 still dropped |
| B1 | `18AB` display interrupt | `30 40 0B` | the beat light, in the segments as they go out (display RAM untouched) |
| L1 | `1F2D`, `1F36` boot DSP program | `40`, `C2` | read 36 words, make the rest |
| L2 | `1F5B`, `1F64` dump-receive DSP program | `40`, `C2` | the same |
| L3 | `2842` between-effects DSP program | `7D 40 12 1E 0C` | the loader that makes the zero words |
| L4 | `2195`, `222E`, `25BE`, `273D` effect-program loads | `12 1E 0A` | the same |

## Source of the added code

8051 assembly for `sdas8051` (from SDCC), linked at absolute addresses; the patcher below holds its assembled
bytes. Assembling this source with `sdas8051 -plosgff` and linking with `sdld -i` gives exactly those bytes.

```asm
; DSP1000P firmware 2.0: additions to the stock REV 1.0a image (8051 code, plain, not D3/D4-scrambled).
; Assemble with sdas8051 (SDCC) and link at absolute addresses; the result is overlaid on the stock image. Every
; byte it writes is either at a hook site (which must hold the stock bytes the write-up lists) or in the free gap
; 0x6377-0x6B1B or the two DSP-program tails 0x6BDC/0x6CDC, all 0x00 in stock).
;
; Part 1: the SysEx monitor (F1). Part 2: tempo sync of the delay times to MIDI clock (F2). Part 3: the meter
; stream (F3). Part 4: the DSP-program loaders. Part 5: synced LFOs, beat light, freeze, tempo by CC (O1-O6).
; Part 6: half / double time, freeze on the D4 delays, tap tempo (P1-P3). IDs as in firmware-2.0.md.
;
; Stock facts used (read from the REV 1.0a code; hardware.md and midi-undocumented.md):
;   receive ring IRAM 0x80-0x8F, get pointer 0x0A; the UART ISR strips F0's 00 20 32 and only makes a
;   SysEx frame visible to the main loop once its F7 is in the ring, so a whole frame (<= 16 ring bytes)
;   is there when the parser runs
;   0x1B24  A = ring byte at get + A          (clobbers R0)
;   0x1B2D  drop A bytes from the ring
;   0x1B38  send a MIDI byte (F0 sends F0 00 20 32)   (clobbers R0, B)
;   0x1E9F  read DSP coefficient B -> IRAM 0x60-0x63, MSB first (clobbers 0x5F-0x63, R0, R2, B)
;   0x62D7  write DSP coefficient B <- IRAM 0x60-0x63
;   0x2DE4  A = EEPROM byte at DPTR             (clobbers R5)
;   0x2DC9  EEPROM byte at DPTR <- A, then a 3 ms wait (clobbers R5)
;   0x56    MIDI channel - 1 (low nibble), as stock replies use it
;
; Monitor frame (manufacturer 00 20 32, model 07, command 48, which stock ignores):
;   request  F0 00 20 32 dd 07 48 op args... F7      (the unit takes any dd, as stock does)
;   reply    F0 00 20 32 ch 07 08 op|40 ...  F7      (op 7F = refused, followed by the refused op)
; Numbers are 7-bit: an address is a0 a1 a2 (LSB first, 16 bits); peek replies carry data as nibble pairs,
; high nibble first; poke data is one high-bits byte (bit i = bit 7 of data byte i) then up to 4 bytes.
;   00 ping                              -> 40 02 00 00 flags  (version 2.0, build 0; flags: bit 0 Timer2 counts, 1 sync on, 2 clock running)
;   01 peek sp a0 a1 a2 n   (n <= 64)    -> 41 sp a0 a1 a2 n <2n nibbles>
;   02 poke sp a0 a1 a2 hi d0..d3        -> 42 sp a0 a1 a2 sum7   (sum of the bytes read back, & 0x7F)
;   03 call a0 a1 a2 hi A B              -> 43 hi A B             (A, B after the call; hi bit0 = A.7, bit1 = B.7)
;   04 stream rate  (0 off, 1-3)         -> 44 rate               (meter frames every 32/64/128 ms)
; Spaces: 0 IRAM (00-FF), 1 code (read only), 2 EEPROM (000-3FF), 3 DSP coefficients (byte address =
; 4 x word + byte, MSB first; a poke must be one whole word: address a multiple of 4, 4 bytes).

        .module fw
        .area   FW (ABS,CODE)

; ---- scratch: the stock SysEx parser's own reply area (main-loop context only) ----------------------
OP      = 0x64
SPACE   = 0x65
ADRL    = 0x66
ADRH    = 0x67
CNT     = 0x68
IDX     = 0x69
SUM     = 0x6A
HIB     = 0x6B
F7I     = 0x6C

RING_AT = 0x1B24
RING_DROP = 0x1B2D
MIDI_TX = 0x1B38
DSP_RD  = 0x1E9F
DSP_WR  = 0x62D7
EE_RD   = 0x2DE4
EE_WR   = 0x2DC9

; ---- hook H1: the SysEx parser, where stock demands F7 as the 5th byte -----------------------------
        .org    0x1473
        ljmp    mon_check               ; was XRL A,#0xF7 / JNZ 0x1435
        nop

; ---- hook H2: the key-scan in the Timer0 ISR (bank 2), where the matrix reading becomes a key code -----
; A virtual key: whatever code the host pokes into VKEY is ORed into every scan, so a remote press is the
; same as a finger on the panel (held for as long as VKEY stays set; combos = two codes of one row ORed).
VKEY    = 0x29                          ; free IRAM (no stock reference)
        .org    0x18D7
        lcall   vk_hook                 ; was CPL A / JZ 0x18E0

; =====================================================================================================
; Part 2: tempo sync (F2). State:
;   0x20-0x23 (no stock reference); the top of the stack area 0xF6-0xFF (stock's stack starts at 0xD1;
;   in an emulator of the board it peaks at 0xE4 in stock and 0xEB with 2.0).
RUN     = 0x00                          ; clock running: ticks are being measured
TNEW    = 0x01                          ; ISR -> main: a new beat length in MEAS
TSEEN   = 0x02                          ; ISR -> main: a tick since the last poll
TSHOWN  = 0x03                          ; the tempo view is on the display
FRZ     = 0x04                          ; freeze held (O3)
SSENT   = 0x05                          ; meter frame sent in this period (F3)
TVIEW   = 0x06                          ; EDIT A + EDIT B held (ISR -> main)
TDIRTY  = 0x07                          ; APP differs from the EEPROM copy
TCOUNT  = 0x21                          ; ticks in this beat (ISR)
PAGET   = 0x22                          ; flag bits, written only by this code (bit-addressable 0x10-0x17):
SYNC    = 0x10                          ;   page t != 0
HALF    = 0x11                          ;   page t = 2: half time
DBL     = 0x12                          ;   page t = 3: double time
TAPDN   = 0x13                          ;   ISR: EQ LO down in the tempo view
TAPEV   = 0x14                          ;   ISR -> main: a tap
TVAL    = 0xF5                          ; MIDI-menu page t value 0-3 (the menu writes it through 0x34)
STAMP   = 0x23                          ; 0x2A (the stock 256 ms counter) at the last tick
LAST    = 0xF6                          ; Timer2 at the last tick (lo, hi)
APP     = 0xF8                          ; beat length in use, 32 us units (lo, hi); 15625 = 120 BPM
ACCU    = 0xFA                          ; sum of tick intervals, us (lo, mid, hi)
MEAS    = 0xFD                          ; last measured beat, 32 us units (lo, hi)
SRATE   = 0xFF                          ; meter stream: the 0x15 (ms counter) bit that halves its period; 0 = off
EE_T    = 0x03EC                        ; EEPROM: page t, then APP lo, hi
TL2     = 0xCC
TH2     = 0xCD
T2CON   = 0xC8
EA      = 0xAF

; ---- hook V1: the power-on version display (EFFECT held) shows "2.0" -------------------------------
        .org    0x1DF3
        .db     0x24                    ; "2." (was 0x79, "1.")

; ---- hook H3: reset, in place of the UART init call ------------------------------------------------
        .org    0x1995
        lcall   fw_init                 ; was LCALL 0x19A7
; ---- hook H4: UART ISR, where stock drops real-time bytes (F8-FF) -----------------------------------
        .org    0x1A09
        ljmp    rt_hook                 ; was JB ACC.3,0x1A02
; ---- hook H5: main loop top, in place of the MIDI dispatch call --------------------------------------
        .org    0x08F4
        lcall   fw_poll                 ; was LCALL 0x1185
; ---- hook H6: the number formatter (shows synced Edit A as a note value) ----------------------------
        .org    0x1D30
        ljmp    fmt_hook                ; was JB bit 0x65,0x1D84
; ---- hooks S1-S5: the delay-time writers -----------------------------------------------------------
        .org    0x4B1E                  ; E10/E11 left time (c4B)
        ljmp    s_dl_l
        .org    0x4B0A                  ; E10/E11 right time (c4C)
        ljmp    s_dl_r
        .org    0x4B76                  ; E30-E32 echo time (c4C)
        ljmp    s_echo
        .org    0x4965                  ; E20 tremolo & delay time (c4B, c4C)
        ljmp    s_trdl
        .org    0x5406                  ; E21, E28, E29 delay time (c7B, D4 line)
        ljmp    s_d4
; ---- hooks N1-N7: the MIDI menu gets page t between S and d ---------------------------------------
        .org    0x17B4
        mov     dptr,#menu_tab          ; was MOV DPTR,#0x17A3
        .org    0x17F2
        xrl     a,#0x07                 ; was #0x06: seven pages
        .org    0x17F8
        xrl     a,#0x06                 ; was #0x05: page d is now the seventh
        .org    0x159D
        mov     0x3D,#0x06              ; was #0x05 (back from page d)
        .org    0x180C
        ljmp    menu_ptr                ; was INC 0x34 / LJMP 0x08F4
        nop
        nop
        .org    0x181B
        ljmp    menu_ptr                ; was DEC 0x34 / LJMP 0x08F4
        nop
        nop
        .org    0x1823
        lcall   menu_save               ; was LCALL 0x2FAA
        .org    0x1836
        lcall   menu_save               ; was LCALL 0x2FAA


; =====================================================================================================
; Part 4: room. Most DSP programs end in zero words that the loaders read out of the EPROM. These loaders now
; send the same number of zero words without reading them, so the DSP gets the same stream byte for byte
; (checked in an emulator: every program load is word for word stock's) and those EPROM bytes are free.
; ---- the two short programs whose loaders already make their own zeros: read fewer, make more ---------
        .org    0x1F2D
        .db     36                      ; boot program 0x6D1C: 36 words from the EPROM (was 64) ...
        .org    0x1F36
        .db     0xC2+28                 ; ... then 194 + 28 zero words
        .org    0x1F5B
        .db     10                      ; dump-receive program 0x6B1C: 10 words (was 64) ...
        .org    0x1F64
        .db     0xC2+54                 ; ... then 194 + 54
; ---- the between-effects program and four effect programs: n words, then z zeros (n + z as before) ---
        .org    0x2842
        lcall   ld_u2                   ; was MOV R5,#0x40 / LCALL 0x1E0C (66 words)
        nop
        nop
        .org    0x2195
        lcall   ld_d2                   ; was LCALL 0x1E0A (258 words), program 0x79F4
        .org    0x222E
        lcall   ld_d3                   ; program 0x76EE
        .org    0x25BE
        lcall   ld_d5                   ; program 0x70E2
        .org    0x273D
        lcall   ld_d6                   ; program 0x6DDC

        .org    0x6B3A                  ; freed: the dump-receive program's zero words
ld_u2:  mov     r5,#13
        mov     a,#53
        sjmp    ldnz
ld_d2:  mov     r5,#248
        mov     a,#10
        sjmp    ldnz
ld_d3:  mov     r5,#226
        mov     a,#32
        sjmp    ldnz
ld_d5:  mov     r5,#172
        mov     a,#86
        sjmp    ldnz
ld_d6:  mov     r5,#225
        mov     a,#33
; DPTR = program, R5 = words from the EPROM, A = zero words after them; as 0x1E0C: command 0x66, the words,
; then 0x6F (clobbers A, R0, R5, DPTR, like 0x1E0C)
ldnz:   push    acc
        mov     r0,#0x20
        mov     a,#0x66
        movx    @r0,a
        mov     r0,#0x10
1$:     lcall   0x1E33                  ; one 3-byte word from DPTR
        djnz    r5,1$
        pop     acc
        mov     r5,a
2$:     lcall   0x1E24                  ; one zero word
        djnz    r5,2$
        ljmp    0x1E1E                  ; command 0x6F, return

; ---- tables (freed area, then the receive program's unread tail from 0x6BDC) ---------------------------
NOTE_SEG:                               ; 7-segment (0 = lit; a..g dp = bits 0..7): 0x44, 0x45, 0x46 per note 0..15
        .db     0xFF,0xF9,0x82          ; 16
        .db     0xFF,0x80,0x87          ; 8t
        .db     0xFF,0xF9,0x02          ; 16.
        .db     0xFF,0xFF,0x80          ; 8
        .db     0xFF,0x99,0x87          ; 4t
        .db     0xFF,0xFF,0x00          ; 8.
        .db     0xFF,0xFF,0x99          ; 4
        .db     0xFF,0xA4,0x87          ; 2t
        .db     0xFF,0xFF,0x19          ; 4.
        .db     0xFF,0xFF,0xA4          ; 2
        .db     0xFF,0xFF,0x24          ; 2.
        .db     0xFF,0xFF,0xF9          ; 1 (a bar)
        .db     0xFF,0xFF,0x79          ; 1. (a bar and a half)
        .db     0xFF,0xA4,0x83          ; 2b (two bars)
        .db     0xFF,0x99,0x83          ; 4b (four bars: LFOs only)
        .db     0xFF,0x80,0x83          ; 8b (eight bars: LFOs only)
NOTE_MD:                                ; (3 num, 2 den) per note 0..15, num/den in beats
        .db     3,8,  3,6,  9,16, 3,4,  6,6,  9,8,  3,2
        .db     12,6, 9,4,  6,2,  9,2,  12,2, 18,2, 24,2, 48,2, 96,2
RATIO:                                  ; right = left x num / den, Variation 1..7 (repeating to 28; 29-32 x1)
        .db     1,1, 3,4, 2,3, 1,2, 4,3, 3,2, 2,1
menu_tab:                               ; (count, letter) per page: c O C P S t d
        .db     0x11,0xA7, 0x02,0xA3, 0x04,0xC6, 0x04,0x8C, 0x02,0x92, 0x04,0x87, 0x03,0xA1
MASK_L: .db     0x00,0x03,0x10,0x18     ; Edit A L synced: E10 E11 E21 E28 E29 (bit = effect - 1)
MASK_R: .db     0x00,0x00,0x08,0xE0     ; Edit A R synced: E20 E30 E31 E32
MASK_D: .db     0x00,0x03,0x00,0x00     ; Edit A R shown as "--": E10 E11 (the ratio comes from Variation)
MASK_V: .db     0x00,0x00,0xCE,0xCE     ; Variation = LFO rate: E18 E19 E20 E23 E24 E26 E27 E28 E31 E32


; =====================================================================================================
; Part 5: O1 synced LFOs, O2 beat light, O3 freeze, O6 tempo by CC
; ---- hook D1: effect push-all (every effect / preset load) -------------------------------------------
        .org    0x32F1
        ljmp    pa_hook                 ; was MOV A,0x5E / DEC A
; ---- hook D2: one parameter's handler (A = edit-buffer offset: 1 = Variation) -------------------------
        .org    0x3301
        ljmp    pd_hook                 ; was DEC A / CLR C / RLC A
; ---- hook C1: CC receive, the 20..30 range check -------------------------------------------------------
        .org    0x1234
        lcall   cc_hook                 ; was CJNE A,#0x0B,0x1237 (A = CC - 20); 0x1237 JNC drops CY = 0
; ---- hook B1: display ISR, as a bank's segments go out ------------------------------------------------
        .org    0x18AB
        lcall   beat_seg                ; was JNB 0x40,0x18B9

        .org    0x72E6                  ; freed: the D5 program's zero words (258 B)
pa_hook:
        clr     FRZ                     ; a load sets inputs and feedback afresh
        lcall   1$
        ljmp    lfo_sync
1$:     mov     a,0x5E
        dec     a
        ljmp    0x32F4
pd_hook:
        lcall   1$
        ljmp    lfo_sync
1$:     dec     a
        clr     c
        rlc     a
        ljmp    0x3304

; CY = the current effect has a Variation-rate LFO
is_lfo: mov     dptr,#MASK_V
        ljmp    emask

; Variation 1..32 -> note 15 (8 bars) .. 0 (a 16th); 17..32 = a 16th
lfo_idx:
        cjne    a,#17,1$
1$:     jc      2$
        mov     a,#16
2$:     cpl     a
        add     a,#17                   ; 16 - A
        ret

; the LFO rate word = 2^32 x D / (beat x M), beat in 32 us units: D2 c(0x0E), D4 c(0x59)
lfo_sync:
        jnb     SYNC,9$
        lcall   is_lfo
        jnc     9$
        mov     r0,#0xB5
        mov     a,@r0
        lcall   lfo_idx
        rl      a
        push    acc
        lcall   q_app                   ; 0x18..0x1A = (2^32 - 1) / beat
        pop     acc
        push    acc
        inc     a
        mov     dptr,#NOTE_MD
        movc    a,@a+dptr
        mov     0x1D,a
        lcall   mul24                   ; x D
        pop     acc
        mov     dptr,#NOTE_MD
        movc    a,@a+dptr
        lcall   div24                   ; / M
        lcall   t_scale_r               ; half / double time
        mov     a,0x5E
        mov     b,#0x0E                 ; D2: LFO 3's phase increment
        cjne    a,#21,1$
1$:     jc      2$
        cjne    a,#30,3$
3$:     jnc     2$
        mov     b,#0x59                 ; D4 (effects 21-29): the LFO's phase increment
2$:     ljmp    put_n
9$:     ret

; 0x18..0x1B = 0xFFFFFFFF / beat (uses 0x1C-0x1F)
q_app:  mov     a,#0xFF
        mov     0x18,a
        mov     0x19,a
        mov     0x1A,a
        mov     0x1B,a
        clr     a
        mov     0x1C,a
        mov     0x1D,a
        mov     r0,#APP
        mov     0x1E,@r0
        inc     r0
        mov     0x1F,@r0
        mov     b,#32
1$:     lcall   shl3
        mov     a,0x1C
        rlc     a
        mov     0x1C,a
        mov     a,0x1D
        rlc     a
        mov     0x1D,a
        jc      2$                      ; a 17th bit: certainly >= the divisor
        mov     a,0x1C
        clr     c
        subb    a,0x1E
        mov     a,0x1D
        subb    a,0x1F
        jc      3$
2$:     mov     a,0x1C
        clr     c
        subb    a,0x1E
        mov     0x1C,a
        mov     a,0x1D
        subb    a,0x1F
        mov     0x1D,a
        inc     0x18
3$:     djnz    b,1$
        ret

; ---- B1: the beat light: the right digit's decimal point flips for the first 3 ticks of each beat -------
beat_seg:                               ; (Timer0 ISR, bank 2: A = segments, R1 = their bank)
        cjne    r1,#0x46,1$
        jnb     RUN,1$
        push    acc
        mov     a,TCOUNT
        add     a,#256-3
        pop     acc
        jc      1$
        xrl     a,#0x80
1$:     jb      0x40,2$                 ; stock: JNB 0x40,0x18B9
        dec     sp
        dec     sp
        ljmp    0x18B9
2$:     ret                             ; on at 0x18AE

; P3, continued: tempo = (now - first) x 251 / (8 x intervals)
tap_set:
        mov     0x1D,#251               ; ms-counter units -> 32 us units: x 251 / 8 (a unit is ~1.0045 ms:
                                        ; Timer0 reloads 0xFC1A in its ISR, 998 counts plus the latency)
        lcall   mul24
        mov     r0,#ACCU+2
        mov     a,@r0
        jnb     acc.5,5$                ; 32 taps: start a new run (the divisor must stay below 256)
        ljmp    tap_first
5$:     rl      a
        rl      a
        rl      a                       ; / (8 x intervals)
        lcall   div24
        mov     a,0x19
        add     a,#256-0x1D             ; faster than about 250 BPM: ignore
        jnc     9$
        mov     r0,#APP
        mov     @r0,0x18
        inc     r0
        mov     @r0,0x19
        setb    TDIRTY
        mov     STAMP,0x2A
        jnb     SYNC,9$
        ljmp    retime
9$:     ret
        .org    0x7CDC                  ; freed: the D2 program's zero words (30 B)
tap_first:
        mov     r0,#LAST                ; first tap of a run
        mov     @r0,0x01
        inc     r0
        mov     @r0,0x02
        mov     r0,#ACCU+2
        mov     @r0,#0
        ret

        .org    0x6C43                  ; freed: the between-effects program's zero words (159 B)
; ---- C1: CC 31 tempo, CC 64 freeze; everything outside 20..30 is still dropped --------------------------
cc_hook:
        cjne    a,#0x0B,1$
1$:     jc      9$                      ; 20..30: stock
        cjne    a,#31-20,2$
        lcall   cc_tempo
        sjmp    8$
2$:     cjne    a,#64-20,8$
        mov     a,0x19
        jb      acc.6,3$
        lcall   frz_off
        sjmp    8$
3$:     lcall   frz_on
8$:     clr     c
9$:     ret

; O6: BPM = 60 + value, only while no clock runs
cc_tempo:
        jb      RUN,9$
        mov     a,0x19
        add     a,#60
        mov     0x18,#0x38              ; 1,875,000 = one minute in 32 us units
        mov     0x19,#0x9C
        mov     0x1A,#0x1C
        lcall   div24
        mov     r0,#APP
        mov     @r0,0x18
        inc     r0
        mov     @r0,0x19
        setb    TDIRTY
        mov     STAMP,0x2A
        jnb     SYNC,9$
        ljmp    retime
9$:     ret

; O3: freeze the delay family: inputs to the lines off, feedback 1.0
frz_on: jb      FRZ,9$
        mov     a,0x5E
        lcall   is_d4dl
        jc      40$
        cjne    a,#30,1$
1$:     jnc     30$                     ; 30-32: the echo side only
        mov     b,#0x04                 ; 10, 20: feedback 04 / 08
        cjne    a,#10,2$
        sjmp    3$
2$:     cjne    a,#20,21$
        sjmp    3$
21$:    cjne    a,#11,9$
        mov     b,#0x05                 ; 11: 05 / 07
3$:     setb    FRZ
        push    b
        mov     b,#0x01
        lcall   w_zero
        mov     b,#0x02
        lcall   w_zero
        pop     b
        push    b
        lcall   w_one
        pop     b
        clr     c
        mov     a,#0x0C                 ; the pair's other word: 04 -> 08, 05 -> 07
        subb    a,b
        mov     b,a
        ljmp    w_one
30$:    setb    FRZ
        mov     b,#0x02
        lcall   w_zero
        mov     b,#0x08
        ljmp    w_one
40$:    ljmp    frz_d4
9$:     ret

w_zero: clr     a
        mov     0x60,a
        mov     0x61,a
        mov     0x62,a
        mov     0x63,a
        ljmp    DSP_WR
w_one:  mov     0x60,#0x7F              ; 1.0 as stock writes it (0x6197)
        mov     a,#0xFF
        mov     0x61,a
        mov     0x62,a
        mov     0x63,a
        ljmp    DSP_WR

        .org    0x6D88                  ; freed: the boot program's zero words (84 B)
frz_off:
        jbc     FRZ,1$
        ret
1$:     mov     a,0x5E
        lcall   is_d4dl
        jnc     11$
        ljmp    pa_hook                 ; 21 28 29: rerun the effect's stock load (every word back)
11$:    lcall   0x6197                  ; stock: c01 = c02 = 1.0
        mov     a,0x5E
        cjne    a,#10,2$
        lcall   0x4C61                  ; stock Edit B writers: E10 04, 08
        ljmp    0x4C57
2$:     cjne    a,#11,3$
        lcall   0x4C43                  ; E11 05, 07
        ljmp    0x4C39
3$:     cjne    a,#20,4$
        ljmp    0x4905                  ; E20 04 + 08
4$:     ljmp    0x4C57                  ; 30-32: 08


        .org    0x707F                  ; freed: the D6 program's zero words (99 B)
; ---- P1: page t value -> flags --------------------------------------------------------------------------
t_bits: mov     r0,#TVAL
        mov     a,@r0
        clr     SYNC
        clr     HALF
        clr     DBL
        jz      9$
        setb    SYNC
        cjne    a,#2,1$
        setb    HALF
1$:     cjne    a,#3,9$
        setb    DBL
9$:     ret

; delay samples in 0x18-0x1A: half time doubles them, double time halves them
t_scale_n:
        jb      HALF,t_x2
        jb      DBL,t_d2
        ret
; an LFO rate in 0x18-0x1A: the other way round
t_scale_r:
        jb      HALF,t_d2
        jb      DBL,t_x2
        ret
t_x2:   ljmp    shl3                    ; 0x18-0x1B one bit left
t_d2:   clr     c
        mov     a,0x1A
        rrc     a
        mov     0x1A,a
        mov     a,0x19
        rrc     a
        mov     0x19,a
        mov     a,0x18
        rrc     a
        mov     0x18,a
        ret

; ---- P2: freeze on the D4 delays: inputs to the line (c88 L, c89 R) off, feedback c87 = 1.0 ---------------
is_d4dl:                                ; CY = A is 21, 28 or 29 (A kept)
        cjne    a,#21,1$
        sjmp    2$
1$:     cjne    a,#28,3$
        sjmp    2$
3$:     cjne    a,#29,4$
2$:     setb    c
        ret
4$:     clr     c
        ret
frz_d4: setb    FRZ
        mov     b,#0x88
        lcall   w_zero
        mov     b,#0x89
        lcall   w_zero
        mov     b,#0x87
        ljmp    w_one

        .org    0x7994                  ; freed: the D3 program's zero words (96 B)
; ---- P3: tap tempo: hold EDIT A + EDIT B, tap EQ LO. With no clock: tempo = the taps' average spacing ----
; LAST = the first tap's ms time, ACCU = the last tap's, ACCU+2 = taps so far (all idle with no clock)
tap:    jbc     TAPEV,1$
        ret
1$:     jb      RUN,9$                  ; a running clock wins
2$:     mov     r1,0x15                 ; now in ms: 0x2A:0x15 (read until steady)
        mov     a,0x2A
        mov     r2,a
        mov     a,r1
        cjne    a,0x15,2$
        mov     r0,#ACCU                ; since the last tap
        clr     c
        mov     a,r1
        subb    a,@r0
        mov     b,a
        inc     r0
        mov     a,r2
        subb    a,@r0
        mov     @r0,0x02                ; last = now
        dec     r0
        mov     @r0,0x01
        cjne    a,#6,3$                 ; >= 1536 ms since the last tap: start a new run
3$:     jnc     4$
        mov     r0,#ACCU+2
        inc     @r0
        mov     r0,#LAST                ; total = now - first
        clr     c
        mov     a,r1
        subb    a,@r0
        mov     0x18,a
        inc     r0
        mov     a,r2
        subb    a,@r0
        mov     0x19,a
        mov     0x1A,#0
        ljmp    tap_set
4$:     ljmp    tap_first
9$:     ret

; ---- the monitor, in the free gap ------------------------------------------------------------------
        .org    0x6380
mon_check:                              ; A = ring byte 4, R5 = 4, 0x61 = command byte
        cjne    a,#0xF7,1$
        ljmp    0x1477                  ; a stock 5-byte frame: carry on as stock
1$:     mov     a,0x61
        cjne    a,#0x48,2$
        sjmp    mon_frame
2$:     ljmp    0x1435                  ; stock: drop and give up

mon_frame:
        mov     F7I,#5                  ; find the F7: ring index 5..15
3$:     mov     a,F7I
        lcall   RING_AT
        cjne    a,#0xF7,4$
        sjmp    5$
4$:     inc     F7I
        mov     a,F7I
        cjne    a,#16,3$
        mov     r5,#1                   ; no F7 in reach: drop the F0 as stock would
        ljmp    0x1435
5$:     mov     a,#0                    ; op = ring index 4
        acall   arg
        mov     OP,a
        cjne    a,#0x00,6$
        acall   consume
        ljmp    do_ping
6$:     cjne    a,#0x01,7$
        ljmp    do_peek
7$:     cjne    a,#0x02,8$
        ljmp    do_poke
8$:     cjne    a,#0x03,81$
        ljmp    do_call
81$:    cjne    a,#0x04,9$
        ljmp    do_stream
9$:     acall   consume
        ljmp    refuse

; A = argument index (0 = op) -> A = that byte of the frame
arg:    add     a,#4
        ljmp    RING_AT

; drop the whole frame (F0 .. F7) from the ring
consume:
        mov     a,F7I
        inc     a
        ljmp    RING_DROP

; read the address a0 a1 a2 at argument index A, A+1, A+2 into ADRL/ADRH
getaddr:
        mov     IDX,a
        acall   arg
        mov     ADRL,a
        mov     a,IDX
        inc     a
        acall   arg
        mov     HIB,a                   ; a1
        rrc     a                       ; bit 0 of a1 -> CY
        mov     a,ADRL
        mov     acc.7,c
        mov     ADRL,a
        mov     a,HIB
        clr     c
        rrc     a
        mov     ADRH,a                  ; a1 >> 1 (6 bits)
        mov     a,IDX
        add     a,#2
        acall   arg                     ; a2: bits 14-15
        rr      a
        rr      a
        anl     a,#0xC0
        orl     ADRH,a
        ret

; ---- sending --------------------------------------------------------------------------------------
tx:     push    0x00
        push    0x05
        push    b
        lcall   MIDI_TX
        pop     b
        pop     0x05
        pop     0x00
        ret

; F0 00 20 32 ch 07 08 (op|0x40)
txhead: mov     a,#0xF0
        acall   tx
        mov     a,0x56
        anl     a,#0x0F
        acall   tx
        mov     a,#0x07
        acall   tx
        mov     a,#0x08
        acall   tx
        mov     a,OP
        orl     a,#0x40
        ajmp    tx

txend:  mov     a,#0xF7
        ajmp    tx

; send ADRL/ADRH as a0 a1 a2
txaddr: mov     a,ADRL
        anl     a,#0x7F
        acall   tx
        mov     a,ADRL
        rlc     a                       ; CY = bit 7 of ADRL
        mov     a,ADRH
        rlc     a                       ; a1 = (ADRH << 1 | ADRL.7) & 0x7F
        anl     a,#0x7F
        acall   tx
        mov     a,ADRH
        rl      a
        rl      a
        anl     a,#0x03
        ajmp    tx

refuse: mov     a,OP
        mov     OP,#0x3F                ; header sends 0x3F | 0x40 = 0x7F
        push    acc
        acall   txhead
        pop     acc
        acall   tx
        ajmp    txend

; ---- 00 ping -------------------------------------------------------------------------------------
do_ping:
        acall   txhead
        mov     a,#0x02                 ; version 2.0: major, minor, build
        acall   tx
        mov     a,#0x00
        acall   tx
        mov     a,#0x00
        acall   tx
        mov     a,TL2                   ; flags: bit 0 = Timer2 counts (an 8032, not an 8031)
        nop
        nop
        xrl     a,TL2
        add     a,#0xFF                 ; CY = it moved
        clr     a
        rlc     a
        jnb     SYNC,1$                 ; bit 1 = sync on (page t)
        orl     a,#0x02
1$:     jnb     RUN,2$                  ; bit 2 = a MIDI clock is running
        orl     a,#0x04
2$:     acall   tx
        ajmp    txend

; ---- read one byte of SPACE at ADRH:ADRL -> A ---------------------------------------------------------
rdbyte: mov     a,SPACE
        cjne    a,#0,11$
        mov     r0,ADRL                 ; IRAM
        mov     a,@r0
        ret
11$:    cjne    a,#1,12$
        mov     dpl,ADRL                ; code
        mov     dph,ADRH
        clr     a
        movc    a,@a+dptr
        ret
12$:    cjne    a,#2,13$
        mov     dpl,ADRL                ; EEPROM
        mov     dph,ADRH
        push    0x05
        lcall   EE_RD
        pop     0x05
        ret
13$:    acall   dspword                 ; DSP: word = address >> 2
        push    0x02
        lcall   DSP_RD
        pop     0x02
        mov     a,ADRL
        anl     a,#0x03
        add     a,#0x60
        mov     r0,a
        mov     a,@r0
        ret

incaddr:
        inc     ADRL
        mov     a,ADRL
        jnz     14$
        inc     ADRH
14$:    ret

; ---- 01 peek -------------------------------------------------------------------------------------
do_peek:
        mov     a,#1
        acall   arg
        mov     SPACE,a
        mov     a,#2
        acall   getaddr
        mov     a,#5
        acall   arg
        mov     CNT,a
        acall   consume
        mov     a,SPACE
        clr     c
        subb    a,#4
        jnc     21$                     ; space > 3
        mov     a,CNT
        clr     c
        subb    a,#65
        jc      22$
21$:    ljmp    refuse
22$:    acall   txhead
        mov     a,SPACE
        acall   tx
        acall   txaddr
        mov     a,CNT
        acall   tx
        mov     IDX,CNT
        mov     a,IDX
        jz      24$
23$:    acall   rdbyte
        mov     SUM,a
        swap    a
        anl     a,#0x0F
        acall   tx
        mov     a,SUM
        anl     a,#0x0F
        acall   tx
        acall   incaddr
        djnz    IDX,23$
24$:    ajmp    txend

; ---- 02 poke -------------------------------------------------------------------------------------
do_poke:
        mov     a,#1
        acall   arg
        mov     SPACE,a
        mov     a,#2
        acall   getaddr
        mov     a,#5
        acall   arg
        mov     HIB,a
        mov     a,F7I                   ; data count = F7 index - 10
        clr     c
        subb    a,#10
        mov     CNT,a
        jz      31$
        clr     c
        subb    a,#5
        jnc     31$                     ; more than 4
        mov     a,SPACE
        jz      33$
        clr     c
        subb    a,#4
        jnc     31$                     ; no such space
        mov     a,SPACE
        cjne    a,#1,32$
31$:    acall   consume
        ljmp    refuse
32$:    cjne    a,#3,33$
        mov     a,CNT                   ; DSP: one whole word
        cjne    a,#4,31$
        mov     a,ADRL
        anl     a,#0x03
        jnz     31$
; copy the data bytes (with their high bits) to 0x60.. (the DSP word buffer, also fine as a staging area)
33$:    mov     IDX,#0
34$:    mov     a,IDX
        add     a,#6
        acall   arg
        mov     SUM,a                   ; 7 bits
        mov     a,HIB
        rrc     a
        mov     HIB,a
        mov     a,SUM
        mov     acc.7,c
        mov     SUM,a
        mov     a,IDX
        add     a,#0x60
        mov     r0,a
        mov     @r0,SUM
        inc     IDX
        mov     a,IDX
        cjne    a,CNT,34$
        acall   consume
; write
        mov     a,SPACE
        cjne    a,#3,41$
        acall   dspword                 ; B = word index
        lcall   DSP_WR
        sjmp    50$
41$:    push    ADRL
        push    ADRH
        mov     IDX,#0
42$:    mov     a,IDX
        add     a,#0x60
        mov     r0,a
        mov     a,@r0
        push    acc
        mov     a,SPACE
        jnz     43$
        pop     acc                     ; IRAM
        mov     r0,ADRL
        mov     @r0,a
        sjmp    44$
43$:    pop     acc                     ; EEPROM
        mov     dpl,ADRL
        mov     dph,ADRH
        push    0x05
        lcall   EE_WR
        pop     0x05
44$:    acall   incaddr
        inc     IDX
        mov     a,IDX
        cjne    a,CNT,42$
        pop     ADRH
        pop     ADRL
; read back and reply with the 7-bit sum
50$:    acall   txhead
        mov     a,SPACE
        acall   tx
        acall   txaddr
        push    ADRL
        push    ADRH
        mov     SUM,#0
        mov     IDX,CNT
51$:    acall   rdbyte
        add     a,SUM
        mov     SUM,a
        acall   incaddr
        djnz    IDX,51$
        pop     ADRH
        pop     ADRL
        mov     a,SUM
        anl     a,#0x7F
        acall   tx
        ajmp    txend

; B = DSP word index for ADRH:ADRL
dspword:
        mov     a,ADRL
        rr      a
        rr      a
        anl     a,#0x3F
        mov     b,a
        mov     a,ADRH
        rr      a
        rr      a
        anl     a,#0xC0
        orl     a,b
        mov     b,a
        ret

; ---- 03 call -------------------------------------------------------------------------------------
do_call:
        mov     a,#1
        acall   getaddr
        mov     a,#4
        acall   arg
        mov     HIB,a
        mov     a,#5
        acall   arg
        mov     SUM,a                   ; A argument
        mov     a,HIB
        rrc     a
        mov     a,SUM
        mov     acc.7,c
        mov     SUM,a
        mov     a,#6
        acall   arg
        mov     IDX,a                   ; B argument
        mov     a,HIB
        rr      a
        rrc     a
        mov     a,IDX
        mov     acc.7,c
        mov     IDX,a
        acall   consume
        mov     a,#<61$                 ; return address
        push    acc
        mov     a,#>61$
        push    acc
        push    ADRL                    ; target
        push    ADRH
        mov     a,SUM
        mov     b,IDX
        ret                             ; "call" the target; it returns to 61$
61$:    mov     SUM,a
        mov     IDX,b
        mov     OP,#0x03
        acall   txhead
        mov     a,IDX
        rlc     a                       ; CY = B.7
        clr     a
        mov     acc.1,c
        mov     HIB,a
        mov     a,SUM
        rlc     a                       ; CY = A.7
        mov     a,HIB
        mov     acc.0,c
        acall   tx
        mov     a,SUM
        anl     a,#0x7F
        acall   tx
        mov     a,IDX
        anl     a,#0x7F
        acall   tx
        ajmp    txend

; ---- H2 body: A = the scan's raw reading (active low) -> A = key code, stock JZ semantics kept ------
vk_hook:
        cpl     a
        orl     a,VKEY
        cjne    a,#0x1C,2$              ; EDIT A + EDIT B: the tempo view, not a key for stock
        clr     TAPDN
3$:     setb    TVIEW
        clr     a
        sjmp    1$
2$:     cjne    a,#0x1E,4$              ; ... + EQ LO: a tap (once per press)
        jb      TAPDN,3$
        setb    TAPDN
        setb    TAPEV
        sjmp    3$
4$:     clr     TVIEW
        jz      1$
        ret                             ; a key: carry on at 0x18DA
1$:     dec     sp                      ; no key: leave the LCALL and go where stock's JZ went
        dec     sp
        ljmp    0x18E0


; =====================================================================================================
; Part 2 code (long calls only: this code crosses the 0x6800 page boundary)
; ---- init (reset) ----------------------------------------------------------------------------------
fw_init:
        lcall   0x19A7                  ; the stock UART init we replaced
        mov     T2CON,#0x04             ; Timer2: TR2, auto-reload from RCAP2 = 0: free-running, 1 us
        mov     r0,#LAST
1$:     mov     @r0,#0
        inc     r0
        cjne    r0,#0,1$
        mov     dptr,#EE_T
        lcall   EE_RD                   ; page t 0-3; anything else = 0 (our unit's never-written bytes read 0x66)
        cjne    a,#4,5$
5$:     jc      6$
        clr     a
6$:     mov     r0,#TVAL
        mov     @r0,a
        lcall   t_bits
        mov     dptr,#EE_T+1
        lcall   EE_RD
        mov     r1,a
        mov     dptr,#EE_T+2
        lcall   EE_RD                   ; A = hi, R1 = lo
        mov     r0,#APP
        mov     @r0,0x01
        inc     r0
        mov     @r0,a
        add     a,#256-0x1D             ; valid if 0x1D00 <= APP < 0xB800 (about 40-250 BPM)
        jnc     3$
        add     a,#0x1D-0xB8
        jnc     4$
3$:     mov     @r0,#0x3D               ; never saved, or nonsense: 15625 = 120 BPM
        dec     r0
        mov     @r0,#0x09
4$:     ret

; ---- UART ISR: real-time bytes (A = F8..FF; the stock exit at 0x1A02 restores A) --------------------
rt_hook:
        jb      acc.3,1$
        ljmp    0x1A0C                  ; F0-F7: stock
1$:     push    psw
        push    b
        mov     psw,#0
        push    0x00
        cjne    a,#0xF8,19$
        sjmp    2$
19$:    ljmp    20$
2$:     setb    TSEEN
        mov     a,TH2                   ; a consistent Timer2 read
        mov     b,TL2
        cjne    a,TH2,2$
        mov     r0,#LAST
        jb      RUN,3$
        mov     @r0,b                   ; first tick after a stop: start measuring
        inc     r0
        mov     @r0,a
        mov     TCOUNT,#0
        mov     r0,#ACCU
        mov     @r0,#0
        inc     r0
        mov     @r0,#0
        inc     r0
        mov     @r0,#0
        setb    RUN
        sjmp    29$
3$:     push    acc                     ; new hi
        mov     a,b
        clr     c
        subb    a,@r0                   ; delta lo
        mov     @r0,b
        mov     b,a
        inc     r0
        pop     acc
        push    acc
        subb    a,@r0                   ; delta hi
        xch     a,@r0
        pop     acc
        xch     a,@r0                   ; LAST = now; A:B = delta
        push    acc
        mov     r0,#ACCU
        mov     a,@r0
        add     a,b
        mov     @r0,a
        inc     r0
        pop     acc
        addc    a,@r0
        mov     @r0,a
        inc     r0
        mov     a,@r0
        addc    a,#0
        mov     @r0,a
        inc     TCOUNT
        mov     a,TCOUNT
        cjne    a,#24,29$
        mov     TCOUNT,#0               ; a beat: ACCU >> 5 = 32 us units
        mov     b,#5
4$:     mov     r0,#ACCU+2
        clr     c
        mov     a,@r0
        rrc     a
        mov     @r0,a
        dec     r0
        mov     a,@r0
        rrc     a
        mov     @r0,a
        dec     r0
        mov     a,@r0
        rrc     a
        mov     @r0,a
        djnz    b,4$
        mov     r0,#ACCU+2
        mov     a,@r0
        mov     @r0,#0
        jnz     5$                      ; slower than 40 BPM: ignore
        dec     r0
        mov     a,@r0
        mov     r0,#MEAS+1
        mov     @r0,a
        mov     r0,#ACCU
        mov     a,@r0
        mov     r0,#MEAS
        mov     @r0,a
        setb    TNEW
5$:     mov     r0,#ACCU
        mov     @r0,#0
        inc     r0
        mov     @r0,#0
        sjmp    29$
20$:    cjne    a,#0xFA,21$             ; Start, Continue, Stop: measure afresh from the next tick
        sjmp    22$
21$:    cjne    a,#0xFB,23$
        sjmp    22$
23$:    cjne    a,#0xFC,29$
22$:    clr     RUN
29$:    pop     0x00
        pop     b
        pop     psw
        ljmp    0x1A02

; ---- main loop poll (then the stock MIDI dispatch) -------------------------------------------------
fw_poll:
        jnb     TSEEN,1$                ; clock running or stopped?
        clr     TSEEN
        mov     STAMP,0x2A
        sjmp    2$
1$:     jnb     RUN,2$
        mov     a,0x2A
        clr     c
        subb    a,STAMP
        add     a,#256-2                ; no tick for 512-768 ms: stopped
        jnc     2$
        clr     RUN
2$:     jbc     TNEW,3$
        sjmp    10$
3$:     clr     EA                      ; take MEAS
        mov     r0,#MEAS
        mov     0x18,@r0
        inc     r0
        mov     0x19,@r0
        setb    EA
        mov     r0,#APP                 ; |MEAS - APP| > APP / 512 ?
        mov     a,0x18
        clr     c
        subb    a,@r0
        mov     0x1A,a
        inc     r0
        mov     a,0x19
        subb    a,@r0
        mov     0x1B,a
        jnc     4$
        clr     a                       ; negate
        clr     c
        subb    a,0x1A
        mov     0x1A,a
        clr     a
        subb    a,0x1B
        mov     0x1B,a
4$:     mov     a,0x1B                  ; diff hi must be 0 and diff lo <= APP hi / 2
        jnz     5$
        mov     a,@r0
        clr     c
        rrc     a
        clr     c
        subb    a,0x1A
        jnc     10$
5$:     mov     r0,#APP
        mov     @r0,0x18
        inc     r0
        mov     @r0,0x19
        setb    TDIRTY
        jnb     SYNC,10$
        lcall   retime
10$:    jnb     TDIRTY,12$              ; save the tempo 5 s after the clock stops
        jb      RUN,12$
        mov     a,0x2A
        clr     c
        subb    a,STAMP
        add     a,#256-20
        jnc     12$
        clr     TDIRTY
        mov     r0,#APP
        mov     a,@r0
        mov     dptr,#EE_T+1
        lcall   EE_WR
        mov     r0,#APP+1
        mov     a,@r0
        mov     dptr,#EE_T+2
        lcall   EE_WR
12$:    lcall   tap
        lcall   tview
        lcall   stream
        ljmp    0x1185

; ---- rewrite the current effect's delay time(s) ------------------------------------------------------
retime: lcall   rt_dly
        lcall   is_lfo                  ; an LFO effect: rerun its Variation handler (stock rate, then sync)
        jnc     9$
        mov     a,#1
        ljmp    pd_hook
9$:     ret
rt_dly: mov     a,0x5E
        cjne    a,#10,1$
        sjmp    2$
1$:     cjne    a,#11,3$
2$:     lcall   0x4AEC
        ljmp    0x4AFB
3$:     cjne    a,#20,4$
        ljmp    0x4983
4$:     cjne    a,#21,5$
        ljmp    0x55A5
5$:     cjne    a,#28,6$
        ljmp    0x5406
6$:     cjne    a,#29,7$
        ljmp    0x5406
7$:     add     a,#256-30
        jnc     8$
        ljmp    0x4B67                  ; 30..32
8$:     ret

; ---- note value (A = Edit A) -> samples in 0x18 (lo) 0x19 0x1A (hi): N = APP x 3 num / (2 den) ----------
note_n:
        lcall   clamp13
        rl      a
        mov     dptr,#NOTE_MD
        push    acc
        movc    a,@a+dptr
        mov     0x1D,a                  ; multiplier
        pop     acc
        inc     a
        movc    a,@a+dptr
        push    acc                     ; divisor
        mov     r0,#APP
        mov     0x18,@r0
        inc     r0
        mov     0x19,@r0
        mov     0x1A,#0
        lcall   mul24
        pop     acc
        lcall   div24
        ljmp    t_scale_n               ; half / double time

; 0x18..0x1A / A (1..255) -> 0x18..0x1A (uses 0x1B, 0x1C)
div24:  mov     0x1C,a                  ; (A = 1..255)
        mov     0x1B,#0                 ; remainder
        mov     b,#24
1$:     lcall   shl3                    ; 0x18..0x1B one bit left; CY = the remainder's 9th bit
        jc      3$
        clr     c
        subb    a,0x1C
        jc      2$
        sjmp    4$
3$:     clr     c
        subb    a,0x1C
4$:     mov     0x1B,a
        inc     0x18
2$:     djnz    b,1$
        ret

; shift 0x18..0x1B left one bit (CY out); A = new 0x1B
shl3:   clr     c
        mov     a,0x18
        rlc     a
        mov     0x18,a
        mov     a,0x19
        rlc     a
        mov     0x19,a
        mov     a,0x1A
        rlc     a
        mov     0x1A,a
        mov     a,0x1B
        rlc     a
        mov     0x1B,a
        ret

; 0x18..0x1A x 0x1D -> 0x18..0x1A (uses 0x1B, 0x1C)
mul24:  mov     a,0x18
        mov     b,0x1D
        mul     ab
        mov     0x18,a
        mov     0x1B,b
        mov     a,0x19
        mov     b,0x1D
        mul     ab
        add     a,0x1B
        mov     0x19,a
        clr     a
        addc    a,b
        mov     0x1C,a
        mov     a,0x1A
        mov     b,0x1D
        mul     ab
        add     a,0x1C
        mov     0x1A,a
        ret

; A = min(A, 13)
clamp13:
        cjne    a,#14,1$
1$:     jc      2$
        mov     a,#13
2$:     ret

; halve 0x18..0x1A until below 2^18 (A = 0) or below 2^15 (A = 1)
fit:    push    acc
        jz      2$
        mov     a,0x1A                  ; 15 bits
        jnz     3$
        mov     a,0x19
        jb      acc.7,3$
        sjmp    4$
2$:     mov     a,0x1A                  ; 18 bits
        anl     a,#0xFC
        jz      4$
3$:     clr     c
        mov     a,0x1A
        rrc     a
        mov     0x1A,a
        mov     a,0x19
        rrc     a
        mov     0x19,a
        mov     a,0x18
        rrc     a
        mov     0x18,a
        pop     acc
        sjmp    fit
4$:     pop     acc
        ret

; samples -> the DSP word buffer 0x60-0x63 (MSB first), B = address; then the stock writer
put_n:  mov     0x60,#0
        mov     0x61,0x1A
        mov     0x62,0x19
        mov     0x63,0x18
        ljmp    DSP_WR

; ---- S1: E10/E11 left (stock: MOV R0,#0xB6 / LCALL 0x4B4C, continue at 0x4B23) ------------------------
s_dl_l: jb      SYNC,1$
        mov     r0,#0xB6
        lcall   0x4B4C
        ljmp    0x4B23
1$:     lcall   note_l
        mov     b,#0x4B
        sjmp    put_n

; N from the left Edit A, fitted to the D2 line
note_l: mov     r0,#0xB6
note_r0:
        mov     a,@r0
        lcall   note_n
        clr     a
        ljmp    fit

; ---- S2: E10/E11 right = left x RATIO[Variation 1..7; 8.. = x1] ---------------------------------------
s_dl_r: jb      SYNC,1$
        mov     r0,#0xBB
        lcall   0x4B4C
        ljmp    0x4B0F
1$:     mov     r0,#0xB6
        mov     a,@r0
        lcall   note_n
        mov     r0,#0xB5                ; Variation 1..32: 1-7, 8-14, 15-21, 22-28 the seven ratios; 29-32 x1
        mov     a,@r0
        dec     a
        cjne    a,#28,2$
2$:     jc      3$
        clr     a
3$:     mov     b,#7
        div     ab
        mov     a,b
        rl      a
        mov     dptr,#RATIO
        push    acc
        movc    a,@a+dptr
        mov     0x1D,a
        lcall   mul24
        pop     acc
        inc     a
        movc    a,@a+dptr
        lcall   div24
        clr     a
        lcall   fit
s_right:
        orl     0x1A,#0x04              ; the right line's offset in delay memory
        mov     b,#0x4C
        sjmp    put_n

; ---- S3: E30-E32 echo (stock: MOV R0,#0xBB / MOV A,@R0, continue at 0x4B79) ---------------------------
s_echo: mov     r0,#0xBB
        jb      SYNC,1$
        mov     a,@r0
        ljmp    0x4B79
1$:     lcall   note_r0
        sjmp    s_right

; ---- S4: E20 tremolo & delay, both sides (stock continues at 0x4968) -----------------------------------
s_trdl: mov     r0,#0xBB
        jb      SYNC,1$
        mov     a,@r0
        ljmp    0x4968
1$:     lcall   note_r0
        mov     b,#0x4B
        lcall   put_n
        orl     0x61,#0x04
        mov     b,#0x4C
        ljmp    DSP_WR

; ---- S5: E21/E28/E29, the D4 line: c7B = samples << 16, below 32768 (stock continues at 0x5409) -------
s_d4:   mov     r0,#0xB6
        jb      SYNC,1$
        mov     a,@r0
        ljmp    0x5409
1$:     mov     a,@r0
        lcall   note_n
        mov     a,#1
        lcall   fit
        mov     0x60,0x19
        mov     0x61,0x18
        mov     0x62,#0
        mov     0x63,#0
        mov     b,#0x7B
        ljmp    DSP_WR

; ---- H6: the formatter. Synced Edit A shows a note value; E10/E11 Edit A R shows "--" ------------------
fmt_hook:
        jnb     TSHOWN,0$               ; the tempo view owns the display while it is up
        ret
0$:     jnb     SYNC,9$
        push    acc
        mov     a,0x34                  ; which byte is being shown
        cjne    a,#0xB5,11$
        lcall   is_lfo                  ; Variation of a synced LFO: its cycle
        jnc     8$
        pop     acc
        lcall   lfo_idx
        sjmp    51$
11$:    mov     dptr,#MASK_L
        cjne    a,#0xB6,1$
        sjmp    2$
1$:     cjne    a,#0xBB,8$
        mov     dptr,#MASK_R
2$:     lcall   emask
        jc      5$
        mov     a,dpl                   ; right side: the "--" set follows
        cjne    a,#<MASK_R,8$
        mov     dptr,#MASK_D
        lcall   emask
        jnc     8$
        pop     acc
        mov     0x44,#0xFF
        mov     0x45,#0xBF              ; "-"
        mov     0x46,#0xBF
        ret
5$:     pop     acc                     ; A = value
        lcall   clamp13
51$:    mov     b,#3
        mul     ab
        mov     dptr,#NOTE_SEG
        mov     r0,#0x44
6$:     push    acc
        movc    a,@a+dptr
        mov     @r0,a
        pop     acc
        inc     a
        inc     r0
        cjne    r0,#0x47,6$
        ret
8$:     pop     acc
9$:     jb      0x65,10$
        ljmp    0x1D33
10$:    ljmp    0x1D84

; CY = bit (effect - 1) of the 4-byte mask at DPTR
emask:  mov     a,0x5E
        dec     a
        push    acc
        rr      a
        rr      a
        rr      a
        anl     a,#0x03
        movc    a,@a+dptr
        xch     a,b
        pop     acc
        anl     a,#0x07
        inc     a
        xch     a,b
1$:     rrc     a
        djnz    b,1$
        ret

; ---- the MIDI menu: page pointer from the page index, save on exit ------------------------------------
menu_ptr:
        mov     a,0x3D
        cjne    a,#5,1$
        mov     0x34,#TVAL
        ljmp    0x08F4
1$:     jc      2$
        mov     0x34,#0x5D              ; page d
        ljmp    0x08F4
2$:     add     a,#0x58
        mov     0x34,a
        ljmp    0x08F4

menu_save:
        lcall   0x2FAA                  ; stock: the four MIDI bytes
        mov     r0,#TVAL
        mov     a,@r0
        mov     dptr,#EE_T
        lcall   EE_WR
        lcall   t_bits
        ljmp    retime

; ---- the tempo view (EDIT A + EDIT B held) ------------------------------------------------------------
tview:  jnb     TVIEW,5$
        setb    TSHOWN
1$:     ; BPM = (1,875,000 + APP/2) / APP, by repeated subtraction of APP from a 24-bit dividend
        mov     r0,#APP+1
        mov     a,@r0
        clr     c
        rrc     a
        mov     0x1D,a
        dec     r0
        mov     a,@r0
        rrc     a
        add     a,#0x38
        mov     0x18,a
        mov     a,0x1D
        addc    a,#0x9C
        mov     0x19,a
        clr     a
        addc    a,#0x1C
        mov     0x1A,a
        mov     b,#0                    ; quotient
2$:     mov     r0,#APP
        mov     a,0x18
        clr     c
        subb    a,@r0
        mov     0x18,a
        inc     r0
        mov     a,0x19
        subb    a,@r0
        mov     0x19,a
        mov     a,0x1A
        subb    a,#0
        mov     0x1A,a
        jc      3$
        inc     b
        sjmp    2$
3$:     mov     a,b
        mov     b,#100
        div     ab
        clr     psw.1
        lcall   0x1CE1                  ; hundreds on the half digit
        mov     0x44,a
        mov     a,b
        mov     b,#10
        div     ab
        lcall   0x1CE8
        mov     0x45,a
        mov     a,b
        lcall   0x1CE8
        mov     0x46,a
        ret
5$:     clr     TSHOWN                  ; released: stock redraws on its next pass
        ret


; ---- F3: the meter stream ------------------------------------------------------------------------------
; 04 rate: 0 off, 1 every 32 ms, 2 every 64 ms, 3 every 128 ms; replies 44 rate. Off at power-on.
do_stream:
        mov     a,#1
        lcall   arg
        mov     IDX,a
        lcall   consume
        mov     a,IDX
        cjne    a,#4,1$
1$:     jc      2$
        ljmp    refuse
2$:     mov     dptr,#RATE_BIT
        movc    a,@a+dptr
        mov     r0,#SRATE
        mov     @r0,a
        lcall   txhead
        mov     a,IDX
        lcall   tx
        ljmp    txend
RATE_BIT:
        .db     0x00,0x10,0x20,0x40

; main loop: the stock 44 reply (the two meter words) once a period, in the half where the rate bit is 0
stream: mov     r0,#SRATE
        mov     a,@r0
        jz      9$
        anl     a,0x15
        jz      1$
        clr     SSENT
        ret
1$:     jb      SSENT,9$
        setb    SSENT
        ljmp    0x14EB                  ; stock: read c(FB), c(FA); send F0 00 20 32 dev 07 04 ... F7
9$:     ret

        .org    0x6B1C                  ; (for the size check: the gap ends here)

```

## The patcher

Self-contained Python 3 (standard library only). It is the same code as jtx-remote's
`jtxremote/firmware/dsp1000p_20.py`, plus a command line.

```python
#!/usr/bin/env python3
"""DSP1000P firmware 2.0: build it from the reader's own stock Behringer DSP1000P (Virtualizer Pro) REV 1.0a EPROM.

Firmware 2.0 is the stock REV 1.0a program plus our own additions: a SysEx monitor (peek / poke / call over IRAM,
code, the EEPROM and the DSP's coefficients), a meter stream, tempo sync of every delay to MIDI clock (with half /
double time and a tempo view), synced LFO rates, a beat light, freeze on CC 64, tempo by CC 31 and tap tempo. The
power-on version display (EFFECT held) shows "2.0". Write-up:
this page.

This module holds only our bytes: the runs below are new code in space the stock program leaves zero, and the
3-byte jumps at the hook sites. It needs your own read of the REV 1.0a EPROM, refuses anything else, and checks its
own result. No Behringer code is distributed here.

The board crosses EPROM data lines D3 and D4, so the chip holds every byte with bits 3 and 4 exchanged. A read
straight off the chip is "scrambled"; the CPU sees the "plain" image. ``build_image` takes either, a 32 KB 27C256
read or a 64 KB read whose halves are the same, and returns the image to burn (scrambled), 32 KB, or 64 KB with
2.0 in both halves (`double=True`) for a 27C512 in the 28-pin socket.
"""

import hashlib

SIZE = 0x8000
STOCK_PLAIN_SHA256 = "5d110c465c5845a90e4f76900cb6d9c8007db6078e375a9329470c9910058715"   # REV 1.0a, as the CPU sees it
RESULT_PLAIN_SHA256 = "28dda6fbf209d2cd16392409f06465fef5da7ec37444e2f76fe5417ce62398af"  # 2.0, as the CPU sees it
RESULT_CHIP_SHA256 = "72092c412d0f3baffbb4bd97eb8f52d016fdb8949e5b44658932554ad8a95e38"   # 2.0, as burned (32 KB)

# (plain address, new bytes). Every byte these runs cover that is not one of our own is 0x00 in stock; build_image
# checks that the stock bytes are the ones expected before it writes (hook sites by the stock image's hash).
PATCH = [
    (0x08F5, "676f"),
    (0x1234, "126c43"),
    (0x1473, "02638000"),
    (0x159F, "06"),
    (0x17B5, "6bcd"),
    (0x17F3, "07"),
    (0x17F9, "06"),
    (0x180C, "026a2c0000"),
    (0x181B, "026a2c0000"),
    (0x1824, "6a46"),
    (0x1837, "6a46"),
    (0x18AB, "12739b"),
    (0x18D7, "126655"),
    (0x1996, "667a"),
    (0x1A09, "0266bb"),
    (0x1D30, "0269a8"),
    (0x1DF3, "24"),
    (0x1F2D, "24"),
    (0x1F36, "de"),
    (0x1F5B, "0a"),
    (0x1F64, "f8"),
    (0x2196, "6b40"),
    (0x222F, "6b46"),
    (0x25BF, "6b4c"),
    (0x273E, "6b52"),
    (0x2842, "126b3a0000"),
    (0x32F1, "0272e6"),
    (0x3301, "0272f4"),
    (0x4965, "026969"),
    (0x4B0A, "02691b"),
    (0x4B1E, "0268fe"),
    (0x4B76, "02695b"),
    (0x5406, "026984"),
    (0x6380, ("b4f703021477e561b448028003021435756c05e56c121b24b4f702800c056ce56cb410ef7d01021435740071d4f564b4"
              "000571d9026459b401030264c0b4020302650cb403030265efb40403026ab671d902644a2404021b24e56c04021b2df5"
              "6971d4f566e5690471d4f56b13e56692e7f566e56bc313f567e569240271d4030354c0426722c000c005c0f0121b38d0"
              "f0d005d0002274f09106e556540f91067407910674089106e5644440810674f78106e566547f9106e56633e56733547f"
              "9106e567232354038106e56475643fc0e09116d0e09106812e9116740291067400910674009106e5cc000065cc24ffe4"
              "33301002440230000244049106812ee565b40004a866e622b40109856682856783e49322b4020e856682856783c00512"
              "2de4d00522b1dcc002121e9fd002e56654032460f8e6220566e5667002056722740171d4f565740271df740571d4f568"
              "71d9e565c394045007e568c39441400302644a9116e56591069132e5689106856869e5696014917ff56ac4540f9106e5"
              "6a540f910691b7d569ec812e740171d4f565740271df740571d4f56be56cc3940af5686013c39405500ee565601dc394"
              "045005e565b4010571d902644ab4030be568b404f3e566540370ed756900e569240671d4f56ae56b13f56be56a92e7f5"
              "6ae5692460f8a66a0569e569b568df71d9e565b40307b1dc1262d78036c066c067756900e5692460f8e6c0e0e5657007"
              "d0e0a866f6800fd0e0856682856783c005122dc9d00591b70569e569b568d5d067d0669116e56591069132c066c06775"
              "6a00856869917f256af56a91b7d569f5d067d066e56a547f9106812ee5660303543ff5f0e567030354c045f0f5f02274"
              "0171df740471d4f56b740571d4f56ae56b13e56a92e7f56a740671d4f569e56b0313e56992e7f56971d9742cc0e07466"
              "c0e0c066c067e56a8569f022f56a85f0697564039116e56933e492e1f56be56a33e56b92e09106e56a547f9106e56954"
              "7f9106812ef44529b41c07c213d206e48011b41e092013f5d213d21480efc206600122158115810218e01219a775c804"
              "78f6760008b800fa9003ec122de4b404004001e478f5f612707f9003ed122de4f99003ee122de478f8a60108f624e350"
              "0424655005763d1876092220e303021a0cc0d0c0f075d000c000b4f8028003026757d202e5cd85ccf0b5cdf678f62000"
              "15a6f008f675210078fa7600087600087600d2008070c0e0e5f0c396a6f0f5f008d0e0c0e096c6d0e0c6c0e078fae625"
              "f0f608d0e036f608e63400f60521e521b4184375210075f00578fcc3e613f618e613f618e613f6d5f0ef78fce6760070"
              "0d18e678fef678fae678fdf6d20178fa7600087600800fb4fa028008b4fb028003b4fc02c200d000d0f0d0d0021a0230"
              "0207c202852a23800e30000be52ac3952324fe5002c2001001028041c2af78fd8618088619d2af78f8e518c396f51a08"
              "e51996f51b500be4c3951af51ae4951bf51be51b7008e6c313c3951a500f78f8a61808a619d2073010031267fc300720"
              "20001de52ac3952324ec5014c20778f8e69003ed122dc978f9e69003ee122dc9127994126a58126ae002118512680a12"
              "7300500574010272f422e55eb40a028003b40b06124aec024afbb41403024983b415030255a5b41c03025406b41d0302"
              "540624e25003024b67221268bb23906b9fc0e093f51dd0e00493c0e078f88618088619751a00126896d0e01268610270"
              "97f51c751b0075f0181268804007c3951c40098003c3951cf51b0518d5f0ea22c3e51833f518e51933f519e51a33f51a"
              "e51b33f51b22e518851df0a4f51885f01be519851df0a4251bf519e435f0f51ce51a851df0a4251cf51a22b40e004002"
              "740d22c0e0600be51a700de51920e708801ae51a54fc6014c3e51a13f51ae51913f519e51813f518d0e080d7d0e02275"
              "6000851a618519628518630262d720100878b6124b4c024b2312691175f04b80de78b6e612683ae40268c320100878bb"
              "124b4c024b0f78b6e612683a78b5e614b41c004001e475f00784e5f023906bbfc0e093f51d126896d0e00493126861e4"
              "1268c3431a0475f04c809478bb201004e6024b7912691380ea78bb201004e602496812691375f04b1268ef43610475f0"
              "4c0262d778b6201004e6025409e612683a74011268c385196085186175620075630075f07b0262d73003012230105bc0"
              "e0e534b4b50c127300504dd0e01273068031906bdbb4b6028006b4bb3b906bdf126a134019e582b4df2e906be3126a13"
              "5026d0e07544ff7545bf7546bf22d0e01268bb75f003a4906b6f7844c0e093f6d0e00408b847f522d0e0206503021d33"
              "021d84e55e14c0e0030303540393c5f0d0e0540704c5f013d5f0fc22e53db405067534f50208f4400675345d0208f424"
              "58f5340208f4122faa78f5e69003ec122dc912707f0267fc300658d20378f9e6c313f51d18e6132438f518e51d349cf5"
              "19e4341cf51a75f00078f8e518c396f51808e51996f519e51a9400f51a400405f080e6e5f075f06484c2d1121ce1f544"
              "e5f075f00a84121ce8f545e5f0121ce8f54622c2032274011263d4f5691263d9e569b40400400302644a906adc9378ff"
              "f6126416e56912640602642e0010204078ffe6600f55156003c20522200505d2050214eb22")),
    (0x6B3A, ("7d0d743580167df8740a80107de27420800a7dac745680047de17421c0e078207466f27810121e33ddfbd0e0fd121e24"
              "ddfb021e1efff982ff8087fff902ffff80ff9987ffff00ffff99ffa487ffff19ffffa4ffff24fffff9ffff79ffa483ff"
              "9983ff808303080306091003040606090803020c060904060209020c0212021802300260020101030402030102040303"
              "02020111a702a304c6048c0292048703a100031018000008e00003")),
    (0x6BE9, "cece"),
    (0x6C43, ("b40b004019b40b05126c628010b42c0de51920e605126d888003126c88c322200022e519243c75183875199c751a1c12"
              "686178f8a61808a619d207852a233010030267fc22200453e55e1270b94049b41e00503675f004b40a02800bb4140280"
              "06b40b3775f005d204c0f075f001126cdf75f002126cdfd0f0c0f0126cebd0f0c3740c95f0f5f0026cebd20475f00212"
              "6cdf75f008026ceb0270ca22e4f560f561f562f5630262d775607f74fff561f562f5630262d7")),
    (0x6D88, "10040122e55e1270b950030272e6126197e55eb40a06124c61024c57b40b06124c43024c39b41403024905024c57"),
    (0x707F, ("78f5e6c210c211c212600cd210b40202d211b40302d2122220110b20120b2220110720120122026880c3e51a13f51ae5"
              "1913f519e51813f51822b415028008b41c028003b41d02d322c322d20475f088126cdf75f089126cdf75f087026ceb")),
    (0x72E6, ("c2041272ee027311e55e140232f41272fa02731114c333023304906be7026a13b4110040027410f42411223010401273"
              "00503b78b5e612730623c0e0127355d0e0c0e004906b9f93f51d126896d0e0906b9f9312686112709ee55e75f00eb415"
              "004008b41e00500375f0590268ef2274fff518f519f51af51be4f51cf51d78f8861e08861f75f020126880e51c33f51c"
              "e51d33f51d400be51cc3951ee51d951f400fe51cc3951ef51ce51d951ff51d0518d5f0d422b9460f30000cc0e0e52124"
              "fdd0e040026480204007158115810218b922751dfb12689678fce630e503027cdc232323126861e51924e3501278f8a6"
              "1808a619d207852a233010030267fc22")),
    (0x7994, ("10140122200035a915e52afae9b515f778fac3e996f5f008ea96a60218a601b40600501578fc0678f6c3e996f51808ea"
              "96f519751a000273b8027cdc22")),
    (0x7CDC, "78f6a60108a60278fc760022"),
]


class FirmwareError(ValueError):
    pass


def swap_d3_d4(data: bytes) -> bytes:
    """Exchange bits 3 and 4 of every byte (the board's crossed data lines); its own inverse."""
    t = bytes((b & 0xE7) | ((b & 0x08) << 1) | ((b & 0x10) >> 1) for b in range(256))
    return bytes(data).translate(t)


def _plain_stock(stock: bytes) -> bytes:
    if len(stock) == 2 * SIZE:
        if stock[:SIZE] != stock[SIZE:]:
            raise FirmwareError("a 64 KB read whose halves differ: read the 27C256 as a 27C256 (32 KB)")
        stock = stock[:SIZE]
    if len(stock) != SIZE:
        raise FirmwareError(f"expected a 32 KB (or doubled 64 KB) EPROM read, got {len(stock)} bytes")
    for img in (swap_d3_d4(stock), stock):        # straight off the chip, or already unscrambled
        if hashlib.sha256(img).hexdigest() == STOCK_PLAIN_SHA256:
            return img
    raise FirmwareError("this is not the stock DSP1000P REV 1.0a EPROM (its SHA-256 differs either way)")


def build_plain(stock: bytes) -> bytes:
    """The 2.0 image as the CPU sees it (32 KB), for a stock read in any of the forms `build_image` takes."""
    img = bytearray(_plain_stock(stock))
    for addr, new in PATCH:
        b = bytes.fromhex(new)
        img[addr:addr + len(b)] = b
    if hashlib.sha256(img).hexdigest() != RESULT_PLAIN_SHA256:
        raise FirmwareError("internal error: the result is not the expected 2.0 image")
    return bytes(img)


def build_image(stock: bytes, double: bool = False) -> bytes:
    """The image to burn: 2.0 with D3/D4 exchanged, 32 KB (27C256) or, with `double`, 64 KB (27C512, both halves)."""
    chip = swap_d3_d4(build_plain(stock))
    assert hashlib.sha256(chip).hexdigest() == RESULT_CHIP_SHA256
    return chip * 2 if double else chip


def build_file(stock_path: str, out_path: str, double: bool = False) -> int:
    """Read a stock EPROM read, write the image to burn, return its length."""
    with open(stock_path, "rb") as f:
        img = build_image(f.read(), double)
    with open(out_path, "wb") as f:
        f.write(img)
    return len(img)


FLASH_HELP = """\
Burning DSP1000P firmware 2.0 (reversible: keep the original EPROM, it is your way back):
  1. Read your stock chip (the 27C256 under the label, in a 28-pin socket) and keep the read and the chip.
  2. Build: `jtx-remote dsp1000p flash STOCK.bin OUT.bin` (32 KB, for a 27C256) or with `--27c512` (64 KB, 2.0 in
     both halves, so pin 1 = A15 can sit at either level). The image is already D3/D4-exchanged for this board.
  3. Burn a blank (or erased) 27C256 / 27C512, read it back and compare with OUT.bin byte for byte.
  4. Power off, unplug, fit the new chip (notch to the same side), power on holding EFFECT: the display shows 2.0.
  5. Check over MIDI: `jtx-remote --port NAME dsp1000p ping` (MIDI channel set to a number, not "-": channel "-"
     silences all SysEx).
To revert, fit the original chip. The unit's presets and settings live in its EEPROM and are untouched; 2.0 keeps
its own settings in three EEPROM bytes the stock program does not use (0x3EC-0x3EE)."""


if __name__ == "__main__":
    import sys
    args = [a for a in sys.argv[1:] if a != "--27c512"]
    if len(args) != 2:
        sys.exit("usage: dsp1000p-2.0-patch.py STOCK.bin OUT.bin [--27c512]")
    n = build_file(args[0], args[1], double="--27c512" in sys.argv)
    print(f"{args[1]}: {n} bytes")
```
