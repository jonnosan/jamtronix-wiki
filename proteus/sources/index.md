# E-mu Proteus: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | E-mu, Proteus operation manual (Proteus/1, /2, /3) | Revision 4, 3 March 1992 | [manualslib.com](https://www.manualslib.com/manual/895817/E-Mu-Proteus.html) | panel, menus, sockets, specifications, MIDI chapter, sound sets |
| D2 | E-mu, Proteus SoundEngine MIDI specification | undated | [dosdays.co.uk](https://dosdays.co.uk/media/e-mu/Proteus%20technical.txt) | the product-`04` commands beyond 00–07, front panel and switch messages |
| D3 | E-mu, Proteus/1 technical manual extract: schematics | rev D, June 1989 | not linked here | not read here; cited through others' notes |
| D4 | Dave Rossum (E-mu), US patent 5,111,727 | filed 5 Jan 1990 | [Google Patents](https://patents.google.com/patent/US5111727A/en) | the interpolation the sound chip uses, as others read it |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

None.

## Tools

None.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME emu68k.cpp](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp) | by AJR and Grant McNaught: Proteus/1, Proteus/1 XR (with sound and MIDI), Pro/Cussion, Vintage Keys, Orbit 9090; versions and chip sets |
| A2 | [MAME proteus_snd.cpp](https://github.com/mamedev/mame/blob/master/src/mame/emusys/proteus_snd.cpp) | Grant McNaught's sound chip, rebuilt from the XR firmware and E-mu's patents: registers, interpolation, looping |
| A3 | [MAME pull request 16989](https://github.com/mamedev/mame/pull/16989) | the change that added the sound chip and MIDI to the XR, with 2.30 as its default set |
| A4 | [gmcnaught/synthcores, Proteus](https://github.com/gmcnaught/synthcores/tree/main/cores/proteus) | FPGA core source and design notes; [hardware-notes.md](https://github.com/gmcnaught/synthcores/blob/main/cores/proteus/docs/hardware-notes.md): memory map, boot, LEDs, sound ROM format |
| A5 | [gmcnaught/emu-proteus-xr-MiSTer](https://github.com/gmcnaught/emu-proteus-xr-MiSTer) | the MiSTer core's releases and user guide: the XR firmware on a 68000 with MFP, LCD and sound chip in HDL |
| A6 | [Lemus em-digital-p1](https://lemusdev.org/em-digital-p1) | XR 2.30 on Moira's 68000 as a plug-in, with an output stage modelled from the schematic; source in [lemus-dev/lemus](https://github.com/lemus-dev/lemus/tree/main/machines/proteus) (AGPL-3.0) |
| A7 | [Edisyn, E-mu Proteus editor](https://github.com/eclab/edisyn/tree/master/edisyn/synth/emuproteus) | by Sean Luke: patch editor for every model here; notes on the SysEx's limits |
| A8 | [dangermccann/proteusctrl](https://github.com/dangermccann/proteusctrl) | John McCann's Proteus Controller (2004): preset list and editor for Proteus-compatible modules over SysEx |
| A9 | [Wikipedia: E-mu Proteus](https://en.wikipedia.org/wiki/E-mu_Proteus) | models and release dates, the XR's preset count |
| A10 | [Sweetwater: reinitialising an old Proteus](https://www.sweetwater.com/sweetcare/articles/reinitialize-old-proteus/) | the power-on keys for diagnostics |
| A11 | [altstrument](https://altstrument.org/) | the custom-firmware directory: no Proteus entry |
| A12 | [awesome-music-gear-firmware, E-mu](https://github.com/Lapin/awesome-music-gear-firmware#e-mu) | no Proteus entry |
