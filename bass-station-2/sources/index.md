# Bass Station II: sources

## Documents

| ID | Document | Version / date | From | Used for |
|---|---|---|---|---|
| Z1 | Novation Bass Station II User Guide | v5.0, 2025 | Novation/Focusrite download site | the base CC/NRPN list, controls, sync behaviour |
| Z2 | Bass Station II "New Features" guide | v2.5 (25th anniversary, 2018) | Novation/Focusrite download site | byte-level greeting (`47`) and MTS tuning SysEx; NRPN 0:107–0:111 |
| Z3 | Bass Station II "New Features" guide | v4.14 "AFX Mode" (2019) | Novation/Focusrite download site | the AFX overlay SysEx block `49`–`4F`; NRPN 0:112–0:118, 0:77, 0:84 |

## Firmware builds read

Images are never in this repo (the firmware is the maker's). Listed for identification only.

| ID | Build / version | Size | SHA-256 | From |
|---|---|---|---|---|
| B1 | pre-AFX, reports **v1.605** | 73,783 B | `99bed0913afdd59fcd92c635c134c5f762ff507a3890135ce60e95adc6c97a73` | bundled in Novation's legacy "Librarian & Firmware Updater" desktop app |
| B2 | **v4.14** (build 673) | 76,951 B | `0a3425f4688a4e44e1013c45b783e1e29bc92ed3a9c82ff7185257594d93dec4` | Novation Components firmware catalog |
| B3 | **v4.14.19** (build 675) | 76,995 B | `b7483b4c891ba52baede548072d667cf1113efcf61ddb317482d353f55a185e7` | Novation Components firmware catalog |
| B4 | **v4.15** (build 696) | 75,895 B | `d192776e3869ebe2cb52dd4641292540d1d97c31801ab38916a4f017fe873910` | Novation Components firmware catalog |

The distribution files are SysEx streams (see [boot-and-firmware.md](https://wiki.jamtronix.com/bass-station-2/boot-and-firmware/index.md)); each decodes to a flat
ARM Cortex-M image at `0x08003020`. Novation Components exposes a public firmware catalogue over HTTPS that lists
every build and a per-build download; no account is needed to read it.

## Tools

Standard reverse-engineering tools only: a headless ARM:Cortex disassembler/decompiler for the placed image, and a
short script to split the SysEx stream and unpack the 7-bit payload per message.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| P1 | [francoisgeorgy/BS2-SysEx](https://github.com/francoisgeorgy/BS2-SysEx) | the reverse-engineered **patch dump** format: the request `F0 00 20 29 00 33 00 40 F7`, a byte-by-byte parameter offset table (154-byte default dump), the two-byte value encoding, the constant bytes |
| P2 | [francoisgeorgy/BS2-Web](https://github.com/francoisgeorgy/BS2-Web) | a browser patch editor built on P1's format |
| P3 | [eclab/edisyn](https://github.com/eclab/edisyn) (Novation Bass Station II) | request/dump opcodes (`40`/`41`/`00`/`01`), the single 0–127 patch bank |
| P4 | [KnobKraft Orm: Bass Station II adaptation](https://github.com/christofmuc/KnobKraft-orm/blob/master/adaptations/Novation_Bass_Station_II.py) | a patch adaptation (version 0.1, 2025) for the free KnobKraft Orm librarian, built on Novation's published SysEx frame |
| P5 | [Patch Base: Bass Station II editor](https://coffeeshopped.com/patch-base/editor/novation/bass-station-ii) | a commercial editor and librarian for Mac and iPad; reported to edit every patch parameter, the Function settings and the AFX overlays, and to import patch and bank SysEx files |
| P6 | [JoeMatt/BassStationIIMaxForLive](https://github.com/JoeMatt/BassStationIIMaxForLive) and [JoeMatt/Max4Live_BassStationII](https://github.com/JoeMatt/Max4Live_BassStationII) | Max for Live devices that control and show the synth's parameters |
| P7 | [Cycling '74: Bass Station II Patch Editor](https://cycling74.com/projects/bass-station-ii-patch-editor) | a Max patch (2014) that reads the SysEx patch dump into an on-screen panel and sends CCs back |
| P8 | [jakubthedeveloper/BS2LFO2](https://github.com/jakubthedeveloper/BS2LFO2) | a REAPER plug-in that steps LFO 2's waveform and speed over MIDI |
| P9 | [altstrument.org: Bass Station II](https://altstrument.org/devices/novation-bass-station-ii/) | the custom-firmware directory's entry: no third-party firmware known; it lists [BS2-Web](https://altstrument.org/firmware/novation-bass-station-ii/bs2-web) |

None of the prior art covers the firmware, the message-class architecture, the bootloader-entry command, the
Identity Reply, the undocumented class-`0x33` commands, or the layout of the AFX overlay body ([Patch Base](https://coffeeshopped.com/patch-base/editor/novation/bass-station-ii)
edits overlays but publishes no format) — those are from the firmware read recorded here. The A-Station (a different Novation synth, in this repo) shares the `00 20 29` manufacturer ID but
**not** this SysEx format or CPU (it is an H8/300H; the BS2 is ARM Cortex-M3).
