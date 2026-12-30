# Yamaha DX7: file and filesystem formats

What user data the device stores and how. The firmware image format is in
[boot-and-firmware.md](https://wiki.jamtronix.com/dx7/boot-and-firmware/index.md); how a dump travels over MIDI is in the midi-* files. This
file is the data once it is off the wire.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | 4 KB battery-backed RAM (IC19, IC20) | 32 internal voices | the panel, MIDI bulk data, cartridge load | documented |
| M2 | 2 KB battery-backed RAM (IC21) | working area: the edit buffer, function settings (kept at power-off, not saved with the voices) | the panel, function parameter changes | documented |
| M3 | ROM cartridge | 64 voices, as two halves of 32 (A and B) chosen by a switch on the cartridge; two supplied | MEMORY SELECT CARTRIDGE; FUNCTION 16 loads 32 into internal memory | documented |
| M4 | RAM cartridge | 32 voices; has its own protect switch; must be formatted for DX7 voices (function key 11) | FUNCTION 15 saves all 32 internal voices to it | documented |

There is no filesystem. A computer stores DX7 voices as SysEx files of the bulk messages: 163 bytes for one voice,
4104 bytes for a bank of 32 (reported: [VDX7](https://github.com/chiaccona/VDX7) for the 4104-byte bank file).

## Formats

### One voice (format 0, 155 bytes)

The unpacked layout, the same as the voice parameter numbers 0–154 ([P1](https://wiki.jamtronix.com/dx7/midi-documented/index.md#P1)): six operator
blocks of 21 bytes (operator 6 first), then the pitch EG, algorithm, feedback, sync, LFO, modulation sensitivity,
transpose and the ten-character name (documented).

### 32 voices (format 9, 4096 bytes)

The manual gives only the size. Each voice is packed into 128 bytes, 32 in a row (reported:
[the DX7 data format note on Dave Benson's site](https://homepages.abdn.ac.uk/d.j.benson/pages/dx7/sysex-format.txt)).

All rows: reported ([DX7 data format note](https://homepages.abdn.ac.uk/d.j.benson/pages/dx7/sysex-format.txt)), unless a row says otherwise.

| ID | Bytes | Contents |
|---|---|---|
| B1 | 0–16 | operator 6: EG rates 1–4, levels 1–4, break point, left and right depth; then right and left curve in one byte; detune (4 bits) with rate scaling (3); key velocity sensitivity (3) with amplitude modulation sensitivity (2); output level; frequency coarse (5) with oscillator mode (1); frequency fine |
| B2 | 17–101 | the same 17 bytes for operators 5, 4, 3, 2 and 1 |
| B3 | 102–109 | pitch EG rates 1–4 and levels 1–4 |
| B4 | 110 | algorithm (5 bits) |
| B5 | 111 | oscillator key sync (1 bit) with feedback (3) |
| B6 | 112–115 | LFO speed, delay, pitch modulation depth, amplitude modulation depth |
| B7 | 116 | pitch modulation sensitivity (3 bits), LFO wave (4), LFO sync (1) |
| B8 | 117 | transpose, 0–48 (12 is C2 in the note) |
| B9 | 118–127 | voice name, ten characters |

The operator on/off setting is not stored with a voice (documented: [P1e](https://wiki.jamtronix.com/dx7/midi-documented/index.md#P1e)).

### Cartridges and internal memory

The internal voice memory and RAM cartridges hold the 32 voices in the same 128-byte packed form: a cartridge's
contents are a 4096-byte bank (inferred from the 4096-byte transfer and the 4 KB voice RAM;
[VDX7](https://github.com/chiaccona/VDX7) treats a cartridge file as a 32-voice SysEx bank, reported).
