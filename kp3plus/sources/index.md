# KP3+: sources

## Documents

| ID | Title | Version / date | Where from | Used for |
|---|---|---|---|---|
| D1 | [KP3+ owner's manual](https://www.korg.com/us/support/download/manual/0/124/1951/) | Korg | korg.com support | the panel, the CC/note control map, the MIDI channel, sampling and the card files |
| D2 | [KP3+ MIDI implementation](https://www.korg.com/us/support/download/manual/0/124/2687/) | Korg (text) | korg.com support | the SysEx header and function codes, the 7-into-8 packing, and the TABLE 1/2/3 dump-payload maps |
| D3 | KP3+ Editor owner's manual | Korg (Win XP–8 / OS X era) | a dealer mirror | the librarian's receive/transmit model (whole dumps on an explicit press; no live parameter change) |

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| FW1 | System Updater **1.04** (8 July 2016) — the `KORG SYSTEM FILE` payload | 262,144 bytes (payload; the `.VSB` file is 262,400) | `1556b6f9a718393a95eef3d7dc39defd1c9f6e2afaaf244f84c62d3765e0913b` | [the maker's updater download](https://cdn.korg.com/us/support/download/files/095b12496981eb697337566553876bfd.zip) |

This is a maker-issued update file; the hash is of the extracted payload so you can check your own. The decoded
image is **never** stored in this repo.

## Tools

- Ghidra with the H8 processor module from [aleph-void/Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare) on
  the raw payload (big-endian, advanced mode, base `0x0`, entry `0x210`).
- A multi-target `objdump` for per-function cross-checks against the raw bytes.

- [kpand0ra](https://github.com/jonnosan/kpand0ra), our own page and firmware addition: the updates measured here were made through it, and its SysEx read a unit's memory.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| PA1 | [JoseJX/KaossPad](https://github.com/JoseJX/KaossPad) | a C parser for the `.p3a` all-data card file: the `KP3F`/`GLOB`/`PROG`/`SMPL` block structure and the raw 48 kHz 16-bit stereo sample audio (it maps the samples and leaves the settings fields open) |
| PA2 | [Korg KP3 service manual](https://www.manualslib.com/manual/1061558/Korg-Kp3.html?page=7) | the older KP3: its power-on combinations, the test program with its error codes and cables, the preset load and the pad calibration; the same scheme as in the KP3+, with differences |
| PA3 | [PaoloEstorm/KP3toKP3Plus](https://github.com/PaoloEstorm/KP3toKP3Plus) | a guide and tool that patch the KP3+ firmware to run on the older KP3, installed with Korg's KP3 updater; reports the hardware differences between the two |
| PA4 | [luna346290024/KP1-KP2-Library-for-KP3-Plus](https://github.com/luna346290024/KP1-KP2-Library-for-KP3-Plus) | maps the KP1 and KP2 programs onto the KP3+'s 150, with X/Y remapping for host software |
| PA5 | [bangcorrupt/kaoss-part](https://github.com/bangcorrupt/kaoss-part) ([hackaday.io](https://hackaday.io/project/184899-kaoss-part)) | hacks on a bare KP3 main board: taps its serial MIDI lines with a microcontroller |
| PA6 | [mgmacleod/KP3P4L](https://github.com/mgmacleod/KP3P4L) | a Max for Live controller for the KP3+ (archived) |
| PA7 | [flowernert/korg-kp3-touch-osc](https://github.com/flowernert/korg-kp3-touch-osc) | a TouchOSC layout: program changes and a description of each program's parameters |
