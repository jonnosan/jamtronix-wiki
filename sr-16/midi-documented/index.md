# Alesis SR-16: documented MIDI implementation

What Alesis documents, restated in our own words. Nothing was tried on a unit.

## Sources

Alesis, SR-16 reference manual, Rev C, chapter 6 (MIDI setup), chapter 7 (backup), chapter 8 (sync) and chapter 9
(MIDI supplement) ([alesis.com](https://www.alesis.com/rscdn/920/documents/SR16%20Reference%20Rev%20C.pdf)). The manual
has no MIDI implementation chart and no SysEx byte description. Details in [sources.md](https://wiki.jamtronix.com/sr-16/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Channel | MIDI SETUP page 1: 1–16 (mode 3, omni off) or 00 for omni (mode 1: receives all channels, sends on channel 1) | documented |
| N2 | SysEx | Alesis's own; only another SR-16 understands it. The header and model byte are not given | documented |
| N3 | Clock | 24 per quarter note on the wire; 96 inside, by dividing each clock by four | documented |

## Messages

### Channel and system messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| D1 | Note on | in, with DRUM IN (page 2) on: plays a pad. Two velocity curves: V1 linear, V2 lifted for keyboards that never send full velocity. Out, with DRUM OUT (page 3) on: pads and playback | chapter 6 | documented |
| D2 | Note numbers | NORMAL map: one note per pad, set on page 4, global. Defaults: kick 36, snare 38, closed hat 42, open hat 46, claps 39, perc 2 67, toms 48, 45, 41, ride 51, crash 49, perc 1 65 | 6.4 | documented |
| D3 | Note numbers, multi-drumset | NOTE MAP (page 9) MULTI-DRUMSET: notes 0–119 reach five groups of ten user drum sets (00–09 … 40–49), twelve pads an octave with pad 1 on each C. Notes can't be recorded into a pattern in this mode | 6.9 | documented |
| D4 | Velocity | eight levels of pad volume are recorded; all 127 MIDI values are heard when played from MIDI | 1.2 | documented |
| D5 | Program change | with PRG CHNG (page 8) on, even while playing: 0–49 user drum sets 00–49, 50–99 preset drum sets 00–49, 100–127 user sets 00–27. In multi-drumset mode 0–49 also choose the note map's group | 6.8 | documented |
| D6 | Clock in | CLOCK IN (page 5): when on, received clock sets the tempo, and Start runs the pattern or song. Off for use as a sound module | 6.5 | documented |
| D7 | Clock out | CLOCKOUT (page 6) | 6.6 | documented |
| D8 | Start, Stop | sent and followed with the clock | 8.1, 9.3 | documented |
| D9 | Song position | sent as master and followed as slave: a song can be started anywhere and the other units follow | 8.1 | documented |
| D10 | MIDI thru | MIDITHRU (page 7) merges MIDI In into MIDI Out; received clock is not passed on, but with clock in and out both on the unit sends its own | 6.7 | documented |

### SysEx dumps

| ID | Dump | How it is sent | Tag |
|---|---|---|---|
| S1 | Whole memory: patterns, songs, drum sets | BACKUP page 1, SEND OUT MIDI?, PLAY | documented |
| S2 | One user pattern (main and fill) | a COPY function, to another SR-16 | documented |
| S3 | One drum part | a COPY function, to another SR-16 | documented |
| S4 | One drum set | a COPY function; on the receiving SR-16 it must then be saved to a user drum set | documented |
| S5 | Receiving | always on: any SR-16 SysEx at MIDI In is loaded. Playback stops, and song 99 is selected when the load ends | documented |

## Where the unit differs from the documents

Nothing was tried on a unit, and the manual has no chart to compare against.
