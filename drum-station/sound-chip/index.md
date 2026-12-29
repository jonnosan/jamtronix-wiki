# Novation Drum Station: the sound chip (ADSP-2181)

How the CPU drives the DSP, and what a program of your own needs to know to run on it. Read from the DSP program, and
from running both ROMs in [drumstation-emulator](https://github.com/amorgan101010/drumstation-emulator) by Aileen Morgan. A row tagged *inferred (emulated)* was seen only there; *measured* rows
were seen on one 1.3 unit running our [firmware 1.4](https://wiki.jamtronix.com/drum-station/firmware-1.4p2/index.md).

## Start-up

The DSP loads itself from the **sample ROM**, not from the CPU:

| ID | Sample ROM | Goes to | What | Tag |
|---|---|---|---|---|
| B1 | `0x00000`-`0x001F4` | program memory `0x0000`-`0x00A6` | boot code | inferred (emulated) |
| B2 | `0x001F5`-`0x01866` | data memory `0x0000`, 2,873 words | tables | inferred (emulated) |
| B3 | `0x01867`-`0x0361B` | program memory `0x0000`, 2,535 words of 16,384 | the sound program | inferred (emulated) |
| B4 | `0x0361C`-`0x08FFF` | not read | blank | inferred (emulated) |
| B5 | `0x09000`-`0x7FFC4` | read while a sound plays | samples | inferred (emulated) |

## From the CPU to the DSP

| ID | Item | What | Tag |
|---|---|---|---|
| D1 | Direction | write only, through IDMA (CPU `0x8000` and `0x8800`, [hardware.md](https://wiki.jamtronix.com/drum-station/hardware/index.md) A1-A3). Reading those addresses gives nothing from the DSP | measured 25 Dec 2026 |
| D2 | Voices | **22 fixed slots, one per sound, never a note number.** The CPU writes a slot's parameter block (data memory `0x3000`-`0x32C0`), then sets its bit in the mask words `0x3FDE` / `0x3FDF` | code; inferred (emulated) |
| D3 | Polling | the DSP tests every mask bit once a sample; no interrupt comes from the CPU | code |
| D4 | Level | two gain words with velocity, level and pan already applied, and two words choosing the output buses | inferred (emulated); measured 26 Dec 2026 (level and velocity, by sound) |
| D5 | Knobs and CCs | nothing is sent when one moves: the value goes out with the next hit | inferred (emulated); measured 26 Dec 2026 (level: heard at the next hit) |
| D6 | Hats | closed and open hat share a slot in each kit | inferred (emulated) |
| D7 | Which slots a note reaches | depends on the program's General MIDI kit setting | inferred (emulated) |
| D8 | Starting a voice | if it is sounding, a fast-fade word and a wait of about 0.5 ms; then the slot's mask bit cleared, its block written (15 to 38 words), the bit set. The CPU times each voice and clears its bit | inferred (emulated) |

## The program

| ID | Item | What | Tag |
|---|---|---|---|
| P1 | Sample rate | **44.1 kHz**, 756 clocks a sample, so the DSP runs at about 33.3 MHz | measured 25 Dec 2026 (rate); code (756); inferred (clock) |
| P2 | Main loop | program memory `0x0069`: waits for the flag at data `0x3DF1`, then runs the 22 voices in line | code |
| P3 | Timer interrupt | `0x09A5`-`0x09E6`, four times a sample: sends the eight output words, using only the secondary registers | code |
| P4 | Output buses | eight words, `0x3FC0` to `0x3FCE` (even addresses), one per DAC channel | code |
| P5 | Kick wave | data `0x0500`-`0x05FF` is one cycle of the 909 bass drum's oscillator. Writing another changes the drum at once | measured 25 Dec 2026 |
| P6 | Modelled sounds | the kicks read no samples; the snares and 808 toms mix a noise sample with their oscillators ([block diagrams](https://wiki.jamtronix.com/drum-station/hardware/index.md#block-diagrams)) | code |
| P7 | Load | 756 clocks a sample; the stock program uses about 225 with little playing and about 700 with 8 voices | inferred (emulated) |

## Room for your own program

| ID | Range | State | Tag |
|---|---|---|---|
| R1 | program memory `0x09E7`-`0x3FFF` | free | code; inferred (emulated: filled with random words, no sound changed); measured 25 Dec 2026 (three programs of ours run there, stock sounds unharmed after) |
| R2 | data memory `0x0B39`-`0x2FFF` | free | code; inferred (emulated, same test); measured 25 Dec 2026 (three programs of ours run there, stock sounds unharmed after) |
| R3 | data memory `0x3000`-`0x32C0`, `0x3DF0`-`0x3DF3`, `0x3FC0`-`0x3FFF` | in use | code |

A program is entered by writing it to free memory, then changing the one word at program `0x0069` to a jump to it, and
left by writing the stock word back; the stock timer interrupt and outputs keep running (measured 25 Dec 2026).
Everything is lost at power-off, when the DSP loads itself from the ROM again, so nothing done this way is permanent.
An assembler, a guide and three programs are in [jonnosan/dstatdsp](https://github.com/jonnosan/dstatdsp/tree/main/dsp).

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the six individual outputs are the buses in order: routing 9 to 14 picks `0x3FC0`, `0x3FC2`, up to `0x3FCA` ([file-formats.md](https://wiki.jamtronix.com/drum-station/file-formats/index.md#the-edit-buffer), G2), not yet traced to the jacks |
| Q2 | Whether the CPU can reset the DSP |
