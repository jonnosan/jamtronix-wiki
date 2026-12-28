# Akai XE8: documented MIDI implementation

What Akai documents, restated in our own words. Nothing was tried on a unit.

## Sources

The MIDI chapters and the MIDI implementation chart of Akai's
[XE8 operator's manual](https://www.manualslib.com/manual/999905/Akai-Xe8.html). Details in [sources.md](https://wiki.jamtronix.com/xe8/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | SysEx IDs | Akai `47`; the XE8's own ID `4A` | documented |
| N2 | Frame | not published; the manual sends owners to Akai's sales department | documented |
| N3 | Channel | 1–16 or omni ("0" on the display), set on UTILITY parameter 2; omni from the factory | documented |

## Messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| M1 | Note on | plays the sounds whose key range covers the note, 0–127; up to 16 keys per sound and 8 sounds per key | manual, chart | documented |
| M2 | Velocity | received; can drive pitch, sweep, level and decay through the modulation parameters | manual | documented |
| M3 | Program change | received, 1–32 select programs; the sounds of the old program play on | chart | documented |
| M4 | Mode | modes 1–4 received; mode 1 from the factory; memorised | chart | documented |
| M5 | SysEx | sent from UTILITY parameter 3 (the program content) and received (chart: transmitted and recognised) | manual, chart | documented |
| M6 | Clock, song position, common, real-time | not sent or received | chart | documented |
| M7 | Local, all notes off | not received | chart | documented |
| M8 | Anything transmitted besides SysEx | nothing: the chart sends no notes or program changes | chart | documented |

## Where the unit differs from the documents

Nothing was tried on a unit. A reviewer found that program changes landed cleanly within about 2.6 ms after or 5.2 ms
before a note at 120 BPM (reported: [Music Technology](https://www.muzines.co.uk/articles/akai-xe8-midi-drum-expander/58)).
