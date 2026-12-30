# MFB Tanzmaus: documented MIDI implementation

What MFB documents, restated in our own words. Nothing was tried on a unit.

## Sources

The connections (p. 6–7), manual trigger recording and MIDI learn (p. 31–33), setup functions (p. 35–36), MIDI dump
functions (p. 37) and MIDI implementation (p. 38) of the [Tanzmaus user manual](https://images.static-thomann.de/pics/atg/atgdata/document/manual/tanzmaus_en.pdf)
(EN, ©2015); the [German edition](https://images.static-thomann.de/pics/atg/atgdata/document/manual/tanzmaus_dt.pdf)
agrees. Details in [sources.md](https://wiki.jamtronix.com/tanzmaus/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Ports | MIDI In and MIDI Out (DIN); no USB | documented |
| N2 | Channels | MIDI learn (setup 1) gives each instrument a note and a channel, 1–9, from notes it is sent, starting with BD | documented |
| N3 | CC channel | each instrument's controllers come on that instrument's channel | documented |
| N4 | When notes and CCs are taken | in every mode except Step Record; recording notes needs Manual Trigger REC (setup 7) | documented |
| N5 | Setup switches | note send (setup 2, default on), CC send (3, off), clock send (4, on), clock thru (5, off), clock receive (6, on); all kept through power-off | documented |
| N6 | SysEx | the bank dump; its bytes are not given | documented |

## Messages

### Transmitted

| ID | Message | Function | Tag |
|---|---|---|---|
| T1 | Note on/off | each track's steps, while running, when note send is on | documented |
| T2 | Control change | the panel's knobs, when CC send is on | documented |
| T3 | Clock | while running, when clock send is on; with clock thru on, incoming clock is passed on | documented |
| T4 | Song Position Pointer, program change | named among the data sent at MIDI Out | documented |
| T5 | SysEx bank dump | Shift + step 9 (Dump Patt Bnk) in Play mode, stopped: the current bank; the step lights show progress | documented |

### Received

| ID | Message | Function | Tag |
|---|---|---|---|
| R1 | Note on/off | plays the instrument learned for that note and channel, with velocity | documented |
| R2 | Control change | the sound parameters (table below) | documented |
| R3 | Clock, start, continue, stop | when clock receive is on | documented |
| R4 | Song Position Pointer | listed as received | documented |
| R5 | Program change 0–63 | listed as received; 64 values for 64 patterns, so presumably a pattern change | documented; the meaning inferred |
| R6 | SysEx bank dump | any time the sequencer is stopped in Play mode, with no arming: **overwrites the selected bank** | documented |

### Controllers

All rows: documented (manual p. 38), on the instrument's learned channel.

| ID | Instrument | Parameter: CC |
|---|---|---|
| CC1 | BD | attack 2, decay 64, pitch 65, tune 3, noise 4, noise decay 5, drive 6, attack transient 66 |
| CC2 | SD | tune 11, noise 13, noise decay 67, attack transient 70, decay tone 71 |
| CC3 | CP | decay 75, filter 18, attack 76, attack transient 77 |
| CC4 | TT | tune 19, decay 20, attack transient 78, attack 79, pitch 82, pan 73 |
| CC5 | SP1 | tune 84, decay 85, sample select 86 and 87, attack 88 |
| CC6 | SP2 | tune 89, decay 90, sample select 91 and 92, attack 93 |

## Where the unit differs from the documents

Nothing was tried on a unit.

| ID | Point | Tag |
|---|---|---|
| X1 | The manual gives no default note numbers: they come only from MIDI learn | documented (absence) |
| X2 | Rim shot has no controllers in the list, though it has a level knob | documented |
| X3 | The manual gives no way to load samples; MFB's sample tool, which needs OS 1.6 or later, does it by SysEx ([francoisromain/tanzmaus-specs](https://github.com/francoisromain/tanzmaus-specs/blob/main/sysex.md)) | documented (absence); reported |
