# Roland U-220 and U-110: undocumented MIDI

## Summary

Nothing beyond Roland's documented RQ1/DT1 set was found in the U-220 1.02 code: it builds `F0 41 dd 2B 12 … sum F7`, and no compare in it looks for the handshake bytes `43`, `45` or `4F`, so it has none (code). No screen read or key press over MIDI was found: the MIDI Monitor page (`0x4309`) draws incoming MIDI on its own display only (code). The map's undocumented corners have been filled in by others:
the U-110's patch layout ([Edisyn](https://github.com/eclab/edisyn/tree/master/edisyn/synth/rolandu110)) and the
U-220's packed patch effect bits ([Helge666/ostrich220](https://github.com/Helge666/ostrich220/blob/main/analysis/U220-HARDWARE.md)).
The U-220 1.02 image was read for the summary above ([R1](https://wiki.jamtronix.com/u-220/sources/index.md#R1)).

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | U-110 DT1 to `01 01 00` and `01 02 00` | the working patch: 256 nibbles (128 bytes, low nibble first) in two packets | reported ([Edisyn](https://github.com/eclab/edisyn/tree/master/edisyn/synth/rolandu110)) |
| U2 | U-110 DT1 to `02 00 00` + 128 × patch | a stored patch, 0–63, in two packets | reported ([Edisyn](https://github.com/eclab/edisyn/tree/master/edisyn/synth/rolandu110)) |
| U3 | U-110 RQ1 `02 00 00`, size `01 00 00` | all 64 patches at once | reported ([Edisyn](https://github.com/eclab/edisyn/tree/master/edisyn/synth/rolandu110)) |
| U4 | U-220 DT1 to `00 06 00` | the first packet of the temporary patch: its bytes 12–19 are a 64-bit word of chorus and reverb fields (chorus rate bits 0–4, reverb time 16–20, chorus type 29–31, delay feedback 43–47, reverb level 48–52, reverb type 60–62 …), which take effect on a running unit | reported ([Helge666/ostrich220](https://github.com/Helge666/ostrich220/blob/main/analysis/U220-HARDWARE.md)) |

## How it was found

By the authors of [Edisyn's U-110 editor](https://github.com/eclab/edisyn/tree/master/edisyn/synth/rolandu110) and of
[Helge666/ostrich220](https://github.com/Helge666/ostrich220/blob/main/analysis/U220-HARDWARE.md), from Roland's partial documents, the firmware and units on their benches.
The summary is from a reading of the 1.02 image in Ghidra: the header builder `0x4221` (`F0`, `41`, the device number from RAM `0x1405` & `1F`, `2B`, `12`) and checksum `0x424B`, and a search of the code for the handshake compares. Nothing was sent to a unit for this page.

## Open questions

| ID | Question |
|---|---|
| Q1 | What the U-220 firmware does with addresses outside the documented map |
| Q2 | Whether either unit answers an unknown command byte, or an Identity Request |
| Q3 | Whether test mode can be entered or driven over MIDI |
