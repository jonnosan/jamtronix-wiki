# Kawai XD-5: file and filesystem formats

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | battery-backed internal memory | 64 single patches (banks A–D × 16), 16 kits, 16 output patches, the SYSTEM settings | panel; SysEx | documented |
| M2 | DC-16 memory card | the same set of patches; SAVE copies all internal patches to it, LOAD copies it all back over the internal ones; FORMAT erases it; the card has a protect setting | WRITE pages | documented |
| M3 | wave ROM | the 256 waves | read only | documented |

Internal kits use only internal singles and card kits only card singles; a kit points at its singles by number, so
editing a single changes every kit that uses it (documented).

## Formats

Not decoded: the manual gives no byte layouts. Kawai publishes the factory banks as SysEx
([Kawai US](https://kawaius.com/faq/what-downloads-are-available-for-other-kawai-legacy-digital-instruments-xd-5-z1000-gb-drp-r50)),
which would be the starting point.

### What each patch holds

| ID | Item | Fields | Tag |
|---|---|---|---|
| R1 | Single | volume, output patch, submix, 10-character name; source mode, AM, poly mode; auto bend; per source: delay, velocity curve, wave, key track, coarse, fine, fixed key, DCA envelope and modulation, DCF cutoff, resonance, envelope | documented |
| R2 | Kit | volume, output patch, 10-character name; per key A-1 to C7 (88): single, pitch, tune, level, submix | documented |
| R3 | Output | for submixes A–H: pan or individual output | documented |
