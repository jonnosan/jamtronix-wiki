# Roland MKS-70 Super JX

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Roland |
| I2 | Model(s) covered | the MKS-70 rack synthesizer, twelve analogue voices on two sound boards, and the JX-10 keyboard that shares its assigner and sound boards (documented; reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jx8p.cpp), [llamamusic](https://llamamusic.com/super-jx/ROMs.html)). The JX-8P's sound board is the single-board ancestor |
| I3 | Firmware studied | **ROM A 1.08 read** (the assigner, HD6303; addresses in this folder are for it); ROMs B and C identified, not disassembled; all three match [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jx8p.cpp)'s mks70 set. Roland assigner ROM A 1.03 and 1.08, sound board ROMs B and C 1.02 to 1.06 named by [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jx8p.cpp) and [llamamusic](https://llamamusic.com/super-jx/ROMs.html); [Vecoven](https://www.vecoven.com/superjx/superjx/release.html)'s 3.00–3.24 and 4.00–4.18 |
| I4 | Units examined | none |
| I5 | Findings as of | 30 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1987 (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jx8p.cpp)); the MIDI implementation in the owner's manual is dated 6 Sep 1986 (documented) |
| I8 | Latest official firmware | ROM A 1.08 with ROMs B and C 1.06 (reported: [llamamusic](https://llamamusic.com/super-jx/ROMs.html)); no date found |
| I9 | Program storage | Assigner ROM A, 32 KB at IC6, socketed; each sound board's 8031 runs a 16 KB ROM (B, C) (reported); see [V1](https://wiki.jamtronix.com/mks-70/boot-and-firmware/index.md#V1) |
| I10 | Update path | Roland's were EPROM swaps (reported); Vecoven's flash module in the ROM A socket adds a MIDI SysEx loader ([Vecoven](https://www.vecoven.com/superjx/flash/flash.html), reported); see [U1](https://wiki.jamtronix.com/mks-70/boot-and-firmware/index.md#U1) |
| I11 | Tools to start with | Ghidra with the HC11 module's `HD6301:BE:16` for ROM A at `0x8000` (code), 8051 for the sound boards; see [the Ghidra quick start](https://wiki.jamtronix.com/mks-70/boot-and-firmware/index.md#ghidra-quick-start); [MAME's mks70](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jx8p.cpp) maps both, no sound (reported) |
| I12 | Hazards | A received bulk dump overwrites memory unless protected (documented); Vecoven 4.x converts tones, so going back to 3.x corrupts them ([Vecoven release notes, 4.00](https://www.vecoven.com/superjx/superjx/release.html), reported); the flash module fitted the wrong way round can cause damage ([flash manual](https://www.vecoven.com/superjx/downloads/files/SuperJX-flash.pdf), reported) |
| I13 | How a custom build gets in | Replace ROM A by an EPROM or Vecoven's flash module, then load by SysEx with B held at power-on (reported); undone by refitting ROM A; see [U2](https://wiki.jamtronix.com/mks-70/boot-and-firmware/index.md#U2) |

Rows I9 to I13 are the device's firmware starter: the wiki shows each one's first clause, up to the first `;`, in a box
at the top of the device page.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete for Roland's owner's manual: MIDI functions, channel messages, PGR, APR, IPR and BLD with the patch and tone parameter lists | [midi-documented.md](https://wiki.jamtronix.com/mks-70/midi-documented/index.md) |
| S2 | Undocumented MIDI | Roland's 1.08: the SysEx parser read, a `4n` operation class beyond the manual, a cartridge hook on reset and in the MIDI interrupt; Vecoven's firmware adds SysEx IPR, CCs and NRPNs and a SysEx loader; a third-party patch adds a display echo | [midi-undocumented.md](https://wiki.jamtronix.com/mks-70/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the assigner's and sound boards' maps from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jx8p.cpp) | [hardware.md](https://wiki.jamtronix.com/mks-70/hardware/index.md) |
| S4 | Boot and firmware update | versions, the 1.08 vectors and reset, Vecoven's releases and loader, power-on keys of the Vecoven firmware, a Ghidra quick start | [boot-and-firmware.md](https://wiki.jamtronix.com/mks-70/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | memory, cartridge, BLD dumps; Vecoven's flash banks | [file-formats.md](https://wiki.jamtronix.com/mks-70/file-formats/index.md) |
| S6 | Menu map | play, edit, write and MIDI function modes, from the owner's manual; no script can press keys | [menu-map.md](https://wiki.jamtronix.com/mks-70/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Vecoven's rewrite of the assigner program** (3.x, and 4.x with a PWM kit) is the main custom firmware: per-tone SysEx and CC editing, fast bulk dumps, an arpeggiator, test modes; on the flash module it is updated over MIDI, with B held at power-on | reported ([Vecoven](https://www.vecoven.com/superjx/superjx.html)) |
| F2 | Three CPUs: an HD63B03RP on the assigner board with a 32 KB ROM, and an 8031 at 12 MHz on each sound board with a 16 KB ROM, an 8155 and four 8254 timers; a µPD7538A drives the display | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jx8p.cpp)) |
| F3 | Roland SysEx: `F0 41 op 0n 24 …` with PGR 34, APR 35, IPR 36 and BLD 37; changing a patch or tone sends PGR and APR | documented ([owner's manual](https://cdn.roland.com/assets/media/pdf/MKS-70_OM.pdf)) |
| F4 | The MKS-70 and JX-10 share assigner and sound boards but for one jumper; the MKS-70's sound board ROMs are 16 KB, the JX-10's 8 KB | reported ([llamamusic](https://llamamusic.com/super-jx/ROMs.html), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jx8p.cpp)) |
| F5 | A **display echo** patch to Vecoven 3.24 sends the 32-character screen as SysEx `F0 7D 4D 4B 53 01 cc 01 …`; experimental, tested in MAME and on one unit | reported ([houtson/mks-70_control](https://github.com/houtson/mks-70_control)) |
| F6 | The sound boards can be driven without the assigner over their serial link | reported ([giulioz/mks-zombie](https://github.com/giulioz/mks-zombie)) |
| F7 | **Roland's 1.08 checks the SysEx header byte by byte** (`0xAE00`): `41`, then the operation code, the control channel, then `24`; it accepts the documented `34`–`37` and a second class `4n` the manual doesn't list ([R1](https://wiki.jamtronix.com/mks-70/midi-undocumented/index.md#R1)–[R3](https://wiki.jamtronix.com/mks-70/midi-undocumented/index.md#R3)) | code |
| F8 | **A cartridge hook**: at reset (`0xC000`) and in the MIDI interrupt (`0xACB1`) the program reads cartridge byte `0x3FFF` and, if it is `A5`, jumps into the cartridge (`0x2000` from reset, `0x2018` from the interrupt). Not in the manual, nor on [Vecoven](https://www.vecoven.com/superjx/superjx.html)'s, [Colin Fraser](http://www.colinfraser.com/jx10/jx.htm)'s or [llamamusic](https://llamamusic.com/super-jx/ROMs.html)'s pages ([R4](https://wiki.jamtronix.com/mks-70/midi-undocumented/index.md#R4)) | code |

## Sources

[sources.md](https://wiki.jamtronix.com/mks-70/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
