# E-mu Procussion: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | E-mu, Procussion operation manual | 1991; version not stated | [ManualsHive](https://manualshive.com/en/manual/emu/procussion/2405024); also [ManualMachine](https://manualmachine.com/emu/procussion/5411974-user-manual) | panel, Master and Edit menus, Remote Edit, outputs, specifications, the MIDI specifications chapter |
| D2 | E-mu, Proteus SoundEngine MIDI specifications, for the SoundEngine Music Module (product `04`) | undated | [Wayback copy of dosdays.co.uk](https://web.archive.org/web/20260716223624/https://dosdays.co.uk/media/e-mu/Proteus%20technical.txt) | the family's front-panel commands, as a lead; its `0A`–`0F` commands differ from the Procussion's |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | Procussion 1.01, the two program EPROMs (ip516a, ip517a) interleaved | 131,072 bytes | `b36821b4c2dfa2f007833b83171910dda2eac8732b9c61d642e384726563272b` | a public collection of EPROM images on the Internet Archive; each chip matches the CRC32 and SHA-1 of [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp)'s `procuss` set |

## Tools

None.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME emu68k.cpp](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp) | by AJR and Grant McNaught: the procuss set (1.01 program EPROMs; sound ROMs undumped; marked not working, panel keys not hooked up) on the Proteus/1 XR machine, with its memory map, clocks and debug serial port |
| A2 | [MAME proteus_snd.cpp](https://github.com/mamedev/mame/blob/master/src/mame/emusys/proteus_snd.cpp) | the Proteus sound chip, rebuilt from the XR firmware and E-mu's patents |
| A3 | [gmcnaught/synthcores, Proteus](https://github.com/gmcnaught/synthcores/tree/main/cores/proteus) | the same family's board and sound chip in HDL, with [hardware notes](https://github.com/gmcnaught/synthcores/blob/main/cores/proteus/docs/hardware-notes.md) on boot, diagnostics and the firmware's polling of the debug serial port |
| A4 | [Sound On Sound, Jul 1991: Emu Procussion](https://www.muzines.co.uk/articles/emu-procussion/7460) | review: 140 samples and 80 single-cycle waves in ROM, 32 voices, stacks |
| A5 | [Music Technology, Oct 1991: E-mu Systems Pro/cussion](https://www.muzines.co.uk/articles/e-mu-systems-pro-cussion/882) | review: 24 zones a kit, the factory stacks |
| A6 | [Sweetwater: reinitialising an old Proteus](https://www.sweetwater.com/sweetcare/articles/reinitialize-old-proteus/) | the Proteus's power-on keys, a lead for this unit |
| A9 | [Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/proteus) | a Proteus/1 XR machine running E-mu's 2.30 firmware, with a working panel; MASTER + EDIT at power-on enters the diagnostics; no Procussion machine |
| A7 | [altstrument](https://altstrument.org/) | the custom-firmware directory: no Procussion entry (28 Dec 2026) |
| A8 | [awesome-music-gear-firmware: E-mu](https://github.com/Lapin/awesome-music-gear-firmware#e-mu) | the list's E-mu heading: EOS 4.63 only, no Procussion entry (28 Dec 2026) |
