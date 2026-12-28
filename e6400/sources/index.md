# E6400: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| W1 | E-mu, *Remote Preset Editing via MIDI SysEx* | Draft #30, EOS 4.00, 17 Feb 1999, 61 pp. | [deepsonic.ch](https://www.deepsonic.ch/deep/docs_manuals/e-mu_eos_remote_sysex.pdf) | the documented SysEx protocol and parameter IDs |
| W2 | E-mu, *EOS 4.0 operation manual* | 422 pp.; covers the E6400, E4X, e-64 and the Ultras | [audiofanzine](https://medias.audiofanzine.com/files/e-mu-eos-4-manual-476441.pdf) (byte-identical at [deepsonic.ch](https://www.deepsonic.ch/deep/docs_manuals/e-mu_eos_4.0_manual.pdf)) | MIDI behaviour, MMC, Magic Load, sample dump, diagnostics, OS update |
| W3 | E-mu, *EOS 4.0 manual addendum* | May 1999, 22 pp. (E-mu's `eos401ma.zip`) | [E-mu's download page, via the Wayback Machine](http://web.archive.org/web/20000829141707id_/http://www.emu.com:80/download/eos401ma.zip) | Resident (CPU) Flash |
| W4 | E-mu, *EOS technical documents* | 318 pp.: service notes, OS version history, boot ROM and flash notes, parts lists, schematic SK524 "680x" rev C (1 Oct 1997, PDF pages 236–258) | [deepsonic.ch](https://www.deepsonic.ch/deep/docs_manuals/e-mu_eos_technical_documents.pdf) | the whole of [hardware.md](https://wiki.jamtronix.com/e6400/hardware/index.md); flash requirements; diagnostics |
| W5 | E-mu, *E-Loader Operation Manual* | Rev. A, 16 pp. | an owner's copy (no public link known) | the OS-over-MIDI procedure (Ultra) |
| W6 | E-mu, *SysEx specification for the Proteus 2000 family* | v2.2, 2003, 84 pp. | [archive.org](https://archive.org/details/synthmanual-e-mu-proteus-family-sysex-spec) | comparison: the remote front panel and LCD dump other E-mu products document |
| W7 | E-mu, *Emulator IV operation manual* (FI460) | 1994, 339 pp. | [audiofanzine](https://medias.audiofanzine.com/files/eiv-operation-manual-480432.pdf) | background (the earlier board's output spec) |
| W8 | MMA, *MIDI 1.0 Detailed Specification* | Sample Dump Standard, MIDI Machine Control, File Dump, Identity Request | MMA / MIDI Association | universal messages |
| W9 | Sonicstate, "E-mu ships EOS Link software" | 26 Oct 1999 | [sonicstate.com](https://sonicstate.com/news/1999/10/26/e-mu-ships-eos-link-software/) | what EOS Link was |
| W10 | E-mu, *Proteus X operation manual* | — | E-mu's software manual (no stable link recorded) | the byte-swapped `.b4e` banks on DOS floppies |
| W11 | E-mu, *EOS 4.6 addendum* | — | an owner's copy (no public link known) | what a Multisetup holds (Ultra) |
| W12 | HxC, *Gotek floppy emulator firmware manual*, settings page | 2026 | [hxc2001.com](https://hxc2001.com/) | the "E-mu ESI/EOS" interface mode (menu 0, setting 1B) |
| W13 | E-mu, *EOS 4.7 addendum* | Ultra only | [deepsonic.ch](https://www.deepsonic.ch/deep/docs_manuals/e-mu_eos_4.7_addendum.pdf) | FAT disks and their naming (not on the Classic) |
| W14 | E-mu / Ray Bellis, *SMDIPepTalk — Remote Control of the Emulator-IV Series via MIDI/SMDI* | v1.1 (E-mu, 24 Jun 1996) → v1.2a-rpb (Ray Bellis, 2024–2026) | Ray Bellis (his updated, reverse-engineered copy of E-mu's 1996 document — the same unpublished 1996 doc referenced by [eosed (Y2)](#prior-art) and [midimachines (Y16)](#prior-art); no public link) | the `0x30` graphics-command family, the firmware-grounded `0x7F` sub-commands, the LED (`0x42`/`0x60`) and transport-button (`0x51`–`0x57`/`0x67`) enumerations, the flow-control heartbeat, and corrections to the 1996 spec (message type at byte 5; `0x60` not `0x44`; `0x53` unused). The items we have confirmed on our own unit are marked as confirmed on the pages; the rest are Ray's reverse-engineering, noted as unverified on our hardware |

## Firmware builds read

None of these files are in this repo. Check your own copy against the SHA-256.

| ID | Build | File | Size (bytes) | SHA-256 | Where from |
|---|---|---|---|---|---|
| R1 | **EOS 4.62 Classic** (the main subject) | `Emu_EOS_v462_classic_update.zip` (OS floppy, Classic Flash Prep floppy, DOS writers) | 1,116,758 | `a23885962ef65423241ee5f1a24eae696b8f508acf31b7c8ac117ef1c86fb536` | community archive of E-mu's release |
| R2 | EOS 4.62 Classic OS floppy (inside R1) | `eos462update.img` | 1,474,560 | `cd9f2d925db36313fbe0498c12a6091523b7afbc73da47793bad4b35cc6e8d86` | R1 |
| R3 | Classic Flash Prep v1.0 floppy (inside R1) | `eos462flashprep.img` | 1,474,560 | `6a6a96f7d06ef8ff04c6f260285b0096c626c242b953ef7d823623d034067fa5` | R1 |
| R4 | **Full 2 MB Classic flash dump: boot v2.0a + EOS 4.62** (its OS half byte-identical to R2's) | raw SIMM image | 2,097,152 | `36e419044134c20b507c03976f5221aa06eddd9b6c328d4e0f5770224045291e` | an owner's dump, shared in an E-mu owners' group |
| R5 | EOS 4.10a Classic | `EOS410CL.EXE` | 1,048,331 | `7a8e1510d1f6f4a0d1fef9235a20e8c3ed1e315a3336e2fdd839e28b912f28e2` | [E-mu's download page, via the Wayback Machine](http://web.archive.org/web/20000829141657id_/http://www.emu.com:80/download/EOS410CL.EXE) |
| R6 | EOS 4.61 (**Ultra**, ColdFire; compared only) | `EOS_V461.EXE` | 1,480,228 | `d7bb4af91d5b15d25162412cdc1c3348042d99ba3d6523a0d5e8bf8f3055eb57` | [E-mu's download page, via the Wayback Machine](http://web.archive.org/web/20010723152804id_/http://www.emu.com:80/download/EOS_V461.EXE) |
| R7 | Ultra FLASH Prep v1.0 (Ultra boot loader inside; compared only) | `FLASHPRP.EXE` | 1,480,228 | `dafa55d80b9bb2031752d710c51bc07ba89fbb5ca6215c5745f2a5e9dd2ca47b` | [E-mu's download page, via the Wayback Machine](http://web.archive.org/web/20010622011552id_/http://www.emu.com:80/download/FLASHPRP.EXE) |
| R8 | Ultra "EOS Primary Loader" 01f05 (compared only) | raw loader image | 131,072 | `02003584c53810c3c164acfdd82947b299ce6a9b295ee256ace71865ac21a6b5` | an owner's dump, shared in an E-mu owners' group |

## Tools

| ID | Tool | Use |
|---|---|---|
| T1 | Ghidra 12.2, 68020 processor | EOS 4.62 loaded at 0x10000 with the hardware regions as memory blocks (7,056 functions); boot v2.0a loaded at 0 (305 functions) |
| T2 | Our own Python scripts | unpacking the DOS writers and the Ultra LZ77 format, the absolute-address sweep behind the memory map, the reachability walk of the boot block |
| T3 | A MIDI interface and a Python script | every "measured" row: messages sent to the unit and replies timed |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| Y1 | [lentferj/mpc2emu](https://github.com/lentferj/mpc2emu) | the `.E4B` bank format and the EMU3 disk filesystem, measured against E4XT hardware; builds disk and CD images |
| Y2 | [lentferj/eosed](https://github.com/lentferj/eosed) | a terminal editor for EOS samplers over the documented SysEx, with a front-panel mode for the remote panel ("PEPtalk", product `7F`): keys, wheel and the 240×64 screen, reverse-engineered on an E4XT Ultra (EOS 4.70); reports E-mu's name for the protocol and its 1996 document |
| Y3 | [dagargo/emu3fs](https://github.com/dagargo/emu3fs) | a Linux kernel module that mounts EIII and EIV disks |
| Y4 | [rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta) | an unofficial EOS 4.71 for the **Ultra**, distributed as a patch to your own 4.70 image; documents the Ultra image header, the LZ77 codec and the H-chip filter coefficients |
| Y5 | [nkrypth/eosflash](https://github.com/nkrypth/eosflash) | a CLI for Classic and Ultra firmware: unpacks E-mu's DOS writers, splits full flash images, writes floppies |
| Y6 | [emu.tools](https://emu.tools/) (Ray Bellis) | a web re-implementation of E-mu's E-Loader (OS over MIDI, Ultra), with the `.dli` OS-file header and its compression, and an EMU3/`.E4B` viewer; and [e-remote](https://www.emu.tools/#/e-remote), a browser front panel over the remote panel ("PEPtalk", product `7F`): keys, wheel, LEDs, full and run-length-coded screen reads. Ray also shared his updated **SMDIPepTalk** document ([W14](#documents)), the source for our `0x30` graphics-command decode, the firmware-grounded `0x7F` sub-commands, and the LED/transport enumerations |
| Y7 | [jake9050/emuCtrlr](https://github.com/jake9050/emuCtrlr) | a Ctrlr editor panel for EOS samplers |
| Y8 | [Dave Rossum, *AWE32/EMU8000 Programmer's Guide*](https://github.com/qb40/sound-blaster-awe32/blob/master/DOC/EMU8KPGM.PDF) | the effects chip (documented for the AWE32, not for EOS's use of it) |
| Y9 | [Mistahbrock/EMU3-Editor](https://github.com/Mistahbrock/EMU3-Editor) and [EMU3-Disk-Manager](https://github.com/Mistahbrock/EMU3-Disk-Manager) | `.E4B` read/write, EIII/ESi banks, EMU3 disk images, SMDI over SCSI; written against an E6400 on EOS 4.62 |
| Y10 | [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) (`format/emu/emulator4`) | `.E4B` read and write, EMU3 CD and disk images; some fields checked on an E4XT |
| Y11 | [FireNX70/sampler_doc](https://github.com/FireNX70/sampler_doc) (`E-MU/`) | field-by-field `.E4B` and EMU3 notes, an ImHex pattern, and the parameter enums (filter types, LFO shapes, cord sources and destinations); checked on an E4 with EOS 4.10a |
| Y12 | [covert-skunkworks/E-mu-systems-Floppy-Image-Tool](https://github.com/covert-skunkworks/E-mu-systems-Floppy-Image-Tool) | EOS bank floppies and DOS floppies, read and write, including the floppy byte swap |
| Y13 | [Strikelesss/OpenSoundbankConverter](https://github.com/Strikelesss/OpenSoundbankConverter) | `.E4B` including sequences and a master-setup structure |
| Y14 | [dagargo/emu3bm](https://github.com/dagargo/emu3bm) | EIII bank manager; the sample-flag bit definitions |
| Y15 | [bmxcode/samplerdisc](https://github.com/bmxcode/samplerdisc) (`docs/formats/emu3.md`) | EMU3 CD images in depth |
| Y16 | [midimachines, "Talking SysEx with E-MU Ultra" (30 Apr 2016)](https://midimachines.wordpress.com/2016/04/30/arduino-midi-and-sampler-ultra-series/) | the first public capture of the remote panel's session handshake and key messages, on an Ultra |
| Y17 | [chrispurusha/EmuUtility](https://github.com/chrispurusha/EmuUtility) | a macOS front-panel app over the remote panel (session, keys, wheel, full and delta screen reads); notes from an E5000 |
| Y18 | [uweseimet/scsi2pi](https://github.com/uweseimet/scsi2pi) | SCSI2Pi, the successor to PiSCSI: a SCSI target daemon, `s2pctl`, and the `s2pexec` initiator that sends any SCSI command (FULLSPEC boards) |
| Y19 | [PiSCSI/piscsi](https://github.com/PiSCSI/piscsi) and [PiSCSI/piscsi-hw](https://github.com/PiSCSI/piscsi-hw) | the Raspberry Pi SCSI interface boards, their schematics (including the termination power) and the original target software |
| Y20 | [rdmark/OpenSMDI](https://github.com/rdmark/OpenSMDI) | an open implementation of SMDI, the message layouts the sample transfers follow |
| Y21 | [nkrypth/emuclassic_2MB_eos_flashrom_clone](https://github.com/nkrypth/emuclassic_2MB_eos_flashrom_clone) | a 2 MB flash board for Classic EIV and E4 units, two 29F800BB programmed off the unit, so units with smaller flash can run EOS 4.x (a prototype, by its author's account) |
| Y22 | [JohnnyGadget/E4_Open_Interface](https://github.com/JohnnyGadget/E4_Open_Interface) | a Python preset editor for EOS samplers over SysEx (pre-release) |
| Y23 | [altstrument: E6400](https://altstrument.org/devices/e-mu-e6400/) | the custom-firmware directory's page for the E6400; no firmware listed on it |
| Y24 | [awesome-music-gear-firmware: E-mu](https://github.com/Lapin/awesome-music-gear-firmware#e-mu) | the list's E-mu section: EOS 4.63 (ours) |
| Y25 | [iso_to_samplers](https://github.com/jenlun/iso_to_samplers) | converts Akai S1000/S3000, EIII, EOS and Roland S-750/760/770 CDs and Emulator X banks into E6400 Ultra hard-disk images (E4B banks on EMU-fs SCSI images, or one FAT disk for EOS 4.7+) |
