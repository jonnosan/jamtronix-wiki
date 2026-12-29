# Oberheim Xpander and Matrix-12: file and filesystem formats

What user data the units store and how. The program images are in [boot-and-firmware.md](https://wiki.jamtronix.com/xpander/boot-and-firmware/index.md); how
a patch travels over MIDI is in [midi-documented.md](https://wiki.jamtronix.com/xpander/midi-documented/index.md).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Battery RAM (three 6264s on the Xpander) | 100 single and 100 multi patches, the program chain, the global (master) settings, the MIDI settings and the auto-tune corrections | the program | documented |
| M2 | Cassette tape | the patches, the chain and the global settings (on the Matrix-12 the MIDI settings too); loads of all, one (renumbered), singles, multis, the chain or the global settings | Master page, CASS | documented |
| M3 | MIDI | single and multi patches as SysEx dumps | see [midi-documented.md](https://wiki.jamtronix.com/xpander/midi-documented/index.md#sysex) | documented |

The basic patch OBERHEIM is fixed in the program and cannot be erased (documented).

## Formats

### Cassette

Saved in order: single patches, multi patches, the chain, the global data; about two minutes for everything. Each
patch is checked as it loads, and a bad one leaves the patch in memory as it was. A tape from another device, or at
the wrong speed, is named as such (documented: Xpander owner's manual). The Matrix-12 also refuses a tape made on a
newer software version (documented: Matrix-12 owner's manual). The tape encoding is not decoded.

### Single patch

As SysEx, a single patch is 399 bytes: the 6-byte header `F0 10 02 01 00 pp`, 196 values each sent as two bytes
([N4](https://wiki.jamtronix.com/xpander/midi-documented/index.md#N4)), and `F7`. The 196 values hold, in order, the two VCOs, the VCF and VCA, FM and lag,
five LFOs, five envelopes, three tracking generators (five points each), four ramps, twenty modulation routings and
an 8-character name. Unused bits may be set in a dump and should be masked (reported: [xplorer2716's header and
viewer](https://github.com/xplorer2716/OberheimXpanderMidiSpec), from Oberheim's bulk format).

### Multi patch

Sent with type 1 (device `04` on the Matrix-12). Its layout (per-voice patch numbers, transpose, volume, pan, detune,
voice assignment and zones) is sketched but not finished in the same transcription (reported:
[xplorer2716/OberheimXpanderMidiSpec](https://github.com/xplorer2716/OberheimXpanderMidiSpec)); its byte count is
not stated.
