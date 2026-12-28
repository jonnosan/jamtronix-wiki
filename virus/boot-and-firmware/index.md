# Access Virus: boot and firmware

## Firmware images

The whole program, both processors' code and the factory presets, is in one 512 KB flash chip, and Access issued
updates as MIDI files of SysEx. No image was read for this folder.

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Virus A OS | flash | OS 1 to 3; 2.5.2 has its own addendum; 2.8 is the newest named | documented (2.5.2); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/access/acvirus.cpp), [The Usual Suspects](https://theusualsuspects.io/technical/osirus-c)) |
| V2 | Virus B, Rack, Classic OS | flash | OS 4.x; from 4.5 separate files for hardware revisions marked S and T on the start-up screen; B 4.9T, Rack 2.1T, Classic 4.9 named | documented (S/T); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/access/acvirus.cpp)) |
| V3 | Virus C, Rack XL OS | flash | OS 5 and 6; C, kc and Indigo share one OS that detects its hardware; 6.5 and 6.6 named | documented (shared OS); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/access/acvirus.cpp)) |
| V4 | Second part | flash | a separate "second" file carries the ROM sound banks (C and D) and the demo song; a 1024-sound file replaces the demo with more banks | documented |

### Flash layout

| ID | Banks (32 KB each) | Contents | Tag |
|---|---|---|---|
| F1 | 0–2 | 8051 OS code and data; bank 0 always mapped at `0000` | reported ([dsp563c/dsp563c-tools](https://github.com/dsp563c/dsp563c-tools), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/access/acvirus.cpp)) |
| F2 | 3–6 (to 7) | the DSP's boot program and its code and data chunks, from offset `0x18000` | reported ([dsp563c/dsp563c-tools](https://github.com/dsp563c/dsp563c-tools)) |
| F3 | 7, 15 | flash programming routines (more at the end of bank 6); they show "DO NOT TOUCH ME" while writing | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/access/acvirus.cpp)) |
| F4 | 8–14 | factory presets: multis from `0x48000`, singles from `0x50000`; bank 15 begins with flash routines ([F3](#F3)) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/access/acvirus.cpp), [dsp563c/dsp563c-tools](https://github.com/dsp563c/dsp563c-tools), [The Usual Suspects](https://theusualsuspects.io/technical/osirus-c)) |
| F5 | end of the DSP chunks | a version string such as `(C)ACCESS [date][vc_650b]` | reported ([Gearmulator](https://github.com/dsp56300/gearmulator/blob/main/source/axel/virusLib/romfile.cpp)) |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | The 8051 starts at `0000` in flash bank 0, a jump to its reset routine | reported ([dsp563c/dsp563c-tools](https://github.com/dsp563c/dsp563c-tools)) |
| B2 | It streams the DSP banks through the host port as 24-bit words: a length and an address for a short boot program, which the DSP's built-in bootstrap loads (usually at P:`0100`) and runs | reported ([dsp563c/dsp563c-tools](https://github.com/dsp563c/dsp563c-tools), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/access/acvirus.cpp)) |
| B3 | That program takes the rest in chunks of command, address, length: `0` P, `1` X, `2` Y memory, `3` Y split into two 12-bit halves, `4` jump. Each flash bank starts with an index byte that counts down to 0 and two size bytes | reported ([dsp563c/dsp563c-tools](https://github.com/dsp563c/dsp563c-tools)) |
| B4 | Bank 0, with the reset code, is likely part of what an update rewrites; the low 32 KB of program space may be remapped during an update so the writer runs from RAM | the remap is MAME's assumption ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/access/acvirus.cpp)); the bank-0 rewrite and that no separate boot block survives inferred |
| B5 | The start-up screen shows the OS version (and on a B from 4.5, the S or T revision letter) | documented |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **STORE** held at power-on | SYSTEM UPDATE screen: receive an OS (Virus A procedure), or send this unit's OS to another with VALUE +, STORE, STORE, then VALUE + (C, B, Rack) | no; a received OS replaces the old one only when burnt | documented ([Virus A addendum](https://www.virus.info/download/185), [Virus C manual](https://www.virus.info/download/170)) |
| K2 | **LFO 1 SHAPE** held at power-on | system reset, for a unit that behaves oddly | some globals (such as the global channel) reset; programs kept | documented ([Virus C manual](https://www.virus.info/download/170)) |

No test or service mode is documented or reported.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Play the update MIDI file into MIDI In with MIDI clock off; the Virus counts the blocks it receives. On the Virus A, first hold STORE at power-on and press STORE again to arm the receiver; the B and C receive it in normal operation | documented |
| U2 | The data is held in the delay memory and checked; a fault shows RECEPTION FAILED and the old OS stays. Slower playback (about 60 BPM) cures interface overruns | documented |
| U3 | Press STORE to burn the flash; it takes about 30 seconds and must not lose power; the unit resets itself after | documented |
| U4 | A file for another model or hardware revision is refused with an error (B from OS 4.5; the Rack has its own OS) | documented |
| U5 | One Virus can copy its OS into another: K1 on the sender, then STORE on the receiver to burn | documented |
| U6 | No recovery route is documented for a unit that stops booting after a failed burn | inferred (none in the manuals) |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the flash is socketed on any model, and whether a programmer-written image boots unchanged |
| Q2 | Whether any part of bank 0 stays unwritten during an update (a boot block that could receive a new OS after a failed burn) |
| Q3 | What the low nibble of the bank-switch argument does, as [MAME](https://github.com/mamedev/mame/blob/master/src/mame/access/acvirus.cpp) asks |
| Q4 | The 8051's check of a received image (Q1 in [midi-undocumented.md](https://wiki.jamtronix.com/virus/midi-undocumented/index.md#open-questions)) |
