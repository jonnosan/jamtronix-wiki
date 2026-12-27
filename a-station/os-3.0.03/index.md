# A-Station OS 3.0.03: an unofficial OS with a SysEx monitor

**3.0.03 is not a Novation release.** It is Novation's OS **2.1.02** (the last official build) with a SysEx
**monitor** added, and its version set to **3.0.03** (version bytes `18 03`), so the boot display and every SysEx
the unit sends show which build is running. The monitor reads and writes memory, runs code, starts and stops the
demo song, injects panel keys and reads the display, and the demo player gains a few features: some channels sent
out of MIDI OUT, a loop, clock out and following incoming clock. Everything else is byte-for-byte stock 2.1.02.

A stock A-Station has **no way to read its own flash over MIDI**: its dumps cover the current sound, the user
banks and the globals ([midi-documented.md](https://wiki.jamtronix.com/a-station/midi-documented/index.md)). With the monitor the whole 256 KB flash can be read,
including the factory sound banks and the demo song, and the demo song can be **replaced with your own** without an
OS update ([file-formats.md](https://wiki.jamtronix.com/a-station/file-formats/index.md), the demo song).

Like our [SR-18 V2.07](https://wiki.jamtronix.com/sr18/firmware-v2.07/index.md) and [EOS 4.63](https://wiki.jamtronix.com/e6400/eos-4.63/index.md), this build is meant to be
distributed as a **patch you apply to your own copy of Novation's `astat2102.syx`, never as an image**. The published
patcher is for the later build **3.0.05**, which has everything on this page and more
([3.0.04 and 3.0.05](#3004-and-3005-dsp-programs-of-your-own)).

> **Flashing an OS can leave the unit on its factory OS.** The A-Station is unusually safe: the flash writer never
> touches the factory image, and DEMO held at power-on restores it ([boot-and-firmware.md](https://wiki.jamtronix.com/a-station/boot-and-firmware/index.md),
> F7 and K2). Resending Novation's `astat2102.syx` goes back to 2.1.02. Poke writes any RAM and call runs any code,
> so both can crash a running unit until it is switched off.

## Status

Built off line, emulated (Ghidra's p-code emulator running the built image, MIDI bytes handed to the stock parser
one at a time: 309 cases), reviewed three times, then flashed on one unit and tested there on **24 Dec 2026**.
Every row tagged *measured* was confirmed on that unit. 3.0.01 (the monitor alone) and 3.0.02 (plus channel 10
out) came first, the same day; 3.0.03 has everything below.

## What it changes in 2.1.02

| ID | Change | Detail | Tag |
|---|---|---|---|
| C1 | Version | `18 03` at 0x138: the boot display shows `30`. A program dump carrying it is not converted on receipt (only ≤ `08 07` is) | code |
| C2 | Length | image `0xA800` → `0xFA40` (143 blocks, the most that keeps the stored sum off the page at 0x21FC00: [hardware.md](https://wiki.jamtronix.com/a-station/hardware/index.md), M5); block count 96 → 143 | code |
| C3 | Two SysEx hooks | 0x29A6 (the header's type test, `cmp.b #3 / bhi`) and 0x29E0 (the data dispatch's `cmp.b #3 / beq`) each become a `jmp` to the monitor, at 0xE800 in the RAM copy (about 3,700 bytes). Stock code uses RAM only up to about 0xB3EE, nothing clears RAM above it, and the image is copied to RAM at boot | code; measured 24 Dec 2026 (RAM use) |
| C4 | Demo player hooks | seven more instruction hooks (each a `jsr` that makes the stock call itself) and six handler pointers in RAM tables, for the player features below | code |

## Messages

`F0 00 20 29 01 40 <ch> 08 <op> a0 a1 a2 a3 n0 n1 [2n nibbles] F7`: type **08**, which a stock unit ignores (its
header test resets on any type 4–0x3F). The address is 7 bits a byte, least significant first; *n* likewise. *n0 n1*
are always sent (`00 00` when unused). The op runs when its last byte arrives, before the F7. A reply is
`... 08 <op | 0x40> ...`; a refusal `... 08 7F <op> <code>`, code 1 unknown op, 2 bad length, 3 address refused,
4 odd call address, 5 busy (the demo is playing, or a menu is open).

| ID | Op | Does | Reply | Tag |
|---|---|---|---|---|
| O0 | `00` ping | is the monitor there? | version (`18 03`) + `ASM1` | measured 24 Dec 2026 |
| O1 | `01` peek | read 1–256 bytes at any address | the bytes as nibbles | measured 24 Dec 2026 |
| O2 | `02` poke | write 1–128 bytes; **refused anywhere in 0x200000–0x3FFFFF**, so flash stays out of reach of poke | the 7-bit sum of the bytes read back | measured 24 Dec 2026 |
| O3 | `03` call | run the code at an (even) address with 0–3 longs in er0–er2; refused while the demo plays | er0 | measured 24 Dec 2026 |
| O4 | `04` play | start the demo, from any mode | `08 44`; refused 5 while playing or with a menu open | measured 24 Dec 2026 |
| O5 | `05` stop | stop the demo, and drop a pending start | `08 45 <was playing>` | measured 24 Dec 2026 |
| O6 | `06` keys | 1–8 key event words (2–16 bytes) into the panel's event ring ([hardware.md](https://wiki.jamtronix.com/a-station/hardware/index.md), S5), exactly as the keypad would | `08 46 <count>`; refused 5 if the ring can't take them | measured 24 Dec 2026 |
| O7 | `07` panel | read the display RAM and LEDs (0xFFFD20–0xFFFD39), port B, and the mode bytes 0xB11A, 0xB11E, 0xB120, 0xB122 | `08 47` + 62 nibbles | measured 24 Dec 2026 |
| O8 | `08` knob | one A/D reading, slot (≤ 0x18) and value (≤ 127), into the knob ring, as if a knob moved | `08 48` | measured 24 Dec 2026 |

O6 and O7 together make a **remote panel**: the display and lights read back ([hardware.md](https://wiki.jamtronix.com/a-station/hardware/index.md), D1–D4) and
any key pressed. O6 needs releases as well as presses (S6 there).

How it fits the stock parser: the payload uses the stock SysEx collector twice. *n0 n1* first (state 3, length 2),
then the monitor re-arms state 3 for 2*n* bytes and sets the parser's routing flag 0xAE7F back to 1, which the stock
reset (0x2972) had cleared [code]. **Peek can have side effects** on I/O: reading the DSP's host port (0x800000 up) or
some on-chip registers pops data or clears status flags [inferred]. Peek RAM and flash unless that is the point.

## The demo player

| ID | Feature | Detail | Tag |
|---|---|---|---|
| P1 | **Settings meta** | `FF 7F 09 00 20 29 4A 01 m0 m1 m2 fl`, the song's first event. The mask (m0 bits 0–6 = channels 1–7, m1 = 8–14, m2 bits 0–1 = 15–16) picks channels sent **out of MIDI OUT, whole, instead of played**. `fl` bit 0 loops at FF 2F; bit 1 sends clock (FA, F8 every 16 ticks, FC) when the clock source is A or I and the song isn't following. Without the meta: channel 10 goes out. An older OS skips the meta (7F metas are skipped by length) | code; measured 24 Dec 2026 |
| P2 | Drums on channel 10 | so a song can drive a drum machine while the A-Station plays the rest: tried with an external drum machine's kit on channel 10 | measured 24 Dec 2026 |
| P3 | Notes-off | at the end, CC 123 on the mask's channels; at a loop or an FA restart, the same plus CC 123 to the internal part | code; measured 24 Dec 2026 (end) |
| P4 | **MIDI in while it plays** (stock: none) | incoming bytes go to the parser between song events, and the song waits while an incoming message is open (at most 300 ms after its last byte), so the monitor answers during playback | measured 24 Dec 2026 |
| P5 | **Follows incoming clock** | with clock source E or ES, or A with clock arriving (an F8 in the last 500 ms) at the start: each F8 is 16 ticks, the tempo between F8s is measured, FF 51 is ignored, the song holds when the clock stops. FA starts from the top, FC stops, FB continues (the sound isn't restored). **An incoming FA or FB starts the demo only in UTILITY mode**, so a sequencer driving the unit doesn't start the demo by accident | code; measured 24 Dec 2026 |
| P6 | Starting it without the panel | O4, or a `call 0x4C10` with the unit in UTILITY mode (what DEMO/AUDITION does there: key path 0x3474). With call, the reply comes only when the song ends | measured 24 Dec 2026 |

## On the unit (24 Dec 2026)

| ID | Test | Result | Tag |
|---|---|---|---|
| T1 | Image in RAM | the monitor's code and all 16 hooks and pointers equal the build | measured 24 Dec 2026 |
| T2 | Monitor ops (3.0.01) | 44 of 44: every op and refusal, aborted and cut messages, 100 pings back to back (36 s), 40 random flash peeks equal to the flash dump, call with three arguments, and a stock globals request answered afterwards | measured 24 Dec 2026 |
| T3 | Whole flash | 1,024 peeks, no retries, about 3.5 minutes: the factory OS at 0x200000 equals the image the unit sends itself (X6 in [midi-undocumented.md](https://wiki.jamtronix.com/a-station/midi-undocumented/index.md)), and 0x210000 equals the build with its sum, byte for byte | measured 24 Dec 2026 |
| T4 | During playback | ping, peek and panel answered while the demo played; O4 started it from Program mode, a second O4 was refused busy, O5 answered "was playing", then CC 123 on channel 10 and no more notes | measured 24 Dec 2026 |
| T5 | Clock out | F8 issued at 45.6 per second = 114.0 bpm (the song's tempo), checked inside the unit; the clock bytes on the wire were not observed | measured 24 Dec 2026 |
| T6 | Loop | wrapped at about 121 s and kept playing | measured 24 Dec 2026 |
| T7 | Following | against incoming F8 at 100 and 140 bpm, the song's notes came out at 7.25 and 10.25 per second (ratio 1.41). In UTILITY, an FA started it following, FC stopped it and kept the resume point, FB carried on from it and stayed in step (192 F8 in 4 s at 120 bpm) | measured 24 Dec 2026 |
| T8 | Remote panel | O6 (two MODE SELECT presses: Program → Save → UTILITY), O8 (a knob reading taken from the ring), and the display read compared with the panel | measured 24 Dec 2026 |
| T9 | Replacing the demo | songs of 34–54 pages written through the OS's page writer (0xFDC) by `call`, every page read back, and played; a current-sound dump in the song changed the sound mid-song | measured 24 Dec 2026 |

## Installing

The update route is the stock one ([boot-and-firmware.md](https://wiki.jamtronix.com/a-station/boot-and-firmware/index.md), K1): hold MODE SELECT at power-on,
release, press DEMO/AUDITION until `SE` `nd`, then send the file's 145 messages (0.5 s apart worked). **The press
matters**: an OS sent before it is lost (U11 there). To go back, send Novation's `astat2102.syx` the same way, or
restore the factory OS with K2.

## 3.0.04 and 3.0.05: DSP programs of your own

**3.0.04** keeps everything in 3.0.03 and adds monitor ops that **load a sound-DSP program of your own** into the
DSP56362 ([hardware.md](https://wiki.jamtronix.com/a-station/hardware/index.md), the sound DSP's program) and take the unit back to its own; **3.0.05** adds two
more, to stage the program in the CPU's RAM and to let the stock code drive it. A program of yours lives in RAM only:
the boot sends the stock DSP program every time, so a power cycle restores the stock sound. The ping answers `18 04`
or `18 05`.

[astatdsp.jamtronix.com](https://astatdsp.jamtronix.com) makes the 3.0.05 update in the browser from your own copy of
Novation's `astat2102.syx`, sends it, and loads a DSP voice of ours; its source, the voice's included, is in
[jonnosan/astatdsp](https://github.com/jonnosan/astatdsp).

The frame and replies are those of [Messages](#messages). The new refusal codes: 6 program refused, 7 the DSP did not
answer (power-cycle), 8 that staged program was already used, 9 no program of yours is loaded.

| ID | Op | Does | Reply | Tag |
|---|---|---|---|---|
| D1 | `09` load (3.0.04) | checks the staged program first (its CRC, lengths, addresses and a one-use number carried in the payload), then resets the DSP and boots it with the program; the stock code's writes to the DSP are then shut off. Refused 2 length, 3 address, 5 demo playing, 6 program refused, 7 no answer, 8 already used | `08 49 00` | measured 26 Dec 2026 (a good load); code (the refusals) |
| D2 | `0A` write (3.0.04) | 1–42 words of 3 bytes into X or Y memory (address bit 15 = Y), below 0x1600; refused 9 with no program of yours loaded | `08 4A <count>` | inferred (emulated); not sent to a unit |
| D3 | `0B` read (3.0.04) | one Y word below 0x1600; refused 9 likewise | `08 4B` + the word | inferred (emulated) |
| D4 | `0C` back (3.0.04) | boots the stock DSP program again and restores the current sound, without a power cycle. Notes sounding are lost, and a CC 7 volume is replaced by the volume knob's | `08 4C` | measured 26 Dec 2026; code (what isn't restored) |
| D5 | `0D` stage (3.0.05) | up to 128 bytes into CPU RAM, only within 0xB400–0xDDFF | `08 4D` + their sum | measured 26 Dec 2026 |
| D6 | `0E` gate (3.0.05) | 1 lets the stock code drive your program and re-send its effects to it; 0 shuts it off again | `08 4E` | measured 26 Dec 2026 (opening) |

| ID | A program of yours | Tag |
|---|---|---|
| N1 | loads at P:0, covers at least P:0–0x3F and ends by P:0xBFF | code |
| N2 | raises host flag 3 at its start and drops it when ready, then serves the stock handshake every audio frame: otherwise the unit freezes until power-off ([hardware.md](https://wiki.jamtronix.com/a-station/hardware/index.md), G7) | code |
| N3 | with the gate open, the stock code plays it: a voice of ours (its own oscillators, filter, chorus and reverb) played from the stock parameters by CC | measured 26 Dec 2026 |

### On the unit through the page (26–27 Dec 2026)

One unit, driven from [astatdsp.jamtronix.com](https://astatdsp.jamtronix.com) in a browser, on OS 3.0.05.

| ID | Tried | Result | Tag |
|---|---|---|---|
| B1 | The update | 3.0.05 made in the browser and sent (145 of 145), back to 2.1.02 with Novation's file unchanged, then 3.0.05 again: each took, and the unit answered as the build sent | measured 26 Dec 2026 |
| B2 | A DSP program | staged in 39 pieces with their sums right (D5), loaded (D1), the gate opened (D6), played and recorded at the right pitch; then back to the stock sound (D4) | measured 26 Dec 2026 |
| B3 | The panel's keys | `+` and `−` sent from the page (op 06): each answered `08 46`, the unit stepped to the next program and back, and the page's display followed | measured 27 Dec 2026 |
| B4 | The knobs | filter frequency moved as the unit's own knob (op 08) and as CC 105, with a note held: the recorded brightness rose from about 700 Hz to about 5,300 Hz and fell again, each way | measured 27 Dec 2026 |
| B5 | Notes | C3, E3 and G3 recorded at 132, 164 and 196 Hz; a chord, then three note-offs and CC 123 silenced it | measured 27 Dec 2026 |
| B6 | Choosing a program | CC 32 then a program change (programs 300, then 164), each read back by the page | measured 27 Dec 2026 |
| B7 | A backup | the settings (270 bytes) and the current sound (142 bytes) read and saved, whole | measured 27 Dec 2026 |

## Open questions

| ID | Question |
|---|---|
| Q1 | The clock bytes as they leave MIDI OUT (T5 measured them inside the unit) |
| Q2 | Peeks at 0x1FFFFF, 0x400000 and 0xFFFFFF on the unit (tried only in the emulator) |
| Q3 | Ops 0A and 0B on a unit |
