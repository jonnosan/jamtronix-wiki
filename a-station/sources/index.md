# A-Station: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| W1 | Novation, *A-Station User Guide* | v1.1 (MAN-AST-UK), 2001, for OS 1.1 | [Focusrite downloads](https://fael-downloads-prod.focusrite.com/customer/prod/downloads/A-Station%20User%20Guide%20-%20EN.pdf) (linked from [Novation's legacy synth page](https://downloads.focusrite.com/novation/synthesisers-legacy/station)) | the documented MIDI implementation |
| W2 | Novation, *A-Station OS 2.1.02 upgrade notes* | 2005, 4 pp. | inside the OS zip (R1) | update steps, clock sources |
| W3 | polynominal.com, A-Station pages and chip photos | | polynominal.com | CPU and DSP parts |

## Firmware builds read

None of these files are in this repo.

| ID | Build | File | Size (bytes) | SHA-256 | Where from |
|---|---|---|---|---|---|
| R1 | OS 2.1.02 package | `a-station-os2.zip` | 3,021,038 | `a8dcedc0d25928dba185bb5610c9c523bdc2188303bde90aea122258b4f513a0` | [Novation (Focusrite)](https://fael-downloads-prod.focusrite.com/customer/prod/s3fs-public/novation/downloads/10671/a-station-os2.zip) |
| R2 | OS 2.1.02 update file | `astn_2102/astat2102.syx` | 51,900 | `88619a106a9599fd43b3bfb8e2b17a4fd54f8d46bc9cdc40d8013bbfb9222d58` | inside R1 |
| R3 | R2 decoded (F3–F7 in [boot-and-firmware.md](https://wiki.jamtronix.com/a-station/boot-and-firmware/index.md)): the image the addresses refer to | | 43,008 | `070f8385e235b278a9a48722c3956c715756cd8f9fd67809b2677ab404ab8f6c` | made from R2 |
| R4 | factory OS **1.0.06**, as an update file the unit sent itself (X6 in [midi-undocumented.md](https://wiki.jamtronix.com/a-station/midi-undocumented/index.md)) | `novation-a-station-os-1.0.06.syx` | 51,900 | `a0d5b1ce9a730f3a62f6d684cfdd54d65f0f6b26ce388d5d014e6311c8df82d0` | one unit's own send; a copy on the [Internet Archive: novation-a-station-os-1.0.06](https://archive.org/details/novation-a-station-os-1.0.06) |
| R5 | factory banks 1 and 2 (C4–C5 in [file-formats.md](https://wiki.jamtronix.com/a-station/file-formats/index.md)), read from one unit's flash after the 2.1.02 update | `novation-a-station-flash-220000-2263ff-factory-banks.bin` | 25,600 | `4e9692991ab4a99a7b8d61b4e014268c79b3005bced9b13e5e515b8ad4047e5f` | a copy on the [Internet Archive: novation-a-station-factory-programs-and-demo](https://archive.org/details/novation-a-station-factory-programs-and-demo) |
| R6 | factory bank 1 as the same unit dumped it under 1.0.06 (byte 43 as it was) | `novation-a-station-factory-bank-1-program-dumps-os1.0.06.syx` | 13,500 | `e015f33d5c59ec5c0ddf1637beb6143e4a6c81f30cceaa26fc3a40672480af90` | a copy on the [Internet Archive: novation-a-station-factory-programs-and-demo](https://archive.org/details/novation-a-station-factory-programs-and-demo) |
| R7 | the demo song area, 0x239000–0x23FFFF | `novation-a-station-flash-239000-23ffff-demo-song-area.bin` | 28,672 | `27733aecba21d3adf2aa53dcb0466607c03fa461e7a848629b635e839adbd179` | a copy on the [Internet Archive: novation-a-station-factory-programs-and-demo](https://archive.org/details/novation-a-station-factory-programs-and-demo) |
| R8 | the factory demo song as a Standard MIDI File (R7's song) | `novation-a-station-factory-demo-song.mid` | 9,044 | `14e117ae669299c0f46ff1980b344f27f932acb47c7b1f98e1ba8d22744a74c4` | a copy on the [Internet Archive: novation-a-station-factory-programs-and-demo](https://archive.org/details/novation-a-station-factory-programs-and-demo) |

## Tools

| ID | Tool | Use |
|---|---|---|
| T1 | GNU binutils built for `h8300-elf` (`objdump`) | disassembly |
| T2 | Our own Python | the decoder, a checker for every block sum and the start and end messages, and a printer for the transmit tables |
| T3 | A MIDI interface and scripts | every "measured" row |
| T4 | Ghidra 12.2 with the H8 processor module from [aleph-void/Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare) (H8/300H, advanced mode) | decompiling the boot, update, key-handling and transmit code; its auto-analysis was seeded with every call target from the binutils listing and every code pointer in the table area, which recovered about 5 KB of panel code reached only through tables |
| T5 | [OS 3.0.03](https://wiki.jamtronix.com/a-station/os-3.0.03/index.md)'s SysEx monitor | the whole-flash read, the RAM measurement and the demo song's timing |
| T6 | the open [dsp56300](https://github.com/dsp56300/dsp56300) emulator and its disassembler | the sound DSP's program |
| T7 | our page [astatdsp.jamtronix.com](https://astatdsp.jamtronix.com), source in [jonnosan/astatdsp](https://github.com/jonnosan/astatdsp) | the OS 3.0.05 update, the DSP program and every test through the page ([os-3.0.03.md](https://wiki.jamtronix.com/a-station/os-3.0.03/index.md), B1–B7) |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| Y1 | [Sound Quest MIDI Quest 13](https://www.squest.com/Products/MidiQuest13/Instruments/NovationA-Station/index.html) | an A-Station driver for the documented SysEx (it assumes OS 2.1.02) |
| Y2 | none found | no public firmware analysis of the A-Station; for the K-Station, [temaniak/Silver-K](https://github.com/temaniak/Silver-K) runs the firmware without describing it |
| Y3 | [Edisyn's A-Station editor](https://github.com/eclab/edisyn/tree/master/edisyn/synth/novationastation) (Guy Rooms) | a patch editor and librarian over the documented SysEx and CCs, both ways; written and tested on OS 2.1.02, as reported in its notes |
| Y4 | [Mariusz-Makowski/naseeditor](https://github.com/Mariusz-Makowski/naseeditor) | a VST3 editor: every patch parameter both ways, `.syx` bank import, dumps from the unit, a patch library |
| Y5 | [kachine/A2Vstation](https://github.com/kachine/A2Vstation) | converts A-Station programs (`.syx`) into V-Station programs |
| Y6 | [temaniak/Silver-K](https://github.com/temaniak/Silver-K) | an emulation of the K-Station and KS on [Gearmulator](https://github.com/dsp56300/gearmulator)'s DSP56300 core, running the owner's firmware (reported); the keyboard sibling, not the A-Station |
| Y7 | [altstrument: A-Station](https://altstrument.org/devices/novation-a-station/) | the custom-firmware directory's page: lists OS 3.0.05 (ours) |
