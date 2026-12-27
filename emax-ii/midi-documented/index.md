# Emax II: documented MIDI implementation

What E-mu documents for the Emax II, restated. E-mu's chart lists SysEx as implemented and refers to separate documentation;
that document was not found, so SysEx is on [midi-undocumented.md](https://wiki.jamtronix.com/emax-ii/midi-undocumented/index.md).

## Sources

The Emax II operation manual (1989): its appendix chart, the Preset Definition MIDI function and the Master Special
MIDI functions ([appendix](https://synth-diy.org/yg-archives2/raw/emax/files/18_Emax-II-manual/1_14-Appendix.pdf),
[Master](https://synth-diy.org/yg-archives2/raw/emax/files/18_Emax-II-manual/11_06-Master.pdf),
[introduction](https://synth-diy.org/yg-archives2/raw/emax/files/18_Emax-II-manual/16_01-Intro.pdf)). Details in [sources.md](https://wiki.jamtronix.com/emax-ii/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Ports | MIDI In; one MIDI Out/Thru socket, switched between echoing the input and sending the unit's own data | documented |
| N2 | Channel | each preset has its own channel; Master Special 2 can set one channel for the whole unit | documented |
| N3 | Supermode | all 16 channels at once, each playing the preset given to that sequencer track; the preset's notes and wheels setting still applies | documented |
| N4 | Overflow | notes the unit cannot play go out MIDI, so a second Emax II can add 16 voices | documented |
| N5 | Bank load by program change | Master Special 2 names a preset number; a program change to it means the next program change picks a hard-disk bank | documented |
| N6 | Bank select | not obeyed: banks are reached by the program-change pair above | reported ([Sound On Sound, Jul 1998](https://www.soundonsound.com/reviews/emu-systems-emax-ii-retrozone)) |
| N7 | Sample dump | the MIDI Sample Dump Standard, stereo samples included | reported ([Music Technology, Feb 1990](https://www.muzines.co.uk/articles/e-mu-systems-emax-ii/300)) |
| N8 | SysEx | implemented both ways; E-mu supplied the document on request. No copy has been found; owners use the first Emax's document, whose voice-parameter edit works on an Emax II (reported: [Emax users' group, Oct 2003](https://synth-diy.org/yg-archives2/group/emax/thread/1567/)) | documented; reported |

## Messages

| ID | Message | Sent | Received | Notes | Tag |
|---|---|---|---|---|---|
| D1 | Note on, off | yes | yes | keys 21 to 108 | documented |
| D2 | Poly pressure | no | no | | documented |
| D3 | Control change | yes | yes | controllers 0 to 31, routed by each preset's realtime controls | documented |
| D4 | Sustain (64) | yes | yes | | documented |
| D5 | Program change | yes | yes | 0 to 99 | documented |
| D6 | Channel pressure | no | yes | | documented |
| D7 | Pitch bend | yes | yes | | documented |
| D8 | Local control, all notes off | no | yes | | documented |
| D9 | Omni, mono, poly mode | no | no | | documented |
| D10 | Song position | no | no | | documented |
| D11 | Song select | yes | yes | | documented |
| D12 | Tune request, active sensing, reset | no | no | | documented |
| D13 | Clock | yes | yes | the sequencer and arpeggiator follow MIDI clock when chosen as the clock source | documented |
| D14 | Start | yes | yes | | documented |
| D15 | Continue | no | no | | documented |
| D16 | SysEx | yes | yes | see N8 | documented |

The chart has no row for Stop.

## Where the unit differs from the documents

Nothing was tried on a unit. The manual's MIDI Analyzer (Master Special 5) shows incoming and outgoing messages but
leaves out SysEx and active sensing (documented).
