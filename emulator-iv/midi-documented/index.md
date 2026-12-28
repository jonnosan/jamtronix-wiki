# E-mu Emulator IV and e64: documented MIDI implementation

What E-mu documents for the Emulator IV, restated in our own words. The 1994 operation manual describes the MIDI functions but
has no implementation chart. E-mu's SysEx document (Draft #30) is for EOS 4.00 and is restated, as checked against EOS 4.62, in
[e6400/midi-documented.md](https://wiki.jamtronix.com/e6400/midi-documented/index.md).

## Sources

E-mu, *Emulator IV Operation Manual* (FI460 Rev. D, 1994); *EOS Technical Documents* (FI11039 Rev. A, 1999), its software
history; *Remote Preset Editing via MIDI SysEx*, Draft #30 (EOS 4.00, 17 Feb 1999), for the identity codes only. Details in
[sources.md](https://wiki.jamtronix.com/emulator-iv/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Ports | MIDI In, Out and Thru; the MIDI option card for the EIV's expansion slots adds a second input and 16 more channels (32 in all); the e64 has no slots | documented; reported ([Sound On Sound, July 1995](https://www.soundonsound.com/reviews/emu-systems-e64)) |
| N2 | Modes | Omni (any channel, current preset), Poly (basic channel only, current preset), Multi (each channel its own preset, the MIDI Mix screen) | documented |
| N3 | MIDI Out | sends preset changes and Sample Dump data | documented |
| N4 | Maker ID | `18` (E-mu); EOS product `21` | documented (Draft #30) |
| N5 | Identity Reply (EOS 4) | `F0 7E dd 06 02 18 01 04 mm 05 v v v v F7`: family `01 04`; member `00` = EIV, `01` = e64, `02` = E4K, `03` = e64 FX; the version as four ASCII characters | documented (Draft #30) |

## Messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| D1 | Note on/off, velocity | play the preset; velocity through one of eight curves | EIV manual | documented |
| D2 | Program change | selects the preset (in Multi, per channel); can be switched off from 2.1 | EIV manual; software history | documented |
| D3 | Controller 7, 10 | volume and pan in the MIDI Mix; pan adds to the voice's own | EIV manual | documented |
| D4 | Eight assignable controllers | any controller number, routed to any destination by a preset's cords | EIV manual | documented |
| D5 | Pitch bend, pressure | modulation sources for the cords | EIV manual | documented |
| D6 | Sample Dump Standard | send or receive one sample, 14- or 16-bit words, open loop (one cable) or closed loop (two, with handshakes); sample numbers kept, so an incoming sample replaces the one with its number; loop points kept, preset data not sent | EIV manual | documented |
| D7 | Controller 32 | in versions before 2.1 it acted as pitch bend; fixed in 2.1 | software history | documented |
| D8 | SMDI (over SCSI) | added in 2.1; sample side swapping and loop-point pops fixed in 4.10 | software history | documented |
| D9 | Computer preset editing and librarian support | among the features of EOS 3.0 | — | reported ([Sound On Sound, May 1997](https://www.soundonsound.com/reviews/emu-e4x)) |

## Where the unit differs from the documents

Nothing was tried on a unit. From the EOS 3.00b code, against E-mu's EOS 4 documents:

| ID | Item | 3.00b | Tag |
|---|---|---|---|
| W1 | Identity Request `F0 7E dd 06 01` | handled, as in 4.62; the reply's family, member and version bytes were not traced ([Q3](https://wiki.jamtronix.com/emulator-iv/midi-undocumented/index.md#Q3)) | code |
| W2 | Editor Wait `F0 18 21 dd 55 7C` | honoured; 4.62 drops it from its receive switch ([e6400](https://wiki.jamtronix.com/e6400/midi-documented/index.md#where-the-unit-differs-from-the-documents)) | code |
| W3 | The rest of the editor protocol (`55 01`–`80`) | present as in 4.62, less `55 77`; payloads not decoded again ([midi-undocumented.md](https://wiki.jamtronix.com/emulator-iv/midi-undocumented/index.md#editor-protocol-on-300b-f0-18-21-dd-55-cc-)) | code |

On EOS 4.62 the E6400 stores a received sample one word late, and other differences from the documents are listed in
[e6400/midi-documented.md](https://wiki.jamtronix.com/e6400/midi-documented/index.md#where-the-unit-differs-from-the-documents); whether 3.00b does the same is
not known.
