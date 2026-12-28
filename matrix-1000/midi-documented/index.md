# Oberheim Matrix-1000: documented MIDI implementation

What Oberheim documents, restated in our own words. Nothing was tried on a unit.

## Sources

Oberheim, Matrix-1000 owner's manual, second edition, July 1988, chapter 5 (MIDI summary) and the data dump and
extended function pages ([Audiofanzine scan](https://medias.audiofanzine.com/files/oberheim-matrix-1000-om-2nd-edition-uk-ocr-472950.pdf)).
The manual refers to a separate Matrix-6 MIDI specification for the split format. Details in [sources.md](https://wiki.jamtronix.com/matrix-1000/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Header | `F0 10 06 op …  F7`: 10 Oberheim, 06 the Matrix-6, 6R and 1000 | documented |
| N2 | Packing | data bytes go out as two nibbles, low first; the checksum is the sum of the unpacked bytes, masked to 7 bits | documented |
| N3 | Signed values | sign-extended from bit 6 into bit 7, except parameter 121 (VCF frequency); the sender range-checks | documented |
| N4 | Pacing | at least 10 ms between patches sent to it; it sends whole banks with 10 ms gaps | documented |
| N5 | Channel | Basic Channel 1–16, OMNI (shown `on`), or MONO G1–G9: voice n on channel base+n−1; set on the panel only, the mode can also come by MIDI | documented |
| N6 | Memory Protect | Extended Function 6: when on, patch dumps and patch copies into RAM are ignored | documented |

## Messages

### Channel and system messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| C1 | Note on, note off | with release velocity | ch. 5 | documented |
| C2 | Control change 0–121 | any; the active list is in C9–C16 | ch. 5 | documented |
| C3 | Program change | patch 0–99 of the bank with Bank Lock on; 000–127 with it off; received in every panel mode | ch. 2 | documented |
| C4 | Program change while CC 1 is past half, or with CC 31 | taken as a **bank number** 0–9, and Bank Lock is turned on | ch. 2 | documented |
| C5 | Pitch bend | range by Extended Function 8 or RPN 0 | ch. 5 | documented |
| C6 | Mode messages | reset all controllers, all notes off, omni off, omni on, mono on (06 voices), mono off | ch. 5 | documented |
| C7 | Active Sensing | recognised | ch. 5 | documented |
| C8 | CC 1, 2 | Lever 2 (vibrato), Lever 3 (breath) | ch. 5 | documented |
| C9 | CC 4 | Pedal 1, reassignable 0–121 by Extended Function 4; set to 7, it replaces MIDI volume | ch. 4 | documented |
| C10 | CC 7 | volume; inverted by Extended Function 3 | ch. 4 | documented |
| C11 | CC 64 | sustain (Pedal 2) | ch. 5 | documented |
| C12 | CC 6, 96, 97 | data entry, increment, decrement | ch. 5 | documented |
| C13 | CC 98, 99 | NRPN: any patch parameter by its panel parameter number; data entry is offset by 40 so negatives can be sent | ch. 5 | documented |
| C14 | CC 100, 101 | RPN 0 bend range, 1 fine tune in 128ths of a semitone, 2 transpose | ch. 5 | documented |
| C15 | Matrix buses | only by SysEx (B8), not by NRPN | ch. 5 | documented |

### SysEx

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| B1 | `F0 10 06 01 nn <268 nibbles> cs F7` | single patch into number nn of the **current bank**, stored at once; recalled if it is the patch playing. 275 bytes | ch. 5 | documented |
| B2 | `F0 10 06 02 …` | a Matrix-6 split (36 data bytes); 50 dummies follow a request for all | ch. 5 | documented |
| B3 | `F0 10 06 03 03 <344 nibbles> cs F7` | global (master) parameters; 03 is the version byte for the Matrix-1000. 351 bytes | ch. 5 | documented |
| B4 | `F0 10 06 04 tt nn F7` | request: tt 0 all patches of the current bank and the globals, 1 patch nn, 3 the globals, 4 the edit buffer | ch. 5 | documented |
| B5 | `F0 10 06 06 pp vv F7` | remote parameter edit: patch parameter pp 0–99 to value vv | ch. 5 | documented |
| B6 | `F0 10 06 07 nn id F7` | group mode: nn units (2–6), id 0 master or 1–5 slave; the unit passes it on with id+1 | ch. 5 | documented; **not acted on by 1.11**, only passed on unchanged ([X1](https://wiki.jamtronix.com/matrix-1000/midi-undocumented/index.md#X1), code) |
| B7 | `F0 10 06 0A bb F7` | select bank bb 0–9 and turn Bank Lock on | ch. 5 | documented |
| B8 | `F0 10 06 0B pp ss vv dd F7` | one matrix modulation bus pp 0–9: source ss (0 deletes), signed amount vv, destination dd (0 deletes) | ch. 5 | documented |
| B9 | `F0 10 06 0C F7` | Bank Lock off | ch. 5 | documented |
| B10 | `F0 10 06 0D 00 <268 nibbles> cs F7` | single patch into the edit buffer | ch. 5 | documented |
| B11 | `F0 10 06 0E nn bb id F7` | store the edit buffer as patch nn of bank bb; id 0 without group mode, the unit's ID in group mode, 7F any unit | ch. 5 | documented |
| B12 | `F0 7F id 02 01 ch xx xx xx xx bl bh F7` | bank select in a universal-style message: id 7F or the unit ID 0–5, four don't-care bytes, bank 0–9 | ch. 5 | documented |
| B13 | `F0 7E ch 06 01 F7` | Identity Request; ch 7F any, or the basic channel 0–15 | ch. 5 | documented |
| B14 | `F0 7E ch 06 02 10 06 00 02 00 r0 r1 r2 r3 F7` | Identity Reply: Oberheim, family 06, member 02 (Matrix-1000), version as four right-justified ASCII characters (1.10 is `20 31 31 30`) | ch. 5 | documented; in 1.11 the version is a space and the EPROM's first three bytes ([H7](https://wiki.jamtronix.com/matrix-1000/midi-undocumented/index.md#H7), code) |

### Panel dumps

| ID | Data Dump | Sends | Tag |
|---|---|---|---|
| P1 | 0, `0db` | the 100 patches of the current bank | documented |
| P2 | 1, `1do` | the current patch | documented |
| P3 | 2, `2dA` | RAM patches 000–199; a receiving Matrix-1000 is left on bank 1 with Bank Lock on | documented |

## Where the unit differs from the documents

Nothing was tried on a unit. Others report:

| ID | Difference | Tag |
|---|---|---|
| E1 | NRPN parameter addressing and NRPN increment and decrement do not work as documented in Oberheim's builds; GliGli's 1.16 and Tauntek's 1.20 fix them | reported ([GliGli](https://gliglisynth.blogspot.com/2014/11/matrix-1000-rom-only-upgrade-v116.html), [Tauntek](http://www.tauntek.com/Matrix1000Firmware.htm)) |
| E2 | Keyboard mode 3, reassign with rob, behaves as plain reassign in every version Tauntek examined | reported ([Tauntek](http://www.tauntek.com/Matrix1000Firmware.htm)) |
| E3 | A burst of parameter changes stalls voice updating for a second or more on Oberheim's builds | reported ([Tauntek code notes](http://www.tauntek.com/codeinfo.txt)) |
| E4 | Envelope 1 sustain changed by SysEx is ignored before 1.16 | reported ([Stereoping addendum](https://cdn.shopify.com/s/files/1/0024/2352/1341/files/Stereoping_1016R_Manual_Addendum_Oberheim_Matrix.pdf)) |
| E5 | Matrix-6 and 6R units with 2.13 or earlier can send a whole bank faster than the Matrix-1000 takes it | documented |
