# Akai S612: documented MIDI implementation

What Akai documents, restated in our own words. Nothing here was tried on a unit.

## Sources

| ID | Document | Used for | Tag |
|---|---|---|---|
| R1 | S612 owner's manual, [Internet Archive](https://archive.org/details/synthmanual-akai-S612ownersmanual): MIDI and MIDI-mode pages, the sockets, the implementation chart | everything below | documented |

The scan's chart is hard to read; rows that rest on it say so. Details in [sources.md](https://wiki.jamtronix.com/s612/sources/index.md).

## Conventions

| ID | Item | Rule | Tag |
|---|---|---|---|
| V1 | Channels | receives on 1 to 9, or omni; the MIDI CH digit shows the channel, 0 for omni | documented |
| V2 | At power-on | omni on, poly | documented |
| V3 | Activity | the MIDI CH digit brightens briefly when a message for it arrives | documented |
| V4 | Sending | MIDI OUT is described as the socket for sending system exclusive data to other equipment; what is sent is not described | documented |

## Messages

| ID | Message | Received | Tag |
|---|---|---|---|
| C1 | Note on, off, velocity | yes; notes 36 to 96 by the chart | documented |
| C2 | Sustain (CC 64) | yes | documented |
| C3 | Pitch bend | yes | documented |
| C4 | Modulation wheel (CC 1) | yes: vibrato | documented |
| C5 | Mono and poly mode messages | yes | documented |
| C6 | System exclusive | listed among the received messages; no format given | documented |
| C7 | Program change, aftertouch, clock, song position | no, by the chart | documented (chart) |
| C8 | A note before sampling | the key last played sets the rate and length: C2 4 kHz 8 s, C3 8 kHz 4 s, C4 16 kHz 2 s, C5 32 kHz 1 s; with no key since power-on, C4 | documented |
| C9 | Key transpose | the key played after pressing KEY TRANSPOSE sounds the sample at its recorded pitch; it is stored with the sample | documented |

### MIDI modes

| ID | Mode | What it does | Tag |
|---|---|---|---|
| N1 | omni on, poly | any channel, six voices; chosen at power-on | documented |
| N2 | omni on, mono | any channel, one voice | documented |
| N3 | omni off, poly | the set channel, six voices | documented |
| N4 | omni off, mono | one voice per channel 1–9; the chosen channel's voice also goes to the VOICE OUT socket | documented |

## Where the unit differs from the documents

Nothing was tried on a unit. A tutorial on Akai sample dumps includes the S612, suggesting it takes part in them
(reported: [Espen Kraft, via matrixsynth](https://www.matrixsynth.com/2022/05/akai-s700-s900-midi-sample-dumps.html));
what it can send or receive is not described in the manual read.
