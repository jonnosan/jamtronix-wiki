# Alesis QuadraVerb Plus: undocumented MIDI

What the code of 2.03 does with MIDI beyond the manual and the addendum. **Read from the code, untried on a unit.**

## Summary

- **Any page can be opened by SysEx** without changing a value (N11) [code].
- **Half a remote panel**: pages can be opened and values set, but nothing reads the display, the page or the bypass state, nothing
  presses a button, and the panel's STORE can't be triggered (command `02` writes a location instead) [code].
- **Dumps are written as they arrive**, with no question and no checksum, and any number from `65` up means all 100 programs (N13) [code].
- **The resonators' notes**: five at once, pitch from a table of 61 steps, velocity as input level in MIDI GATED mode (N2–N5) [code].

## Messages

Every SysEx message starts `F0 00 00 0E 02`; the commands `01`–`03` are described by [Bob Page, 1989](https://discmaster.textfiles.com/view/5646/audioversion4.94knowledgemediaresourcelibraryoctober1994.iso/unix/midi_doc/qdrvrbsy).

| ID | Message | Function | Tag |
|---|---|---|---|
| N1 | any | status byte dispatcher at `0xB91E`, jump table at `0xB92A`; system messages at `0xBBF3` | code |
| N2 | Note On (`0xB9B8`) | on the unit's channel, or any in OMNI. Velocity 0 counts as Note Off. Up to five held notes take the five resonators in turn; **a sixth is ignored**. Also feeds the sampler, between its low and high limit, and the MOD sources note number and velocity | code |
| N3 | Note Off (`0xB942`) | in MIDI GATED the resonator's input closes; in CONTINUOUS the pitch stays | code |
| N4 | resonator pitch (`0xCEF7`, table `0xD021`) | step = (note + Tune) − `0x3C`, clamped 0–60 (Tune in semitones as displayed); notes outside stay at the end step. The table is 61 big-endian 16-bit lengths from 319 down to 8 in equal-tempered steps (halving each octave), a filter-tuning period (larger = lower): within about 15 cents over the lower half, about 30 up to step 54, the last six increasingly sharp. **Velocity sets the resonator input level only, not the pitch** (MIDI-gated level ≈ velocity + 4); the pitch is note + Tune through the table alone | code; inferred (the cents) |
| N5 | velocity | in MIDI GATED it sets the resonator's input level (velocity + 4, at most 127); in CONTINUOUS the level is fixed | code |
| N6 | Program Change (`0xBA99`) | with PROGRAM CHANGE ON, 100–127 load 00–27 | code |
| N7 | Control Change (`0xBA56`), channel pressure (`0xBAEC`), pitch bend (`0xBB1A`) | reach only the MOD slots | documented; code |
| N8 | polyphonic aftertouch | ignored and not echoed | code |
| N9 | MIDI THRU | echoes every channel message except polyphonic aftertouch, and also Song Position, clock, start, continue and stop. Not SysEx, time code, song select, tune request, active sensing or reset | code |
| N10 | SysEx (`0xBC34`) | commands `01`–`04`, only with SYSEX ENABLE ON | reported ([Bob Page, 1989](https://discmaster.textfiles.com/view/5646/audioversion4.94knowledgemediaresourcelibraryoctober1994.iso/unix/midi_doc/qdrvrbsy)); code |
| N11 | **`F0 00 00 0E 02 01 gg pp F7`** | without a value: **opens page `pp` of section `gg` and changes nothing**. Ignored if the present configuration has no such page. Section and page numbers are in [menu-map.md](https://wiki.jamtronix.com/quadraverb/menu-map/index.md) | code; untried |
| N12 | two-byte values in command `01` | this software takes and sends the **low byte first**; [Bob Page, 1989](https://discmaster.textfiles.com/view/5646/audioversion4.94knowledgemediaresourcelibraryoctober1994.iso/unix/midi_doc/qdrvrbsy) gives the high byte first | code; reported |
| N13 | commands `02` and `03`, program number | any number from `65` to `7F` means **all programs**. Received data is written as it arrives, before the F7, so a dump cut short leaves a half-overwritten program | code |
| N14 | command `04` | raw bytes into the effects chip's registers; the effect is unpredictable until the next program load or parameter change. Don't send it | code |

## How it was found

The archived dumps have their low eight address lines reversed. They were put back in order first, confirmed by the display texts, the
reset and interrupt vectors, and the ROM's checksum. The code was then followed from the serial interrupt (`0x0023`) to the dispatcher
[code].

## Open questions

| ID | Question |
|---|---|
| Q1 | Does N11 work on a unit? |
| Q2 | What do the resonators' top six steps and the sample pitch steps sound like? |

Notes are only echoed (with MIDI THRU on); nothing else is sent in answer to them [code].
