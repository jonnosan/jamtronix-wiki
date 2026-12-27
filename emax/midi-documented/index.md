# Emax: documented MIDI implementation

What E-mu documents, restated in our own words.

## Sources

E-mu's MIDI implementation chart dated 16 December 1986, printed in the [Emax owner's manual, version 2.0](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)
and in the [Emax service manual](https://archive.org/details/e-mu_systems_emax_service_manual_searchable) (1987); the
owner's manual's MIDI set-up, Supermode and Special pages; and [E-mu's Emax MIDI and RS-422 specs](https://synth-diy.org/yg-archives2/raw/emax/files/32_EmaxMIDI.pdf) (software 3.0, 16 Dec 1986), which E-mu gave
out on request and an owner later shared in the Emax users' group. Details in [sources.md](https://wiki.jamtronix.com/emax/sources/index.md).

## Conventions

| ID | Item | Value | Source | Tag |
|---|---|---|---|---|
| N1 | Settings per preset | basic channel 1–16; MIDI out or thru on the one out socket; omni or poly; program change on or off; start and stop on or off; local control | [owner's manual, Preset Definition 7](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf) | documented |
| N2 | Thru | there is no thru socket: the out socket is switched by software to echo the input | [service manual](https://archive.org/details/e-mu_systems_emax_service_manual_searchable) | documented |
| N3 | Mode messages | omni, mono and poly messages are not obeyed; each turns all notes off | [chart](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf) | documented |
| N4 | SysEx | sent and received; covers front-panel controls, machine status and MMA sample dump; over MIDI or the RS-422 port; the command set is in [SysEx](#sysex) below | [service manual](https://archive.org/details/e-mu_systems_emax_service_manual_searchable) | documented |
| N5 | RS-422 | 500 kbaud, differential, on a 9-pin D; it shares the serial chip with MIDI, and a select line keeps MIDI off it | [service manual](https://archive.org/details/e-mu_systems_emax_service_manual_searchable) | documented |

## Messages

From the chart of 16 Dec 1986.

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| D1 | Note on and off | keys 21 to 108 (A1 to C7), sent and received | [chart](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf) | documented |
| D2 | Polyphonic pressure | neither sent nor received | [chart](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf) | documented |
| D3 | Control change 0–31 | sent and received; each preset's six real-time sources (two wheels, pressure, pedal, MIDI A, MIDI B) can be given any of them | [chart](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf); [service manual](https://archive.org/details/e-mu_systems_emax_service_manual_searchable) | documented |
| D4 | Sustain, controller 64 | sent and received | [chart](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf) | documented |
| D5 | Program change 0–99 | sent and received: preset number | [chart](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf) | documented |
| D6 | Channel pressure, pitch bend | sent and received | [chart](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf) | documented |
| D7 | Local control, all notes off | received only | [chart](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf) | documented |
| D8 | Song select | sent and received | [chart](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf) | documented |
| D9 | Song position pointer, continue, tune request, active sensing | not implemented | [chart](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf) | documented |
| D10 | Clock, start, stop | sent and received; the sequencer follows MIDI clock when its clock source is set to MIDI, and start and stop only when the preset allows | [chart](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf); [owner's manual](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf) | documented |
| D11 | System exclusive | sent and received; E-mu's command set is in [SysEx](#sysex) below | [chart](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf) | documented |

### Modes and functions

| ID | Item | What it does | Source | Tag |
|---|---|---|---|---|
| D12 | Supermode | the same as poly mode on all 16 channels at once: channel 1 plays sequencer preset 1, and so on, and records to that track; nothing incoming is echoed. The preset's notes-and-wheels flag still decides what is accepted | [service manual](https://archive.org/details/e-mu_systems_emax_service_manual_searchable); [owner's manual](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf) | documented |
| D13 | MIDI Overflow (Special 2) | notes past the eighth go out of MIDI to a second Emax, for 16 voices | [owner's manual](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf) | documented |
| D14 | MIDI Analyzer (Special 6) | shows what comes in or goes out, except SysEx and active sensing | [owner's manual](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf) | documented |
| D15 | Sequencer transmit | each track sends on the basic channel of its sequencer preset | [service manual](https://archive.org/details/e-mu_systems_emax_service_manual_searchable) | documented |
| D16 | Clock in socket | 24, 48 or 96 pulses to the quarter note, at least 1 ms wide, 1–5 V; clock out at 24, a 5 V pulse of about 6 ms | [service manual](https://archive.org/details/e-mu_systems_emax_service_manual_searchable) | documented |
| D17 | Sample Dump Standard (SE software) | samples can be taken from another sampler by the MIDI Sample Dump Standard | [Music Technology, Jun 1988](https://www.muzines.co.uk/articles/e-mu-emax-se-hd/1103) | reported |
| D19 | SE: MIDI Master (Master, Special 2) | a global channel that puts the unit in poly mode on it, overriding the presets (Supermode still wins; off hands control back to the presets); overflow on or off; on HD units an HD bank key preset | [Emax SE update manual](https://archive.org/details/emax-se-update-manual-rev-c) | documented |
| D20 | SE: load an HD bank by MIDI | set the key preset (00–99); program change to the key preset, then a second program change, loads that bank from the hard disk; 00 loads from floppy; an invalid number returns to normal preset changes | [Emax SE update manual](https://archive.org/details/emax-se-update-manual-rev-c) | documented |
| D21 | SE: other MIDI changes | program change receive on or off per preset; the rack arpeggiates notes received over MIDI; overflow chains any number of units; Sample Dump fixed for SP-1200 files; Performer no longer loses the first notes | [Emax SE update manual](https://archive.org/details/emax-se-update-manual-rev-c) | documented |
| D18 | Program change on an SE HD | can load a whole bank from the hard disk, in a few seconds | [Music Technology, Jun 1988](https://www.muzines.co.uk/articles/e-mu-emax-se-hd/1103) | reported |

### SysEx

From [E-mu's Emax MIDI and RS-422 specs](https://synth-diy.org/yg-archives2/raw/emax/files/32_EmaxMIDI.pdf), restated. The same command set is set out, with the messages a third-party editor sends, on the
[Emax II's undocumented MIDI page](https://wiki.jamtronix.com/emax-ii/midi-undocumented/index.md).

| ID | Command | Function | Tag |
|---|---|---|---|
| S1 | `F0 18 02 cc … F7` | every message: E-mu's ID `18`, the Emax's product byte `02`, then the command `cc` | documented |
| S2 | `00`–`08` | requests: voice parameter, preset parameter, machine status (current preset, tune, Supermode, overflow, clock source, free memory, the 16-character software version), sample info, crossfade, primary and secondary voice maps, one sample sent fast, ready | documented |
| S3 | `30`–`38` | the replies to S2 | documented |
| S4 | `10` | load a bank from disk | documented |
| S5 | `11`–`14` | get a voice from another preset; edit an assignment, a voice map, a crossfade | documented |
| S6 | `15`, `16`, `17` | create preset (overwrites one that exists), **erase preset**, copy preset | documented |
| S7 | `18`, `19` | accept or replace a sample sent fast: over RS-422 the link switches to 500 kbaud for the transfer | documented |
| S8 | `1A`, `1B`, `1C` | change a voice parameter, a preset parameter, sample info (rate, loops, direction) | documented |
| S9 | `1D` | **erase all**: presets, sequences, samples | documented |
| S10 | `1E` | change the current preset, ignoring the MIDI channel settings | documented |
| S11 | `1F`, `20` | shorten or lengthen a sample | documented |
| S12 | `21` | sample-dump handshake time-out, 0–127 s (4 s by default) | documented |
| S13 | `22` | change master tune, Supermode, overflow, clock source | documented |

The unit checks no value ranges and answers a slow command with a Ready message (`38`) when done (documented). None of
the commands presses a key or reads the display: "front-panel controls" in the service manual means the parameters
behind the panel (inferred, from the command list).

## Where the unit differs from the documents

Nothing was tried on a unit. One report differs from the chart:

| ID | The chart | Report | Tag |
|---|---|---|---|
| X1 | song position pointer not implemented | the sequencer was started from random bars by song pointers from a Fostex 4050 in a review | reported ([Music Technology, Jan 1987](https://www.muzines.co.uk/articles/e-mu-emax-sampler/226)) |
| X2 | no published chart | a reviewer in January 1987 found no chart; the one in the owner's manual is dated December 1986 | reported ([Music Technology, Jan 1987](https://www.muzines.co.uk/articles/e-mu-emax-sampler/226)); documented |
