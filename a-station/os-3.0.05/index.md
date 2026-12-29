# A-Station OS 3.0.05: an unofficial OS with a SysEx monitor and DSP programs of your own

**OS 3.0.05** for the Novation A-Station is Novation's last OS, 2.1.02, with a SysEx monitor added: over MIDI a
computer can read the whole 256 KB flash and any memory, show the display and lights, press keys and move knobs, start
and stop the demo song (which gains channels sent out of MIDI OUT, a loop, clock out and following incoming clock), and
**load a sound-DSP program of your own** into the DSP56362 and let the panel and MIDI play it. It is not a Novation
release; it is made in the browser at [astatdsp.jamtronix.com](https://astatdsp.jamtronix.com) from your own copy of
Novation's `astat2102.syx`, sent through the unit's own update mode with no case opened, and its source is in
[jonnosan/astatdsp](https://github.com/jonnosan/astatdsp). Tried on one unit, 24–28 Dec 2026.

| ID | Link | What is there |
|---|---|---|
| L1 | [astatdsp.jamtronix.com](https://astatdsp.jamtronix.com) | makes and sends the update, goes back to 2.1.02, the front panel live, sounds read and stored, a DSP voice of ours, a demo unit |
| L2 | [jonnosan/astatdsp](https://github.com/jonnosan/astatdsp) | the firmware's source (`firmware/`: `mon.s`, `dspload.s`, `build.py`), the [install guide](https://github.com/jonnosan/astatdsp/blob/main/INSTALL.md), [TESTED.md](https://github.com/jonnosan/astatdsp/blob/main/TESTED.md), release [v3.0.05](https://github.com/jonnosan/astatdsp/releases/tag/v3.0.05) |

Everything else is byte-for-byte stock 2.1.02, and the version bytes are **`18 05`**, so the boot display (`30`) and
every SysEx the unit sends show which build is running [code; measured 26 Dec 2026]. A stock A-Station has **no way to
read its own flash over MIDI**: its dumps cover the current sound, the user banks and the globals
([midi-documented.md](https://wiki.jamtronix.com/a-station/midi-documented/index.md)). With the monitor the whole flash can be read, the factory sound banks and
the demo song included, and the demo song can be **replaced with your own** without an OS update
([file-formats.md](https://wiki.jamtronix.com/a-station/file-formats/index.md), the demo song).

> **An OS update can't harm update mode**: the flash writer never touches the factory image or the start-up code, and
> DEMO held at power-on restores the factory OS ([boot-and-firmware.md](https://wiki.jamtronix.com/a-station/boot-and-firmware/index.md), F7 and K2). Resending
> Novation's `astat2102.syx` goes back to 2.1.02. Poke writes any RAM, call runs any code, and a DSP program that does
> not answer freezes the unit until it is switched off.

## Versions

| ID | Version | Date | What it adds | Tag |
|---|---|---|---|---|
| V1 | 3.0.01 | 24 Dec 2026 | the monitor: ping, peek, poke, call | none |
| V2 | 3.0.02 | 24 Dec 2026 | the demo song's channel 10 sent out of MIDI OUT | none |
| V3 | 3.0.03 | 24 Dec 2026 | the demo player's settings meta, loop, clock out, MIDI in while it plays, following clock; ops 04–08 | none |
| V4 | 3.0.04 | 26 Dec 2026 | ops 09–0C: load a DSP program of your own, and back to the stock one | none |
| V5 | 3.0.05 | 26 Dec 2026 (on the unit), 27 Dec 2026 (released) | ops 0D and 0E: stage the program in CPU RAM, and let the stock code drive it | [v3.0.05](https://github.com/jonnosan/astatdsp/releases/tag/v3.0.05) |

Only 3.0.05 is offered. The update file the page makes is accepted by a unit on 2.1.02 or on any of these
[documented].

## What it changes in 2.1.02

| ID | Change | Detail | Tag |
|---|---|---|---|
| C1 | Version | `18 05` at 0x138: the boot display shows `30`, key 3 held at power-on shows `05`. A program dump carrying it is not converted on receipt (only ≤ `08 07` is) | code; documented (key 3) |
| C2 | Length | image `0xA800` → `0xFA40` (143 blocks, the most that keeps the stored sum off the page at 0x21FC00: [hardware.md](https://wiki.jamtronix.com/a-station/hardware/index.md), M5); block count 96 → 143 | code |
| C3 | Two SysEx hooks | 0x29A6 (the header's type test, `cmp.b #3 / bhi`) and 0x29E0 (the data dispatch's `cmp.b #3 / beq`) each become a `jmp` to the monitor, at 0xE800 in the RAM copy. Stock code uses RAM only up to about 0xB3EE, nothing clears RAM above it, and the image is copied to RAM at boot | code; measured 24 Dec 2026 (RAM use) |
| C4 | Demo player hooks | seven more instruction hooks (each a `jsr` that makes the stock call itself) and six handler pointers in RAM tables, for the player features below | code |
| C5 | DSP loader | `dspload.s` at 0xE000 (ops 09–0C) and ops 0D–0E at 0xDE00, below it | code |
| C6 | Gate | the four stock routines that write to the DSP's host port (entries 0x19C4, 0x1A20, 0x190C, 0x1A60) become `jmp` to stubs that run the displaced instructions unless a program of yours is loaded; the 28 displaced bytes are taken from the owner's file when the update is made | code |

The build checks every stock fragment it touches by its length and SHA-256, and holds none of Novation's bytes [code].

## Messages

`F0 00 20 29 01 40 <ch> 08 <op> a0 a1 a2 a3 n0 n1 [2n nibbles] F7`: type **08**, which a stock unit ignores (its
header test resets on any type 4–0x3F). The address is 7 bits a byte, least significant first; *n* likewise. *n0 n1*
are always sent (`00 00` when unused). The op runs when its last byte arrives, before the F7. A reply is
`... 08 <op | 0x40> ...`; a refusal `... 08 7F <op> <code>`, code 1 unknown op, 2 bad length, 3 address refused,
4 odd call address, 5 busy (the demo is playing, or a menu is open), 6 program refused, 7 the DSP did not answer
(power-cycle), 8 that staged program was already used, 9 no program of yours is loaded.

| ID | Op | Does | Reply | Tag |
|---|---|---|---|---|
| O0 | `00` ping | is the monitor there? | version (`18 05`) + `ASM1` | measured 26 Dec 2026 |
| O1 | `01` peek | read 1–256 bytes at any address | the bytes as nibbles | measured 24 Dec 2026 |
| O2 | `02` poke | write 1–128 bytes; **refused anywhere in 0x200000–0x3FFFFF**, so flash stays out of reach of poke | the 7-bit sum of the bytes read back | measured 24 Dec 2026 |
| O3 | `03` call | run the code at an (even) address with 0–3 longs in er0–er2; refused while the demo plays | er0 | measured 24 Dec 2026 |
| O4 | `04` play | start the demo, from any mode | `08 44`; refused 5 while playing or with a menu open | measured 24 Dec 2026 |
| O5 | `05` stop | stop the demo, and drop a pending start | `08 45 <was playing>` | measured 24 Dec 2026 |
| O6 | `06` keys | 1–8 key event words (2–16 bytes) into the panel's event ring ([hardware.md](https://wiki.jamtronix.com/a-station/hardware/index.md), S5), exactly as the keypad would | `08 46 <count>`; refused 5 if the ring can't take them | measured 24 Dec 2026; measured 27 Dec 2026 (through the page) |
| O7 | `07` panel | read the display RAM and LEDs (0xFFFD20–0xFFFD39), port B, and the mode bytes 0xB11A, 0xB11E, 0xB120, 0xB122 | `08 47` + 62 nibbles | measured 24 Dec 2026 |
| O8 | `08` knob | one A/D reading, slot (≤ 0x18) and value (≤ 127), into the knob ring, as if a knob moved | `08 48` | measured 24 Dec 2026; measured 27 Dec 2026 (through the page) |
| D1 | `09` load | checks the staged program first (its CRC, lengths, addresses and a one-use number carried in the payload), then resets the DSP and boots it with the program; the stock code's writes to the DSP are then shut off. Refused 2 length, 3 address, 5 demo playing, 6 program refused, 7 no answer, 8 already used | `08 49 00` | measured 26 Dec 2026 (a good load); code (the refusals) |
| D2 | `0A` write | 1–42 words of 3 bytes into X or Y memory (address bit 15 = Y), below 0x1600; refused 9 with no program of yours loaded | `08 4A <count>` | inferred (emulated); not sent to a unit |
| D3 | `0B` read | one Y word below 0x1600; refused 9 likewise | `08 4B` + the word | inferred (emulated) |
| D4 | `0C` back | boots the stock DSP program again and restores the current sound, without a power cycle. Notes sounding are lost, and a CC 7 volume is replaced by the volume knob's | `08 4C` | measured 26 Dec 2026; code (what isn't restored) |
| D5 | `0D` stage | up to 128 bytes into CPU RAM, only within 0xB400–0xDDFF | `08 4D` + their sum | measured 26 Dec 2026 |
| D6 | `0E` gate | 1 lets the stock code drive your program and re-send its effects to it; 0 shuts it off again. Ops 09 and 0C close a gate 0E opened | `08 4E` | measured 26 Dec 2026 (opening); code (closing) |

O6 and O7 together make a **remote panel**: the display and lights read back ([hardware.md](https://wiki.jamtronix.com/a-station/hardware/index.md), D1–D4) and
any key pressed. O6 needs releases as well as presses (S6 there).

How it fits the stock parser: the payload uses the stock SysEx collector twice. *n0 n1* first (state 3, length 2),
then the monitor re-arms state 3 for 2*n* bytes and sets the parser's routing flag 0xAE7F back to 1, which the stock
reset (0x2972) had cleared [code]. **Peek can have side effects** on I/O: reading the DSP's host port (0x800000 up) or
some on-chip registers pops data or clears status flags [inferred]. Peek RAM and flash unless that is the point.

## DSP programs of your own

A program of yours lives in RAM only: the boot sends the stock DSP program every time, so a power cycle restores the
stock sound [code]. The page stages it in pieces with D5, loads it with D1 and opens the gate with D6; D4 goes back to
the stock sound. The project's DSP voice, `brass1` (its own oscillators, filter, chorus and reverb), is the worked
example, with its source in the repo's `dsp/` [documented].

| ID | A program of yours | Tag |
|---|---|---|
| N1 | loads at P:0, covers at least P:0–0x3F and ends by P:0xBFF | code |
| N2 | raises host flag 3 at its start and drops it when ready, then serves the stock handshake every audio frame: otherwise the unit freezes until power-off ([hardware.md](https://wiki.jamtronix.com/a-station/hardware/index.md), G7) | code |
| N3 | with the gate open, the stock code plays it from the stock parameters by CC and from the panel | measured 26 Dec 2026 |

## The demo player

| ID | Feature | Detail | Tag |
|---|---|---|---|
| P1 | **Settings meta** | `FF 7F 09 00 20 29 4A 01 m0 m1 m2 fl`, the song's first event. The mask (m0 bits 0–6 = channels 1–7, m1 = 8–14, m2 bits 0–1 = 15–16) picks channels sent **out of MIDI OUT, whole, instead of played**. `fl` bit 0 loops at FF 2F; bit 1 sends clock (FA, F8 every 16 ticks, FC) when the clock source is A or I and the song isn't following. Without the meta: channel 10 goes out. An OS without the player features skips the meta (7F metas are skipped by length) | code; measured 24 Dec 2026 |
| P2 | Drums on channel 10 | so a song can drive a drum machine while the A-Station plays the rest: tried with an external drum machine's kit on channel 10 | measured 24 Dec 2026 |
| P3 | Notes-off | at the end, CC 123 on the mask's channels; at a loop or an FA restart, the same plus CC 123 to the internal part | code; measured 24 Dec 2026 (end) |
| P4 | **MIDI in while it plays** (stock: none) | incoming bytes go to the parser between song events, and the song waits while an incoming message is open (at most 300 ms after its last byte), so the monitor answers during playback | measured 24 Dec 2026 |
| P5 | **Follows incoming clock** | with clock source E or ES, or A with clock arriving (an F8 in the last 500 ms) at the start: each F8 is 16 ticks, the tempo between F8s is measured, FF 51 is ignored, the song holds when the clock stops. FA starts from the top, FC stops, FB continues (the sound isn't restored). **An incoming FA or FB starts the demo only in UTILITY mode**, so a sequencer driving the unit doesn't start the demo by accident | code; measured 24 Dec 2026 |
| P6 | Starting it without the panel | O4, or a `call 0x4C10` with the unit in UTILITY mode (what DEMO/AUDITION does there: key path 0x3474). With call, the reply comes only when the song ends | measured 24 Dec 2026 |

## Installing

The stock update route ([boot-and-firmware.md](https://wiki.jamtronix.com/a-station/boot-and-firmware/index.md), K1), as the
[install guide](https://github.com/jonnosan/astatdsp/blob/main/INSTALL.md) and the page's Firmware tab give it
[documented; measured 26–27 Dec 2026]:

1. Switch off; hold **SELECT (mode)** and switch on; let go at `nu oS`.
2. Press **DEMO/AUDITION** until `SE nd`. **The press matters**: an OS sent before it is lost (U11 there).
3. Send the update's 145 messages, one every 0.5 s (about 72 s). The unit shows the percentage received.
4. Wait for `tn oF` (a few seconds of writing; don't switch off before it), then switch off and on: `30` for a moment.
5. Ping (O0) answers `18 05`.

The unit keeps what it receives in RAM and writes the flash only after the whole file has passed its checks, so a send
cut off part-way changes nothing [code; measured 26 Dec 2026]. Programs and global settings are kept through an update
[measured 26 Dec 2026]. To go back, send Novation's `astat2102.syx` unchanged the same way (98 messages; the boot
display shows `21`), or restore the factory OS with K2.

| ID | File | SHA-256 | Tag |
|---|---|---|---|
| K1 | Novation's `astat2102.syx` (in Novation's `a-station-os2.zip`, folder `astn_2102`) | `88619a106a9599fd43b3bfb8e2b17a4fd54f8d46bc9cdc40d8013bbfb9222d58` | documented |
| K2 | OS 3.0.05, as the page makes it (`astat3005.syx`) | `cfc4e85a74f1a8f6e24ebcd01f6222fd17f3ffbb9b1e77ea7d202d3537b0a894` | documented; code (`firmware/build.py` gives the same) |

## On the unit

One A-Station. T1–T9 were measured on 24 Dec 2026 with OS 3.0.03, whose monitor and demo player 3.0.05 is built from
unchanged, with its DSP ops added [code]; B1–B8 on OS 3.0.05, driven from the page in a browser.

| ID | Test | Result | Tag |
|---|---|---|---|
| T1 | Image in RAM | the monitor's code and all 16 hooks and pointers equal the build | measured 24 Dec 2026 |
| T2 | Monitor ops | every op and refusal, aborted and cut messages, 100 pings back to back (36 s), 40 random flash peeks equal to the flash dump, call with three arguments, and a stock globals request answered afterwards: 44 of 44 | measured 24 Dec 2026 |
| T3 | Whole flash | 1,024 peeks, no retries, about 3.5 minutes: the factory OS at 0x200000 equals the image the unit sends itself (X6 in [midi-undocumented.md](https://wiki.jamtronix.com/a-station/midi-undocumented/index.md)), and 0x210000 equals the build with its sum, byte for byte | measured 24 Dec 2026 |
| T4 | During playback | ping, peek and panel answered while the demo played; O4 started it from Program mode, a second O4 was refused busy, O5 answered "was playing", then CC 123 on channel 10 and no more notes | measured 24 Dec 2026 |
| T5 | Clock out | F8 issued at 45.6 per second = 114.0 bpm (the song's tempo), checked inside the unit; the clock bytes on the wire were not observed | measured 24 Dec 2026 |
| T6 | Loop | wrapped at about 121 s and kept playing | measured 24 Dec 2026 |
| T7 | Following | against incoming F8 at 100 and 140 bpm, the song's notes came out at 7.25 and 10.25 per second (ratio 1.41). In UTILITY, an FA started it following, FC stopped it and kept the resume point, FB carried on from it and stayed in step (192 F8 in 4 s at 120 bpm) | measured 24 Dec 2026 |
| T8 | Remote panel | O6 (two MODE SELECT presses: Program → Save → UTILITY), O8 (a knob reading taken from the ring), and the display read compared with the panel | measured 24 Dec 2026 |
| T9 | Replacing the demo | songs of 34–54 pages written through the OS's page writer (0xFDC) by `call`, every page read back, and played; a current-sound dump in the song changed the sound mid-song | measured 24 Dec 2026 |
| B1 | The update | 3.0.05 made in the browser (the same file as `build.py`'s, by SHA-256) and sent (145 of 145), back to 2.1.02 with Novation's file unchanged, then 3.0.05 again: each took, and the unit answered as the build sent. A send stopped after 50 of 145 wrote nothing | measured 26 Dec 2026 |
| B2 | A DSP program | `brass1` staged in 39 pieces with their sums right (D5), loaded (D1), the gate opened (D6), played and recorded at the right pitch (C3 at 130 Hz); then back to the stock sound (D4) | measured 26 Dec 2026 |
| B3 | The panel's keys | `+` and `−` sent from the page (O6): each answered `08 46`, the unit stepped to the next program and back, and the page's display followed | measured 27 Dec 2026 |
| B4 | The knobs | filter frequency moved as the unit's own knob (O8) and as CC 105, with a note held: the recorded brightness rose from about 700 Hz to about 5,300 Hz and fell again, each way | measured 27 Dec 2026 |
| B5 | Notes | C3, E3 and G3 recorded at 132, 164 and 196 Hz; a chord, then three note-offs and CC 123 silenced it | measured 27 Dec 2026 |
| B6 | Choosing a program | CC 32 then a program change (programs 300, then 164), each read back by the page | measured 27 Dec 2026 |
| B7 | A backup | the settings (270 bytes) and the current sound (142 bytes) read and saved, whole | measured 27 Dec 2026 |
| B8 | Every knob, high and low | set from the page and read back from the unit: the same values | measured 28 Dec 2026 |

What has and has not been tried, part by part, is in the project's
[TESTED.md](https://github.com/jonnosan/astatdsp/blob/main/TESTED.md) [documented].

## Open questions

| ID | Question |
|---|---|
| Q1 | The clock bytes as they leave MIDI OUT (T5 measured them inside the unit) |
| Q2 | Peeks at 0x1FFFFF, 0x400000 and 0xFFFFFF on the unit (tried only in the emulator) |
| Q3 | Ops 0A and 0B on a unit |
| Q4 | Recovery after a power cut while the unit writes its flash, and the factory OS put back by K2, on a unit |
