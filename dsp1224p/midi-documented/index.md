# Behringer Modulizer Pro DSP1224P: documented MIDI implementation

What Behringer documents, restated in our own words. The controller table is confirmed in the DSP1224P's code; the
other rows were not traced there. Nothing was tried on a unit.

## Sources

The DSP1224P's [specification sheet](https://archive.org/details/manualsbase-id-119784) (version 1.0, March 2001)
names the ports and the PC editor only; its user's manual was not found in a readable copy. The tables below are from
the predecessor's manual, Behringer's [DSP1200P user's manual](https://www.deepsonic.ch/deep/docs_manuals/behringer_dsp1200p_rev_d_manual.pdf)
(version 1.0, November 1998), section 2.5 and appendix 6.3: documented for the DSP1200P, inferred for the DSP1224P,
since the [DSP1024P's manual](https://www.manualsdir.com/manuals/48519/behringer-dsp1024p.html?page=16) keeps the
DSP1000P's store controller, CC 28 (reported). Details in [sources.md](https://wiki.jamtronix.com/dsp1224p/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Ports | MIDI In, Out and Thru on 5-pin DINs | documented (DSP1224P) |
| N2 | Channel | 1–16, or 0 for off (shown `-`); omni on or off | documented (DSP1200P); inferred (DSP1224P) |
| N3 | Controller mode | 0 none, 1 receive only, 2 send only, 3 both | documented (DSP1200P); inferred (DSP1224P) |
| N4 | Program-change mode | the same four choices | documented (DSP1200P); inferred (DSP1224P) |
| N5 | Store enable | 0 ignores CC 60; 1 makes CC 60 a store command; cleared at power-off | documented (DSP1200P); inferred (DSP1224P) |
| N6 | SysEx header | not documented; in the code `F0 00 20 32 dd 04`, Behringer's ID ([midi.org](https://midi.org/sysexidtable)) and model byte `04`, the [DSP1000P](https://wiki.jamtronix.com/dsp1000p/midi-undocumented/index.md)'s frame ([X1](https://wiki.jamtronix.com/dsp1224p/midi-undocumented/index.md#X1)) | code |

## Messages

### Controllers

| ID | CC | Parameter | Values | Tag |
|---|---|---|---|---|
| M1 | 50 | Effect | 0–23 for effects 1–24 (the code takes values under 24) | documented (DSP1200P); code (DSP1224P) |
| M2 | 51 | Variation | range depends on the effect | documented (DSP1200P); code (DSP1224P) |
| M3 | 52–55 | Edit A, B, C, D | range depends on the effect | documented (DSP1200P); code (DSP1224P) |
| M4 | 56 | Modulation controller: a fixed LFO position when the LFO speed is 0, sent back with control send on | 0–127 | documented (DSP1200P); code (DSP1224P) |
| M5 | 57, 58 | EQ low, EQ high | 0–32 for −16 to +16 | documented (DSP1200P); code (DSP1224P) |
| M6 | 59 | Mix | 0–100 | documented (DSP1200P); code (DSP1224P) |
| M7 | 60 | Store: the current settings to preset 1–100 | 0–99; only with store enable on | documented (DSP1200P); code (DSP1224P) |
| M8 | 61 | In / out | 0 out, 1 in | documented (DSP1200P); code (DSP1224P) |
| M9 | 62 | External or internal mix | 0 external, 1 internal | documented (DSP1200P); code (DSP1224P) |

### Other messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| P1 | Program change 0–99 | presets 1–100, sent and received | DSP1200P chart | documented (DSP1200P); inferred (DSP1224P) |
| P2 | Bulk dump out | `d` page set to 2, STORE; audio stops during the dump | DSP1200P 2.5 | documented (DSP1200P); inferred (DSP1224P) |
| P3 | Bulk dump in | `d` page set to 1, STORE: the unit waits with flashing dots | DSP1200P 2.5 | documented (DSP1200P); inferred (DSP1224P) |
| P4 | Notes, pitch bend, aftertouch, clock | not used | DSP1200P chart | documented (DSP1200P); inferred (DSP1224P) |
| P5 | Editor | Behringer's free MODULIZER design program gives total remote control from a PC | DSP1224P specification sheet | documented (that it exists); the messages not given |

## Where the unit differs from the documents

Nothing was tried on a unit. The DSP1200P's manual disagrees with itself: its chart marks System Exclusive as neither
sent nor received, while section 2.5 describes sending and receiving a bulk dump; its text also says the MIDI menu has
five pages and then describes a sixth (documented).
