# Korg volca bass and volca beats: documented MIDI implementation

## Sources

Each model's owner's manual, Korg's MIDI implementation chart and Korg's MIDI implementation text. All describe
**receive only**: they state that nothing is transmitted and that there is no MIDI OUT jack. Details in
[sources.md](https://wiki.jamtronix.com/volca/sources/index.md).

## Conventions

- **MIDI IN only**. (documented)
- One receive channel, 1–16, memorised; set by holding MEMORY at power-on and pressing a step key. (documented)
- Channel messages are received only when the global parameter **MIDI RX ShortMessage** is On; clock and
  transport only when **MIDI Clock Src** is Auto. (documented)
- A cable in SYNC IN replaces the internal step clock. (documented)

## Messages

### volca bass

| ID | Message | Function | Tag |
|---|---|---|---|
| M1 | Note On / Off | notes 0–127, velocity 1–127 | documented |
| M2 | Pitch Bend | received | documented |
| M3 | CC 5 | slide time (MIDI only) | documented |
| M4 | CC 11 | expression (MIDI only) | documented |
| M5 | CC 40 | octave | documented |
| M6 | CC 41 / 42 | LFO rate / LFO intensity | documented |
| M7 | CC 43 / 44 / 45 | VCO 1 / 2 / 3 pitch | documented |
| M8 | CC 46 / 47 | EG attack / EG decay-release | documented |
| M9 | CC 48 | cutoff EG intensity | documented |
| M10 | CC 49 | gate time (MIDI only) | documented |
| M11 | Song Position Pointer | selects a step 1–16 | documented |
| M12 | Clock / Start / Stop / Continue | followed when Clock Src = Auto | documented |
| M13 | Active Sensing, All Notes Off | received | documented |

### volca beats

| ID | Message | Function | Tag |
|---|---|---|---|
| M14 | Note On | one note per part: kick 36, snare 38, lo tom 43, hi tom 50, closed hat 42, open hat 46, clap 39, claves 75, agogo 67, crash 49 | documented |
| M15 | CC 40–49 | part level, in the part order of M14 | documented |
| M16 | CC 50–53 | PCM speed: clap, claves, agogo, crash | documented |
| M17 | CC 54 / 55 | stutter time / depth | documented |
| M18 | CC 56 / 57 / 58 | decay: tom / closed hat / open hat | documented |
| M19 | CC 59 | hat grain | documented |
| M20 | Song Position Pointer | selects a step 1–16 | documented |
| M21 | Clock / Start / Stop / Continue | followed when Clock Src = Auto | documented |

Both charts mark **every Transmitted column ✕** and **System Exclusive ✕ / ✕**.

## Where the unit differs from the documents

| ID | Document says | The firmware | Tag |
|---|---|---|---|
| X1 | nothing is transmitted | a transmit queue drives the MIDI UART with clock, Start, Stop, Song Position and Active Sensing; the bass also sends a Note On per sounding step and CC 40–48 from its knobs. The output goes to an unpopulated MIDI OUT, so a stock unit shows none of it | code |
| X2 | no System Exclusive | Identity Request and Korg Search Device are answered, and four pattern functions are handled; see [midi-undocumented.md](https://wiki.jamtronix.com/volca/midi-undocumented/index.md) | code |
| X3 | bass: velocity 1–127 received | the note-on velocity is also **recorded per step** when recording from MIDI and played back, scaling the envelope level | code |
| X4 | bass: slide time CC 5 | recorded per step as 0–72, but playback only tests it for zero; a live CC 5 value of 0 suppresses every glide | code |
| X5 | the channel is memorised | a unit that has never saved its global settings starts on channel 1 (bass) or channel 10 (beats) | code |
