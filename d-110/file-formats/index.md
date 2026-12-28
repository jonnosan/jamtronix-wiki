# Roland D-110: file and filesystem formats

What user data the D-110 stores and how. The SysEx transfers are in [midi-documented.md](https://wiki.jamtronix.com/d-110/midi-documented/index.md); the
address map in [midi-undocumented.md](https://wiki.jamtronix.com/d-110/midi-undocumented/index.md#address-map-110).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Battery SRAM, 32 KB (IC17) | 64 patches, 128 timbres, 64 tones, rhythm setup, system | the panel, SysEx | documented |
| M2 | M-256D RAM card, 32 KB | the same again: 64 patches, 128 timbres, 64 tones, a rhythm setup | Save to Card, Load from Card | documented |
| M3 | M-128D RAM card, 16 KB | 32 patches, 64 timbres, 32 tones | the same | documented |
| M4 | ROM cards | read-only sounds; D-10, D-20, D-5 and MT-32-family cards are listed as readable | timbre and tone select | documented |
| M5 | Tone ROM (IC15) and PCM ROMs | factory data: presets, the wave table, the waves | read only | documented |

## Formats

### Memory card

The card is mapped as bank pages `30` and `31` of the CPU's window (reported:
[yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11/blob/main/IC19_MAP.md)); its layout is very
probably the SysEx areas laid end to end (inferred). Not decoded.

### Wave ROMs

As decoded by [yuyoi/Rompler-RosettaRom](https://github.com/yuyoi/Rompler-RosettaRom), following the MT-32's format in
[munt/munt](https://github.com/munt/munt) (reported):

| ID | Item | Format | Tag |
|---|---|---|---|
| R1 | Samples | 16-bit logarithmic, two ROM bytes each, at 32 kHz; IC8 (drums) then IC7 (instruments), 1 MB in all | reported |
| R2 | Wave table | in IC15 at `0900`: four bytes per wave, position, length and loop, pitch | reported |
| R3 | Wave names | in IC15 at `0100` + 8 × index, eight ASCII characters | reported |
| R4 | Slot lengths | a three-bit code e gives `800 << e` samples; codes 0–3 tried on a unit by that project | reported |
| R5 | Preset timbre map | in IC15 at `0000` | reported |
