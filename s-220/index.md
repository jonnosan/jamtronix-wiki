# Roland S-220, MKS-100 and S-10

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Roland Corporation |
| I2 | Model(s) covered | the **S-220** (1U rack sampler, 16 voices, four outputs), with its two siblings: the **S-10** keyboard and the **MKS-100** rack, which share one main board without the S-220's output section (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s10.cpp)). All three are 12-bit samplers on 2.8-inch Quick Disks, share Roland model ID `10` and take each other's disks and SysEx dumps (documented). Where a row says "S-10 family" it holds for all three |
| I3 | Firmware studied | S-220 1.04 read 29 Dec 2026, with the MKS-100 1.04 and S-10 2.07 read for their SysEx receivers ([sources.md](https://wiki.jamtronix.com/s-220/sources/index.md#firmware-builds-read)): the start, the MIDI and SysEx receiver with its accepted addresses, the replies. The documents are Roland's owner's manuals |
| I4 | Units examined | none |
| I5 | Findings as of | 29 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | S-220 1987: its MIDI implementation chart is dated 30 Apr 1987 (documented), and [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s10.cpp) gives 1987; reviewed November 1987 (reported: [Music Technology](https://www.muzines.co.uk/articles/roland-s220-sampler/2117)). S-10 1986 and MKS-100 1987 by [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s10.cpp); the MKS-100's chart is dated 18 Oct 1986 (documented) |
| I8 | Latest official firmware | not found in any Roland document; 1.04 is the S-220 build [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s10.cpp) carries (reported), and the unit reports its own version over SysEx ([X12](https://wiki.jamtronix.com/s-220/midi-documented/index.md#X12), documented) |
| I9 | Program storage | One 64 KB program ROM read by an 8032, which has no ROM of its own (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s10.cpp)); IC25 on the S-220; whether it is socketed is not known; settings and parameters in 8 KB of battery RAM ([H4](https://wiki.jamtronix.com/s-220/hardware/index.md#H4)) |
| I10 | Update path | Not known; no Roland document describes one; the Quick Disk carries sounds and settings, never the program (documented: [file-formats.md](https://wiki.jamtronix.com/s-220/file-formats/index.md#storage)); a ROM swap is the likely route (inferred) |
| I11 | Tools to start with | Ghidra's built-in `8051:BE:16:default` on the 64 KB ROM at 0 (code); our labels file is in the [Ghidra quick start](https://wiki.jamtronix.com/s-220/boot-and-firmware/index.md#ghidra-quick-start); [MAME's `s220`, `mks100` and `s10` skeletons](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s10.cpp) give the external memory map but run nothing yet (reported); [ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) reads S-10 family SysEx dumps (reported) |
| I12 | Hazards | SysEx writes act at once and can erase without asking (documented); DT1 overwrites wave data and parameters, the write switch commits the edit buffer, and the initialise command resets parameter blocks ([X13](https://wiki.jamtronix.com/s-220/midi-documented/index.md#X13), [X25](https://wiki.jamtronix.com/s-220/midi-documented/index.md#X25)); ENTER held with MIDI resets the MIDI functions ([menu-map.md](https://wiki.jamtronix.com/s-220/menu-map/index.md#K1)); everything lives in battery RAM, whose cell Roland asks to replace every five years (documented); a factory test mode is in the code, its entry not known ([B5](https://wiki.jamtronix.com/s-220/boot-and-firmware/index.md#B5)) |
| I13 | How a custom build gets in | A programmed 64 KB EPROM in place of the program ROM (inferred from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s10.cpp)'s ROM region); undone by refitting the original (inferred); no custom firmware for the family is known |

Rows I9 to I13 are the device's firmware starter: the wiki shows each one's first clause, up to the first `;`, in a box
at the top of the device page.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete at the level of the S-220 owner's manual: channel messages, Roland SysEx with model `10`, the normal-mode address map (wave and performance parameters, status, commands, edit control, LCD buffers, wave data) and the bulk-dump mode; MKS-100 and S-10 differences noted | [midi-documented.md](https://wiki.jamtronix.com/s-220/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found: S-220 1.04 accepts fewer addresses than Roland documents, not more; the LCD buffers and five other edit-control addresses are not answered | [midi-undocumented.md](https://wiki.jamtronix.com/s-220/midi-undocumented/index.md) |
| S3 | Hardware and memory map | chips and the 8032's external map from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s10.cpp); I/O and specifications from the manual | [hardware.md](https://wiki.jamtronix.com/s-220/hardware/index.md) |
| S4 | Boot and firmware update | ROM names from MAME; the start and a factory test mode in the code; no power-on key or update path in the manuals; Ghidra quick start | [boot-and-firmware.md](https://wiki.jamtronix.com/s-220/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | Quick Disk contents and types from the manual; the 12-bit wave word and the parameter layouts from the SysEx map; the disk's own format not decoded | [file-formats.md](https://wiki.jamtronix.com/s-220/file-formats/index.md) |
| S6 | Menu map | the play, edit, sampling, disk and transfer modes from the manual; a script can enter every edit mode, step through parameters, change values and write the LCD by documented SysEx | [menu-map.md](https://wiki.jamtronix.com/s-220/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Roland documents a remote panel for the S-220**: SysEx at `00 11 00` changes edit mode (0 play to 11 utility), moves the parameter cursor as the BWD, FWD, F1 and F2 keys do, sets MIN, MAX or CANCEL, and turns the alpha dial by a signed step; the unit answers each change with the new value | documented |
| F2 | **The LCD can be written over MIDI**: two 16-character message buffers at `00 11 10` and `00 11 20`, shown or cleared by an LCD control command at `00 11 09`; the buffers can be requested back | documented; S-220 1.04 does not answer these addresses ([where it differs](https://wiki.jamtronix.com/s-220/midi-documented/index.md#where-the-unit-differs-from-the-documents)) |
| F3 | **The unit names its own firmware**: a request for `00 09 30`, 16 bytes, returns the model and version as ASCII | documented |
| F4 | The whole sample memory is reachable over SysEx: four banks of 32,768 twelve-bit words at `02 00 00` to `11 7F 7F`, two MIDI bytes a word, in normal mode or through a separate bulk-dump mode with one-way and handshake transfers. No MIDI Sample Dump Standard | documented |
| F5 | One SysEx family for three models: model ID `10` and the device ID is the basic channel; the S-220 adds the edit control, LCD and version blocks, which the MKS-100 manual's map does not have | documented |
| F7 | **The firmware answers less than the manual documents**: S-220 1.04 takes RQ1 and DT1 only for the address regions `00 00`–`00 03`, `00 08`, `00 09`, `00 10` and `00 11 00`–`03`; the LCD buffers, LCD control and four other edit-control addresses are rejected. The MKS-100 1.04 and S-10 2.07, the newer, take fewer still (no `00 10` or `00 11`) | code |
| F8 | **A factory test mode** is in the S-220 code, with a ROM-version check and a MIDI IN to OUT loop test; no manual mentions it, and its entry was not traced | code |
| F6 | An 8032 at 12 MHz with Roland's RF5C36 sampler chip, a Fujitsu Quick Disk controller, a 16×2 LCD and 8 KB of battery RAM; the S-220 adds a BU3905 output control for its four outputs | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s10.cpp)) |

Related: the [S-550 and S-330](https://wiki.jamtronix.com/s-550/index.md), Roland's next sampler generation, use the same Roland SysEx scheme with
model `1E` and the same RF5C36 / SA-16 sampler chip family. Across models: [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/s-220/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
