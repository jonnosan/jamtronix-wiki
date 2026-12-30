# Elektron Octatrack: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Octatrack DPS-1 user manual | OS 1.40A | Elektron (a copy on [manualsdir](https://www.manualsdir.com/manuals/657165/elektron-octatrack.html?page=153)) | every documented message, the menus, the startup menu |
| D2 | OS 1.40C release notes | 2025 | [Elektron](https://elektron.se/wp-content/uploads/2025/03/OCTATRACK_OS1.40C_readme.pdf) | the current release |
| D4 | Octatrack MKII support and downloads page | OS 1.40C, 27 Mar 2025 | [Elektron](https://elektron.se/support-downloads/octatrack-mkii) | the current OS (linked, not copied) |
| D3 | Elektron support article on OS updates | — | [Elektron support](https://support.elektron.se/support/solutions/articles/43000568024) | the update routes |

## Firmware builds read

None.

## Tools

None of our own: this folder gathers other people's work.


## Prior art

Every firmware, chip and memory fact in this folder comes from these projects, not from a read of ours.

| ID | Project | What it covers |
|---|---|---|
| A1 | [mxldyn/octamax](https://github.com/mxldyn/octamax) ([ARCHITECTURE.md](https://github.com/mxldyn/octamax/blob/main/ARCHITECTURE.md), [NOTES.md](https://github.com/mxldyn/octamax/blob/main/NOTES.md)) | the OS file format and update checks, CPU and DSP, the memory map, the kernel, the DSP interface and the key addresses, from a decompile of the MKII's OS 1.40C; patches only, no image shared |
| A2 | [nordseele/octalab](https://github.com/nordseele/octalab) | mod development notes and memory caves (MKI) |
| A3 | [sambanks/octabam](https://github.com/sambanks/octabam) | the modular build most mods sit on |
| A4 | [repeat98/modwerk](https://github.com/repeat98/modwerk) | a mod shop and module SDK |
| A5 | [timhastie/octa-panel](https://github.com/timhastie/octa-panel), [markandrus/octemu](https://github.com/markandrus/octemu) | emulators; octemu runs QEMU as an MCF54455 with DSP56300 cores, which corroborates the CPU and DSP |
| A6 | [ot-tools](https://gitlab.com/ot-tools/ot-tools), [jhw/octapy](https://github.com/jhw/octapy), [slevental/octaslice](https://github.com/slevental/octaslice), [KaiDrange/OctaChainer2](https://github.com/KaiDrange/OctaChainer2) | file formats |
| A7 | [altstrument: Octatrack](https://altstrument.org/devices/elektron-octatrack) | the catalogue: about 35 entries, listed in [boot-and-firmware.md](https://wiki.jamtronix.com/octatrack/boot-and-firmware/index.md) |
| A8 | [elektronmods.com](https://elektronmods.com/), [modwerk.app](https://modwerk.app/) | where mod discussion moved |
| A9 | [Awesome Music Gear Firmware: Octatrack](https://github.com/Lapin/awesome-music-gear-firmware#octatrack) | the list's Octatrack section; its [Elektron section](https://github.com/Lapin/awesome-music-gear-firmware#elektron) has the tools for the whole range |
| A10 | [elekloader/elekloader](https://github.com/elekloader/elekloader) ([web builder](https://elekloader.github.io/elekloader/)) | a mod loader that builds a custom OS from the owner's stock file for several Elektron units; reported to have an Octatrack core and a settings mod |
| A11 | [avocadev-labs/octamidsyx](https://github.com/avocadev-labs/octamidsyx) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/octamidisyx)) | a macOS app that checks an OS `.syx` message by message and sends it to the startup menu's MIDI UPGRADE |
| A12 | [roblg/ghidra-dsp56300](https://github.com/roblg/ghidra-dsp56300) | a Ghidra processor module for the DSP56300 family, for reading the DSP's code |
| A13 | [brian3kb/digichain](https://github.com/brian3kb/digichain), [g-lok/chirashi](https://github.com/g-lok/chirashi), [pixelate/wavesync](https://github.com/pixelate/wavesync), [ClintH/gtbg](https://github.com/ClintH/gtbg) | sample chains, sliced-format conversion, library sync and sample preparation |
| A14 | [GOONS: Octatrack](https://djgoons.com/firmware/elektron-octatrack), [FW//RADAR: Octatrack MKII](https://fwradar.com/p/elektron-octatrack-mkii/custom-firmware) | two more directories of the mods and tools |
| A15 | [repeat98/modwerk pull request #2203](https://github.com/repeat98/modwerk/pull/2203) (draft) | the Alesis QuadraVerb's reverb programs as an effect on the Octatrack's DSP, run in an emulator only; see [quadraverb](https://wiki.jamtronix.com/quadraverb/index.md) |
| A16 | [octabam docs/firmware/CHIP.md](https://github.com/sambanks/octabam/blob/main/docs/firmware/CHIP.md) | Measured chip model: the audio DSP is one Freescale Symphony DSP56721 holding two cores (tracks 1-4 on core 1, 5-8 on core 0, 64 K shared window at Y:0x30000), 4,532 cycles per sample per core at 44.1 kHz |
| A17 | [Aggregat: Octatrack hardware profile](https://github.com/70b185/Aggregat/blob/master/hardware/devices/octatrack.md) | Cross-source digest (CC0, metadata only, no firmware): CPU read from board photos as MCF54454VR266 / MCF5445AVR266 at 264 MHz, 128 MB SDRAM at 0x40000000 |
| A18 | [timhastie/octatrick](https://github.com/timhastie/octatrick) | a modded OS built from the owner's own 1.40C, tried on an MKI |
| A19 | [Zac-Kyoti/octatrack-kyoti-fw](https://github.com/Zac-Kyoti/octatrack-kyoti-fw) | a further mod workspace (MKI) |

We found no official SysEx specification, service manual or schematic, and no confirmation of the MKI's chips.
