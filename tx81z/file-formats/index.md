# Yamaha TX81Z: file and filesystem formats

What user data the device stores and how. The firmware image format is in
[boot-and-firmware.md](https://wiki.jamtronix.com/tx81z/boot-and-firmware/index.md); how a dump travels over MIDI is in the midi-* files. This
file is the data once it is off the wire.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | 8 KB battery RAM (TC5564, CR2032 cell) | bank I (32 voices), 24 performances, system setup, program change table, effects, two micro-tuning tables, the greeting | the panel, bulk dumps, cassette | documented; the cell reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymtx81z.cpp)) |
| M2 | program ROM | the preset voices of banks A–D and the factory performances, copied into RAM by the test program | read only | documented; where the presets sit reported ([OpenAM-TX81Z](https://github.com/alanmarcero/OpenAM-TX81Z/blob/main/docs/ARCHITECTURE.md)) |
| M3 | cassette tape | 32 voices, one voice, 24 performances, one performance, setup data (all or a part) | Utility, Cassette Control | documented |

There is no filesystem. A computer stores TX81Z data as SysEx files of the bulk messages.

## Formats

### Battery RAM

| ID | Range | Contents | Tag |
|---|---|---|---|
| R1 | `0x6001`–`0x69C0` | I01–I32, 78 bytes each | reported ([OpenAM-TX81Z](https://github.com/alanmarcero/OpenAM-TX81Z/blob/main/docs/ARCHITECTURE.md), [raybellis/TX81Z](https://github.com/raybellis/TX81Z)) |
| R2 | `0x6A67`–`0x6AD4` | the voice edit buffer: VCED (87 bytes) then ACED (23 bytes) | reported ([OpenAM-TX81Z](https://github.com/alanmarcero/OpenAM-TX81Z/blob/main/docs/ARCHITECTURE.md)) |
| R3 | `0x6DD7`–`0x6E44` | the performance edit buffer, 110 bytes | reported ([OpenAM-TX81Z](https://github.com/alanmarcero/OpenAM-TX81Z/blob/main/docs/ARCHITECTURE.md)) |
| R4 | `0x6E45`–`0x7564` | PF01–PF24, 76 bytes each | reported ([OpenAM-TX81Z](https://github.com/alanmarcero/OpenAM-TX81Z/blob/main/docs/ARCHITECTURE.md), [raybellis/TX81Z](https://github.com/raybellis/TX81Z)) |
| R5 | `0x7565`–`0x7570` | system: receive channel (`0x10` = omni), Exclusive switch, memory protect | reported ([OpenAM-TX81Z](https://github.com/alanmarcero/OpenAM-TX81Z/blob/main/docs/ARCHITECTURE.md)) |
| R6 | `0x7571`–`0x75F0` | program change table, 128 bytes | reported ([OpenAM-TX81Z](https://github.com/alanmarcero/OpenAM-TX81Z/blob/main/docs/ARCHITECTURE.md)) |
| R7 | `0x75F1`–`0x7627` | effect data, 55 bytes | reported ([OpenAM-TX81Z](https://github.com/alanmarcero/OpenAM-TX81Z/blob/main/docs/ARCHITECTURE.md)) |
| R8 | `0x7628`–`0x773F` | micro tuning: octave (24 bytes), full keyboard (256 bytes) | reported ([OpenAM-TX81Z](https://github.com/alanmarcero/OpenAM-TX81Z/blob/main/docs/ARCHITECTURE.md)) |
| R9 | `0x7740`–`0x774F` | the greeting, 16 characters | reported ([OpenAM-TX81Z](https://github.com/alanmarcero/OpenAM-TX81Z/blob/main/docs/ARCHITECTURE.md)) |
| R10 | `0x7772`, `0x7773`, `0x7779` | current mode, voice number, performance number | reported ([OpenAM-TX81Z](https://github.com/alanmarcero/OpenAM-TX81Z/blob/main/docs/ARCHITECTURE.md)) |

The voice is stored packed (78 bytes) and sent packed in VMEM (128 bytes a voice, ACED and VCED together) or unpacked as
VCED (93 bytes) and ACED (23 bytes); the byte tables are in the owner's manual
([Yamaha](https://usa.yamaha.com/files/download/other_assets/9/316769/TX81ZE.pdf)), summarised in
[midi-documented.md](https://wiki.jamtronix.com/tx81z/midi-documented/index.md#bulk-data) (documented).

### Compatibility

| ID | Data | Rule | Tag |
|---|---|---|---|
| C1 | DX21, DX27, DX100 voices | VCED is shared; on receipt a release rate of 0 is raised to the TX81Z's minimum of 1, and EG shift, absent from those units, is ignored | documented |
| C2 | DX7 banks | not read by the TX81Z; [OpenAM-TX81Z](https://github.com/alanmarcero/OpenAM-TX81Z) converts them to 4-operator voices off the unit | reported |
