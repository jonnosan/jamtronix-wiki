# Roland R-8, R-8M and R-8 MkII

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Roland Corporation |
| I2 | Model(s) covered | the **R-8** Human Rhythm Composer (68 instruments, velocity and pressure pads, sequencer), the **R-8M** rack sound module (no pads or sequencer; 32 patches, three card slots) and the **R-8 MkII** (200 instruments, 200 user patterns). The **SN-R8** sound ROM cards fit all three; the M-256E RAM card stores data |
| I3 | Firmware studied | none read. R-8 2.02, R-8M 1.04 and R-8 MkII 1.0.3 are the builds named by [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_r8.cpp) |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | R-8 1989 (its MIDI implementation is dated 30 Sep 1988; reviewed in [Music Technology, Feb 1989](https://www.muzines.co.uk/articles/roland-r8/2188)), R-8M 1990 (reviewed in [Sound On Sound, Apr 1990](https://www.muzines.co.uk/articles/roland-r8m/5789)), R-8 MkII 1992 (the print code of its [owner's manual](https://cdn.roland.com/assets/media/pdf/R-8MKII_OM.pdf) reads Nov 1992, inferred; reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_r8.cpp), [Wikipedia](https://en.wikipedia.org/wiki/Roland_R-8)) |
| I8 | Latest official firmware | not known; the newest builds [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_r8.cpp) names are R-8 2.02, R-8M 1.04 and R-8 MkII 1.0.3 (reported); no dates found |
| I9 | Program storage | One 128 KB program EPROM (27C010) per model (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_r8.cpp)); user data in battery RAM ([hardware.md](https://wiki.jamtronix.com/r-8/hardware/index.md#P2)); whether the EPROM is socketed is not stated in anything read |
| I10 | Update path | EPROM swap, with no loader (inferred: from the ROM name in MAME); Roland issued no image as a download ([boot-and-firmware.md](https://wiki.jamtronix.com/r-8/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | A 78K/II disassembler for the µPD78210 or µPD78213, and [MAME's R-8 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_r8.cpp) (reported); the driver is a skeleton with no sound ([sources.md](https://wiki.jamtronix.com/r-8/sources/index.md#A1)); the LP sound chip core in [dsp56300/gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/ronaldo/custom_chips/lp) (reported) |
| I12 | Hazards | The MkII's test mode erases user data on entry (reported); its entry keys are not legible in the copy found ([K3](https://wiki.jamtronix.com/r-8/boot-and-firmware/index.md#K3)); a SysEx DT1 with exclusive on writes memory whenever the sequencer is stopped ([X2](https://wiki.jamtronix.com/r-8/midi-documented/index.md#X2), documented); PAGE + SELECT or CURSOR ▶ + ENTER at power-on reset all data after two ENTERs ([K1](https://wiki.jamtronix.com/r-8/boot-and-firmware/index.md#K1), documented) |
| I13 | How a custom build gets in | A new 27C010 EPROM in place of the program chip (inferred); undone by refitting the old one, if it is socketed ([U2](https://wiki.jamtronix.com/r-8/boot-and-firmware/index.md#U2), inferred) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete for all three: Roland's implementations restated, with each model's SysEx model ID (`28`, `36`, `5E`), commands and the top of each address map | [midi-documented.md](https://wiki.jamtronix.com/r-8/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found; whether the R-8 and MkII answer a request (RQ1) is not stated | [midi-undocumented.md](https://wiki.jamtronix.com/r-8/midi-undocumented/index.md) |
| S3 | Hardware and memory map | CPU, sound chip and memory map from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_r8.cpp); the R-8 MkII's test points from its service notes | [hardware.md](https://wiki.jamtronix.com/r-8/hardware/index.md) |
| S4 | Boot and firmware update | power-on initialise keys for all three; the R-8 MkII **service test mode** (its keys not legible in the copy found); EPROM versions | [boot-and-firmware.md](https://wiki.jamtronix.com/r-8/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the SN-R8 card's tone table and scrambling from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_r8.cpp); RAM card and bulk dump groups | [file-formats.md](https://wiki.jamtronix.com/r-8/file-formats/index.md) |
| S6 | Menu map | the R-8's six main and three edit modes, the MIDI menu and the initialise and test keys, from the owner's manuals; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/r-8/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **An emulator of the R-8M is in development by [The Usual Suspects](https://theusualsuspects.io/docs/faqs)**, listed with one Roland LP chip. Their public repository [dsp56300/gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/ronaldo/custom_chips/lp) already has an LP chip core, credited to ValleyBell's research and used by their 88emu | reported |
| F2 | The sound chip is Roland's **LP** (MB87419/MB87420 pair), 32 voices, at 33.8688 MHz, driven by an NEC **µPD78210** (R-8) or **µPD78213** (R-8M, MkII) at 12 MHz; the 128 KB program EPROM sits at `0x00000`, 32 KB battery RAM at `0x20000` (a second 32 KB at `0x28000` on the MkII) and the LP's registers at `0x70000` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_r8.cpp)) |
| F3 | Each model has its own SysEx model ID: **R-8 `28`**, **R-8M `36`**, **R-8 MkII `5E`**, all with the device ID one below the basic channel. The R-8 and MkII use four-byte addresses (sound parameters at `00 00 00 00`, songs at `01 00 00 00`, patterns from `02 00 00 00`); the R-8M uses three | documented (owner's manuals) |
| F4 | **The R-8M answers a data request (RQ1)** with the parameters at the address and size asked for, when its SysEx switch is on; so its patches, feel patches and set-up can be read by a computer. The R-8 and MkII document the RQ1 format but list only their own bulk dump and sound edits as the times they send | documented ([R-8M owner's manual](https://cdn.roland.com/assets/media/pdf/R-8M_OM.pdf)) |
| F5 | Power-on keys: **PAGE + SELECT** initialises an R-8 or R-8 MkII; **CURSOR ▶ + ENTER** initialises an R-8M (each then asks for ENTER twice) | documented (owner's manuals) |
| F6 | The R-8 MkII has a **service test mode**: MIDI, keys, pads with pressure, RAM and card, DAC bits, pedal, tape sync, output routing, op-amp offset, sound-ROM and card check, program version; entering it erases the user data. Its entry keys are illegible in the only copy found | reported ([R-8 MkII service notes, Jan 1993, pp. 10–13 on ManualsLib](https://www.manualslib.com/manual/4053635/Roland-R-8-Mkii.html?page=10)) |
| F7 | SN-R8 cards are 512 KB with **scrambled address and data lines**; from offset `0x80` they hold a card ID, the number of tones and the tones' offsets, and from `0x100` a 48-byte record per tone (name, rate, bank, loop mode, start, loop and end addresses). [MAME's card list](https://github.com/mamedev/mame/blob/master/hash/r8_card.xml) has 11 cards, SN-R8-01 to SN-R8-11 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_r8.cpp); [MAME's card list](https://github.com/mamedev/mame/blob/master/hash/r8_card.xml)) |
| F8 | Program change selects patterns (Pattern Play, 1–100) or feel patches (Song Play, 1–8; 128 cancels) on the R-8, and patches or feel patches through a map on the R-8M | documented (owner's manuals) |

Related: the [TR-707](https://wiki.jamtronix.com/tr-707/index.md) and [TR-626](https://wiki.jamtronix.com/tr-626/index.md), Roland's earlier PCM drum machines; the [TR-8](https://wiki.jamtronix.com/tr-8/index.md), a later Roland rhythm machine.

## Sources

[sources.md](https://wiki.jamtronix.com/r-8/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
