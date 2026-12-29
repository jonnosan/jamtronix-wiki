# Fairlight Voicetracker VT-5: menu map

For the software a reviewer saw in mid-1986, as [International Musician & Recording World](https://www.muzines.co.uk/articles/fairlight-voicetracker/6845)
describes it; rev 8.0 and the harmony software may add pages that are not mapped. No manual was found, so this is
the level of the five panel functions and the monitor menu only, and how the keys move between them is inferred.
Nothing was seen on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Function keys in the button matrix: Range, Speed, Display, Synth-MIDI, Menu | choose the function the other keys then set | not known | reported ([IM&RW](https://www.muzines.co.uk/articles/fairlight-voicetracker/6845)) |
| C2 | The other matrix keys | the choices of the current function (a preset, a speed, a display option, an on/off) | not known | reported ([IM&RW](https://www.muzines.co.uk/articles/fairlight-voicetracker/6845)); their layout not known |
| C3 | Input switch (rear) | two microphone and two line levels | none | reported ([IM&RW](https://www.muzines.co.uk/articles/fairlight-voicetracker/6845)) |
| C4 | Input thumbwheel, peak and gate lights | input level | none | reported ([IM&RW](https://www.muzines.co.uk/articles/fairlight-voicetracker/6845)) |
| C5 | Output level (side panel) | synth and headphone level | none | reported ([IM&RW](https://www.muzines.co.uk/articles/fairlight-voicetracker/6845)) |
| C6 | Footswitches | assignable | not known | reported ([Holmes](https://ghservices.com/gregh/fairligh/voicetra.htm)) |

## Overview

```mermaid
stateDiagram-v2
    off --> run: power
    run --> range: Range
    run --> speed: Speed
    run --> display: Display
    run --> synthmidi: Synth-MIDI
    run --> menu: Menu
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `run` | the unit tracking; on a monitor, the scrolling pitch trace | (home) | nothing | inferred (what power-on shows is not known) |
| S2 | `range` | the Range lights | Range | the pitch range; one of four presets of sensitivity and dynamic response | reported ([IM&RW](https://www.muzines.co.uk/articles/fairlight-voicetracker/6845)) |
| S3 | `speed` | the Speed lights | Speed | slow (32 cycles), medium (8) or fast (2); also the display's scroll rate | reported ([IM&RW](https://www.muzines.co.uk/articles/fairlight-voicetracker/6845)) |
| S4 | `display` | the Display lights; the monitor view changes | Display | scroll back and forth over up to 48 s, shift by semitones, zoom, level in dB, brightness, purity, pitch error in cents | reported ([IM&RW](https://www.muzines.co.uk/articles/fairlight-voicetracker/6845)) |
| S5 | `synthmidi` | the Synth-MIDI lights | Synth-MIDI | internal synth on or off; send amplitude and timbre over MIDI or not; semitone quantising on or off; octave shift | reported ([IM&RW](https://www.muzines.co.uk/articles/fairlight-voicetracker/6845)) |
| S6 | `menu` | a menu on the monitor (needs one connected) | Menu | the entry to the pages below | reported ([IM&RW](https://www.muzines.co.uk/articles/fairlight-voicetracker/6845)) |
| S7 | `menu.midi` | the MIDI specification and assignments | unknown | MIDI assignments | reported ([IM&RW](https://www.muzines.co.uk/articles/fairlight-voicetracker/6845)) |
| S8 | `menu.synth` | the internal synth's arrangement | unknown | not known | reported ([IM&RW](https://www.muzines.co.uk/articles/fairlight-voicetracker/6845)) |
| S9 | `menu.rs232` | the RS-232 set-up | unknown | serial settings | reported ([IM&RW](https://www.muzines.co.uk/articles/fairlight-voicetracker/6845)) |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `run` | | none | inferred |
| M2 | any | Range | `range` | | not known | inferred (the function keys choose the function) |
| M3 | any | Speed | `speed` | | not known | inferred |
| M4 | any | Display | `display` | | not known | inferred |
| M5 | any | Synth-MIDI | `synthmidi` | | not known | inferred |
| M6 | any | Menu | `menu` | a monitor is connected | not known | inferred |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Follow a singer more tightly | `speed` | fast | reported ([IM&RW](https://www.muzines.co.uk/articles/fairlight-voicetracker/6845)) |
| T2 | Let slides and bends through to the synth | `synthmidi` | quantising off | reported ([IM&RW](https://www.muzines.co.uk/articles/fairlight-voicetracker/6845)) |
| T3 | Set the MIDI assignments | `menu` | the MIDI page | reported ([IM&RW](https://www.muzines.co.uk/articles/fairlight-voicetracker/6845)) |
| T4 | Check intonation by eye | `display` | zoom in; read the error in cents | reported ([IM&RW](https://www.muzines.co.uk/articles/fairlight-voicetracker/6845)) |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | none known | no manual was found to say | inferred |

## Remote navigation

Not known. No source says whether MIDI or the serial port can press keys or read the display; a read of the rev 8.0
firmware would answer it ([midi-undocumented.md](https://wiki.jamtronix.com/vt-5/midi-undocumented/index.md#open-questions)). The display is a video signal,
so reading it back would need a capture device even if no remote exists (inferred).

## Open questions

| ID | Question |
|---|---|
| Q1 | The key layout of the matrix, and how a function's choices are made |
| Q2 | How the monitor menu's pages are reached and left |
| Q3 | What the harmony software and rev 8.0 add to the panel |
| Q4 | What the unit shows at power-on |
| Q5 | Every row comes from one review; none has been seen on a unit |
