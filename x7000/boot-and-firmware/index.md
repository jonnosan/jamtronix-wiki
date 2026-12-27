# Akai X7000 and S700: boot and firmware

## Firmware images

One 16 KB EPROM holds the OS; the X7000 adds a mask-programmed keyboard processor (reported:
[MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)). X7000 1.2 and 1.6 and S700 1.6 and 2.1 were read
(their checksums match MAME's; sizes and SHA-256 in [sources.md](https://wiki.jamtronix.com/x7000/sources/index.md#firmware-builds-read)); the keyboard
processor's ROM was not, as no dump exists.

| ID | Model | Version | Size | Tag |
|---|---|---|---|---|
| V1 | X7000 | 1.2 | 16 KB | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| V2 | X7000 | 1.6 | 16 KB | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| V3 | X7000 | keyboard processor, µPD78C11 mask ROM 044 | 4 KB, inside the chip | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| V4 | S700 | 1.6, on a TMM27128 EPROM | 16 KB | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp), [polynominal.com](https://www.polynominal.com/akai-s700)) |
| V5 | S700 | 2.1 | 16 KB | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |

Later versions added crossfade looping (reported: [Wikipedia](https://en.wikipedia.org/wiki/Akai_X7000)); which
version is not stated. No release dates are known.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | power on: the display shows the model's name | documented |
| B2 | every program is set up with a sine-wave test tone across keys 24 to 99, cleared for a sample number when a sample is recorded or loaded into it | documented |
| B3 | the unit waits ready to load sample 1 from disk; MIDI is omni on, program P1 | documented |

## Hidden RAM test

Both models carry a sample-RAM test that the manuals do not mention. It is in the program, not a separate chip.

| ID | Item | X7000 1.2 | S700 1.6, 2.1 | Tag |
|---|---|---|---|---|
| T1 | Gate | six voices holding the notes 37, 39, 42, 44, 46 and 49 (a table at `0x0B9B`), checked by the routine at `0x3E41` | the Play Back button held (bit 4 of the panel port `0x4C00`), checked at `0x3BB1` | code; the X7000's "note per voice" reading inferred; the button's name reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| T2 | Prompt | "RAM test V1.2" | "RAM test ?" | code |
| T3 | Start | one key (internal code `0x1C`); any other key leaves | one key (internal code `0x13`); any other key leaves | code |
| T4 | Test | for each voice bank, writes the low byte of every address to `0x8000`–`0xFFFF` by a memory and an I/O cycle and reads both back; reports the bad nibble ("D0 to 3", "D4 to 7") or a bad bank; then the next bank, without end | as the X7000 | code; "without end" read from the loop, so power off to leave (inferred) |
| T5 | When it is checked | from one place in the program's state machine (X7000 `0x0C32`, S700 `0x0BB4`); which panel moment that is was not traced | as the X7000 | code (the call); open |

The six notes are the black keys of one octave and the next C# (37 = C#, 39 = D#, 42 = F#, 44 = G#, 46 = A#,
49 = C#), one per voice in order (inferred). X7000 1.6 has neither the prompt nor the check: the test was taken
out between 1.2 and 1.6 (code: absent by search; the note table is still at `0x0B9B`).

No other key held at power-on is documented, reported or found.

## Firmware update

| ID | Route | Tag |
|---|---|---|
| U1 | replace the EPROM; there is no loader. The keyboard processor's program can't be changed | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp), [polynominal.com](https://www.polynominal.com/akai-s700)); inferred |

## Open questions

| ID | Question |
|---|---|
| Q1 | What changed between 1.2, 1.6 and 2.1, and whether the X7000 had a 2.x |
| Q2 | Whether the S700 and X7000 programs differ beyond the keyboard handling |
| Q3 | When the hidden RAM test's check runs (power-on or a play state), and which panel octave the six notes are |
