# MFB Tanzbär 2: documented MIDI implementation

What MFB documents, restated in our own words. Nothing was tried on a unit.

## Sources

The shift functions (p. 20–23), sample transfer (p. 24), software update (p. 25) and the MIDI CC table (p. 26–27) of
the Tanzbär 2 operating manual, in its [English edition](https://www.allfordj.ru/upload/iblock/fc5/rukovodstvo_polzovatelya_mfb_tanzbar_2.pdf)
and its [German edition](https://cdn.korn.eu/documents/product/265803_m.pdf), both made in Dec 2018 for OS 1.03. The
two agree on MIDI. Details in [sources.md](https://wiki.jamtronix.com/tanzbar-2/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Ports | MIDI In, MIDI Out/Thru (DIN), and USB-MIDI in and out | documented |
| N2 | Channels | the synth track on channel 1, every drum instrument on channel 3 (by the chart); MIDI Learn sets a note and channel per instrument | documented |
| N3 | MIDI tracks | two sequencer tracks for outside gear; their channel and two CC numbers each are set in MISC (keys 2 and 3) | documented |
| N4 | Session-only settings | the clock and note-send settings can be confirmed with Shift held, so they last until power-off only | documented |
| N5 | Thru | MIDI Thru on: MIDI Out passes the input and sends nothing of its own (no notes, CCs or clock) | documented |
| N6 | SysEx | a pattern dump to USB or MIDI, sample transfer from MFB's tool, and the OS update; none of their bytes is given | documented |

## Messages

### Transmitted

| ID | Message | Function | Tag |
|---|---|---|---|
| T1 | Note on/off | the drum tracks' steps, when MIDI Notes Transmit is on (Shift + key 13) | documented |
| T2 | Note on/off, the MIDI tracks' channels | MIDI tracks 1 and 2 | documented |
| T3 | Control change | the panel's knobs, when MIDI CC send is on (Shift + key 14, DATA3); the DATA1 and DATA2 encoders send none | documented |
| T4 | Clock, start, stop | when MIDI clock send is on (Shift + key 12) | documented |
| T5 | SysEx pattern dump | Shift + key 8 (Pattern Dump), DATA3 chooses USB or MIDI, Select starts it | documented |

### Received

| ID | Message | Function | Tag |
|---|---|---|---|
| R1 | Note on | plays the instrument with that note; with Real Time Note Record on and the sequencer running, records it | documented |
| R2 | Control change | the sound parameters (table below), when MIDI CC receive is on (Shift + key 14, DATA4) | documented |
| R3 | Clock, start, stop | when clock receive is on (Shift + key 12); external clock wins: a MIDI start stops a running internal sequence, which must be started again | documented |
| R4 | SysEx samples | MFB's Sample Transfer tool, over MIDI In or USB; replaces a sample slot | documented |
| R5 | SysEx OS update | only in the update loader, over MIDI In ([boot-and-firmware.md](https://wiki.jamtronix.com/tanzbar-2/boot-and-firmware/index.md#U1)) | documented |

### Notes and controllers

All rows: documented (manual p. 26–27), unless a row says otherwise. Channel 3 unless a row says otherwise.

| ID | Instrument | Note | Controllers |
|---|---|---|---|
| V1 | Synth | all notes, channel 1 | decay 38, cutoff 36, resonance 37, envelope 58 |
| V2 | Kick 1 | 37 | attack 0, decay 1, tune 2 |
| V3 | Kick 2 | 38 | decay 8 |
| V4 | Snare 1 | 52 | snappy 11, snappy decay 15, tune 14 |
| V5 | Snare 2 | 53 | snappy 17 |
| V6 | Tom/Conga 1 | 40 (tom), 53 (conga) | tune 21 |
| V7 | Tom/Conga 2 | 41, 54 | tune 24 |
| V8 | Tom/Conga 3 | 42, 55 | tune 27 |
| V9 | Voice 1 | 44 | tune 93, cutoff 48, decay 40 |
| V10 | Voice 2 | 45 | tune 94, cutoff 49, decay 41 |
| V11 | Voice 3 | 46 | tune 95, cutoff 50, decay 42 |
| V12 | Closed hi-hat | 57 | decay 44 |
| V13 | Open hi-hat | 58 | decay 45 |
| V14 | Crash 1, Crash 2 | 49, 50 | decay 43 |
| V15 | Clap, Perc 1 | 47, 59 | decay 46 |
| V16 | Rim shot, Perc 2 | 48, 60 | decay 47 |
| V17 | Ride, Perc 3 | 49, 61 | decay 61 |

## Where the unit differs from the documents

Nothing was tried on a unit. Reading the chart against itself:

| ID | Point | Tag |
|---|---|---|
| X1 | Note 53 is printed for both Snare 2 (V5) and the first conga (V6); note 49 for both Crash 1 (V14) and Ride (V17). One of each pair is probably a misprint; which is not known | documented; misprint inferred |
| X2 | Kick 1's attack is on CC 0, which many senders use as bank select MSB, so a sequencer sending bank changes on channel 3 would move it | documented; consequence inferred |
| X3 | The chart lists the panel's knobs only; the DATA1–DATA4 parameters, the LFOs and the level faders have no controllers in it | documented |
