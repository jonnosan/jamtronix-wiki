# Fairlight Voicetracker VT-5: documented MIDI implementation

No Fairlight document for the Voicetracker was found online: no owner's manual, MIDI chart or service manual. Owners
hold paper copies (reported: [MATRIXSYNTH, 2012](https://www.matrixsynth.com/2012/02/fairlight-voicetracker-vt-5.html),
a sale that included the service and operating manuals). Until one is found, the rows below are what a review and
an owner's page say the unit does over MIDI; none is from a maker's document, so none is tagged documented.

## Sources

| ID | Document | Date | Tag |
|---|---|---|---|
| R1 | Paul Fishman, "Fairlight Voicetracker", International Musician & Recording World ([muzines](https://www.muzines.co.uk/articles/fairlight-voicetracker/6845)) | June 1986 | reported |
| R2 | Greg Holmes, Fairlight Voicetracker page, with notes from the project manager ([ghservices.com](https://ghservices.com/gregh/fairligh/voicetra.htm)) | not dated | reported |

Details in [sources.md](https://wiki.jamtronix.com/vt-5/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Ports | MIDI In, Out and Thru | reported ([Holmes](https://ghservices.com/gregh/fairligh/voicetra.htm)) |
| N2 | Channels | not known; the MIDI assignments are set on the monitor menu | reported ([IM&RW](https://www.muzines.co.uk/articles/fairlight-voicetracker/6845)) |
| N3 | SysEx | not known; Fairlight's maker ID is not given in any source found | not known |

## Messages

### Sent

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| T1 | Note on and off, with velocity | the tracked pitch, quantised to semitones or not | R2, R1 | reported ([Holmes](https://ghservices.com/gregh/fairligh/voicetra.htm)) |
| T2 | Pitch bend | the pitch between semitones, when quantising is off (glissando and bends follow) | R1, R2 | reported ([IM&RW](https://www.muzines.co.uk/articles/fairlight-voicetracker/6845)); the use of bend for it inferred |
| T3 | Controllers, numbers not known | the input's amplitude and its timbre (brightness, purity); sending them can be switched off on the Synth-MIDI function | R1, R2 | reported ([IM&RW](https://www.muzines.co.uk/articles/fairlight-voicetracker/6845)) |
| T4 | Notes of a harmony | up to seven notes in a chosen scale from the one tracked line, with six set-ups to switch between (from the harmony software, added within a year of launch) | R2 | reported ([Holmes](https://ghservices.com/gregh/fairligh/voicetra.htm)); sending them as MIDI inferred |

### Received

No source describes it; the code shows what MIDI In does ([midi-undocumented.md](https://wiki.jamtronix.com/vt-5/midi-undocumented/index.md#messages)).

## Where the unit differs from the documents

No document was found to compare with, and nothing was tried on a unit. Where the code and the review or owner's page part:

| ID | Reported | In the code | Tag |
|---|---|---|---|
| W1 | the serial port is for a computer ([Holmes](https://ghservices.com/gregh/fairligh/voicetra.htm)) | rev 8.0 uses it only to print the screen ([F8](https://wiki.jamtronix.com/vt-5/index.md#F8)) | code |
| W2 | the built-in synth is a fixed basic sound, on or off ([IM&RW](https://www.muzines.co.uk/articles/fairlight-voicetracker/6845)) | rev 8.0's synth has two programmable oscillators (single, PWM, detuned, LFO) and a filter | code |
| W3 | the controller numbers for amplitude and timbre are not given ([T3](#T3)) | they are set by the user on a page; pitch-bend ranges come as 15 presets named for synths of the time (DX7, Juno-106, ESQ-1, CZ-101, S900, Matrix-6 and others) | code |
