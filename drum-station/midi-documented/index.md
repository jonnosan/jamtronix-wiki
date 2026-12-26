# Novation Drum Station: documented MIDI implementation

What Novation documents, restated in our own words. Everything here is **documented** unless a row says otherwise;
what was tried on a unit is in the last section.

## Sources

The D-Station owner's manual (version 1.1, 2002; its MIDI chart is dated 10 May 1996) and the May 1996 addendum to
the first manual (details in [sources.md](https://wiki.jamtronix.com/drum-station/sources/index.md)). Page numbers are the manual's printed ones.

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | Ports | 5-pin DIN IN, OUT and THRU; DIN Sync out (24 ppqn) | documented |
| C2 | Channels | one receive and one transmit channel, 1–16 each, set from the panel and kept over power-off. Mode 4 (omni off, mono) | documented |
| C3 | Kits | both kits (TR-808 and TR-909) always play from MIDI; the panel's kit buttons only choose which one the knobs edit | documented |
| C4 | SysEx | voice parameters, sent and received; **no format is given** | documented |
| C5 | Polyphony | 8 notes (the addendum, which corrects the first manual's figure) | documented |

## Messages

### Notes

A per-program setting (Utility 5, "Gn") chooses which kit sits on the General MIDI notes 36–51; the other kit
moves to notes 24–34. The 808-only sounds keep their notes. Velocity 1–127 is received; nothing is sent as notes.

| ID | Note | Gn = 808 | Gn = 909 | Tag |
|---|---|---|---|---|
| N1 | 24 | 909 bass drum | 808 bass drum | documented |
| N2 | 25 | 909 rim shot | 808 rim shot | documented |
| N3 | 26 | 909 snare | 808 snare | documented |
| N4 | 27 | 909 hand clap | 808 hand clap | documented |
| N5 | 28 | 909 low tom | 808 low tom | documented |
| N6 | 29 | 909 mid tom | 808 mid tom | documented |
| N7 | 30 | 909 closed hat | 808 closed hat | documented |
| N8 | 31 | 909 high tom | 808 high tom | documented |
| N9 | 32 | 909 crash | 808 crash | documented |
| N10 | 33 | 909 ride | 909 ride | documented |
| N11 | 34 | 909 open hat | 909 open hat as printed; most likely a misprint for the 808 open hat, which otherwise can't be played in this setting | documented; inferred (the misprint) |
| N12 | 36 | 808 bass drum | 909 bass drum | documented |
| N13 | 37 | 808 rim shot | 909 rim shot | documented |
| N14 | 38, 40 | 808 snare | 909 snare | documented |
| N15 | 39 | 808 hand clap | 909 hand clap | documented |
| N16 | 41, 43 | 808 low tom | 909 low tom | documented (the addendum corrects 45 to 41 and 43) |
| N17 | 42, 44 | 808 closed hat | 909 closed hat | documented |
| N18 | 45, 47 | 808 mid tom | 909 mid tom | documented |
| N19 | 46 | 808 open hat | 909 open hat | documented |
| N20 | 48, 50 | 808 high tom | 909 high tom | documented |
| N21 | 49 | 808 crash | 909 crash | documented |
| N22 | 51 | 909 ride (there is no 808 ride) | 909 ride | documented |
| N23 | 56 | 808 cowbell | 808 cowbell | documented |
| N24 | 62, 63, 64 | 808 high, mid, low conga | same | documented |
| N25 | 70 | 808 maracas | same | documented |
| N26 | 75 | 808 claves | same | documented |

| ID | Feature | What it does | Tag |
|---|---|---|---|
| N27 | Assign banks (Utility 7) | four one-octave note ranges, each playing one chosen drum chromatically around the middle of the range: A = notes 12–23, B = 84–95, C = 96–107, D = 108–120 | documented |
| N28 | Note Off (Utility 4) | ignored by default; per drum it can be set to cut the sound when the note ends | documented |
| N29 | Velocity routing (Utility 3) | per drum, velocity can be fixed at 100, or sent to Tune, Tone, Attack, Decay or Snappy in place of that knob's CC; transmitted CCs are unaffected | documented |

### Control change

Every sound-editing knob except the per-drum Level knobs sends and receives a CC on the transmit/receive channel.
Front Cut, Pan and Distortion have no knob and are set by CC (or in Utility mode). CC 7 is master volume and
overrides the VOLUME knob, so a CC 7 of 0 silences the unit; CC 1 is not used.

TR-808 kit:

| ID | Sound | Front cut | Pan | Distortion | Tune | Tone | Decay | Snappy | Tag |
|---|---|---|---|---|---|---|---|---|---|
| K1 | Bass drum | 20 | 21 | 22 | 23 | 24 | 25 | | documented |
| K2 | Snare | 26 | 27 | 28 | 29 | 30 | | 31 | documented |
| K3 | Low tom | 32 | 33 | 34 | 35 | | 36 | | documented |
| K4 | Mid tom | 37 | 38 | 39 | 40 | | 41 | | documented |
| K5 | High tom | 42 | 43 | 44 | 45 | | 46 | | documented |
| K6 | Rim shot | | 47 | | 48 | | | | documented |
| K7 | Hand clap | | 49 | | 50 | | | | documented |
| K8 | Cowbell | | 51 | 52 | 53 | | | | documented |
| K9 | Closed hat | | 54 | | 55 | | 56 | | documented |
| K10 | Open hat | | 57 | | 58 | | 59 | | documented |
| K11 | Crash | | 60 | | | 61 | 62 | | documented |
| K12 | Low conga | | 63 | 64 | 65 | | | | documented |
| K13 | Mid conga | | 66 | 67 | 68 | | | | documented |
| K14 | High conga | | 69 | 70 | 71 | | | | documented |
| K15 | Maracas | | 72 | | 73 | | | | documented |
| K16 | Claves | | 74 | | 75 | | | | documented |

TR-909 kit (the bass drum's second knob is Attack, the snare's is Tone):

| ID | Sound | Front cut | Pan | Distortion | Tune | Attack / Tone | Decay | Snappy | Tag |
|---|---|---|---|---|---|---|---|---|---|
| K17 | Bass drum | 105 | 106 | 107 | 76 | 77 | 78 | | documented |
| K18 | Snare | 108 | 109 | 110 | 79 | 80 | | 81 | documented |
| K19 | Low tom | 82 | 83 | 84 | 85 | | 86 | | documented |
| K20 | Mid tom | 87 | 88 | 89 | 90 | | 91 | | documented |
| K21 | High tom | 92 | 93 | 94 | 95 | | 96 | | documented |
| K22 | Rim shot | | 97 | | 98 | | | | documented |
| K23 | Hand clap | | 99 | | 100 | | | | documented |
| K24 | Closed hat | | 111 | 101 | 102 | | 103 | | documented |
| K25 | Open hat | | 112 | | 104 | | 113 | | documented |
| K26 | Crash | | 114 | | 115 | | 116 | | documented |
| K27 | Ride | | 117 | | 118 | | 119 | | documented |

CCs 105–112 match the filter and envelope CCs of Novation's Bass Station, so a Bass Station's knobs can drive those
909 settings (documented, the manual and the addendum). The addendum also says CCs are fixed to their parameters and
cannot be reassigned. Panel ranges: Front Cut 0–99 ms, Distortion off–15; how a 0–127 CC maps onto them is not
stated.

### Program change, SysEx and system messages

| ID | Message | Function | Tag |
|---|---|---|---|
| P1 | Program change 0–39 | selects programs 00–39, sent and received. 00–24 are factory (read-only), 25–39 user. The manual tells users of 1-based sequencers to send the displayed number plus one | documented |
| P2 | SysEx, single program (`SS`) | sent from Save mode: the program selected, with any unsaved edits | documented |
| P3 | SysEx, all programs (`SA`) | sent from Save mode: every program plus the MIDI receive and transmit channels | documented |
| P4 | SysEx received | with WRITE on Enable, a single program overwrites the selected program and an all-programs dump overwrites everything; with WRITE on Protect a single program lands in the edit buffer (EDIT lit) and an all-programs dump is refused (the display flashes) | documented |
| P5 | Clock, Start, Stop, Continue | received; used only to drive the DIN Sync output. The unit has no sequencer | documented |
| P6 | Clock sent | no (chart) | documented |
| P7 | Not recognised | aftertouch, pitch bend, Local, All Notes Off, Active Sensing, Reset | documented |
| P8 | Demo | the factory demo sends a bass part on MIDI channel 1 from MIDI OUT, meant for a Bass Station | documented |

## Where the unit differs from the documents

| ID | Item | What happens | Tag |
|---|---|---|---|
| X1 | Controllers in a burst | several sent back to back are **dropped**: of 27 pan messages in one burst, some drums kept their old pan. Sent 20 ms apart, all arrived | measured 12 Dec 2026 |
| X2 | Pan | 64 is centre; 0 and 127 are hard left and right, about 48 dB down on the far side | measured 12 Dec 2026 |
| X3 | Write lamp | blinks all the time the WRITE switch is on Enable | measured 25 Dec 2026 |
| X4 | All-programs dump sent to the unit in one message | through one USB MIDI interface about half of the 4104 bytes arrived; the unit stored the shifted rest and then played and answered nothing until switched off and on. The unit gives no sign that a dump was incomplete, so keep a good copy and compare after a restore | measured 26 Dec 2026 (one interface; the loss is probably the interface's) |
| X5 | Program change above 39 | the unit goes to program 39 | code; measured 25 Dec 2026 |

Within the documents: the percussion map's note 34 entry (N11) is most likely a misprint, and the Output Set table
lists individual output 4 twice (inferred).
