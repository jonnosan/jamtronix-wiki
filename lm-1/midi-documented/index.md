# Linn LM-1: documented MIDI implementation

**None: the LM-1 has no MIDI.** It was made before MIDI existed. This page restates its other control sockets.

## Sources

The LM-1 instruction manual and service manual (details in [sources.md](https://wiki.jamtronix.com/lm-1/sources/index.md)).

## Conventions

None: no messages, header bytes or checksums. The timing base is 48 pulses to a quarter note (documented).

## Messages

None. The signals on the control sockets take their place:

| ID | Socket | Signal | Tag |
|---|---|---|---|
| D1 | Internal Clock Out | 0 to +15 V pulses. The rate follows the auto-correct setting (one pulse a 1/16 note at 1/16); on HI it is 48 to the quarter note. Versions 1 and 2 have a switch for the rate | documented |
| D2 | External Clock In | drives the tempo; versions 1 and 2 only | documented |
| D3 | Tape Sync To, From | two tones, 1.3 and 2.1 kHz (FSK). A plug in From turns the internal clock off | documented |
| D4 | Remote Play/Stop | tip shorted to ground acts as PLAY/STOP; pulled up to +5 V, threshold about 0.5 V | documented |

## Where the unit differs from the documents

Nothing was tried on a unit. The manual itself warns of two limits:

| ID | Limit | Tag |
|---|---|---|
| X1 | drums overdubbed from tape sync come about 5 ms late | documented |
| X2 | tape sync works up to about 170 BPM, and pressing panel buttons above about 150 BPM can lose it | documented |
