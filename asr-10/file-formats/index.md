# Ensoniq ASR-10 and EPS-16 Plus: file and filesystem formats

What user data the device stores and how. The firmware image format is in
[boot-and-firmware.md](https://wiki.jamtronix.com/asr-10/boot-and-firmware/index.md); how a dump travels over MIDI is in the midi-* files. This
file is the data once it is off the wire or off the disk.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | sample RAM (SIMMs) | instruments, sequences, songs, effects, audio tracks | lost at power-off | documented |
| M2 | 3.5-inch floppy | the Ensoniq file system: ASR HD 1,600 KB, EPS DD 800 KB; the ASR also reads DD | Load and Command pages | reported ([jforsten/epslin](https://github.com/jforsten/epslin)) |
| M3 | SCSI disk, removable or CD-ROM | the same file system on larger volumes; files up to about 33 MB | Command pages; SP-3 option | documented (service manual, error 17); reported ([dudumil/Ensoniq-ASR-10-Emulator](https://github.com/dudumil/Ensoniq-ASR-10-Emulator)) |
| M4 | Foreign disks (OS 3.00 and later) | Akai and Roland sample disks, translated on load | Load page | reported ([Ensoniq EPS/ASR knowledge base](https://ensoniqsamplers.com/epsasr/026.html)) |

## Formats

### Disk geometry

| ID | Disk | Geometry | Tag |
|---|---|---|---|
| G1 | EPS, EPS-16 Plus | 80 tracks, 2 sides, 10 sectors of 512 bytes: 1,600 blocks | reported ([Young Monkey](https://www.youngmonkey.ca/nose/audio_tech/synth/Ensoniq-DiskFormats.html)) |
| G2 | ASR | 80 tracks, 2 sides, 20 sectors of 512 bytes: 3,200 blocks | reported ([jforsten/epslin](https://github.com/jforsten/epslin)) |
| G3 | Block number | (track × 2 + side) × sectors per track + sector | reported ([Young Monkey](https://www.youngmonkey.ca/nose/audio_tech/synth/Ensoniq-DiskFormats.html)) |
| G4 | "SuperDisk" images | larger floppy images for emulators: 2,550 KB for the EPS-16 Plus, 5,100 KB for the ASR | reported ([jforsten/epslin](https://github.com/jforsten/epslin)) |

### Layout

| ID | Block | Contents | Tag |
|---|---|---|---|
| L1 | 0 | unused, filled with `6D B6` | reported ([Young Monkey](https://www.youngmonkey.ca/nose/audio_tech/synth/Ensoniq-DiskFormats.html)) |
| L2 | 1 | device ID block: sectors per track, heads, cylinders, bytes per block, block count, the disk label, signature `ID` | reported ([Young Monkey](https://www.youngmonkey.ca/nose/audio_tech/synth/Ensoniq-DiskFormats.html)) |
| L3 | 2 | OS block: free blocks, OS version if an OS is on the disk, signature `OS` | reported ([Young Monkey](https://www.youngmonkey.ca/nose/audio_tech/synth/Ensoniq-DiskFormats.html)) |
| L4 | 3–4 | root directory of 26-byte entries, ending `DR`: 39 entries by [jforsten/epslin](https://github.com/jforsten/epslin), 19 a block (38) by [Young Monkey](https://www.youngmonkey.ca/nose/audio_tech/synth/Ensoniq-DiskFormats.html) | reported |
| L5 | 5 on | FAT: 3-byte entries, 170 a block; 0 free, 1 end of file, 2 bad block, else the next block; as many blocks as the volume needs | reported ([Young Monkey](https://www.youngmonkey.ca/nose/audio_tech/synth/Ensoniq-DiskFormats.html), [jforsten/epslin](https://github.com/jforsten/epslin)) |

### Directory entry (26 bytes)

| ID | Bytes | Contents | Tag |
|---|---|---|---|
| E1 | 1 | type-dependent | reported ([Young Monkey](https://www.youngmonkey.ca/nose/audio_tech/synth/Ensoniq-DiskFormats.html)) |
| E2 | 2 | file type | reported ([Young Monkey](https://www.youngmonkey.ca/nose/audio_tech/synth/Ensoniq-DiskFormats.html)) |
| E3 | 3–14 | name, 12 characters | reported ([Young Monkey](https://www.youngmonkey.ca/nose/audio_tech/synth/Ensoniq-DiskFormats.html)) |
| E4 | 15–16, 17–18 | blocks in the file; contiguous blocks (big-endian) | reported ([Young Monkey](https://www.youngmonkey.ca/nose/audio_tech/synth/Ensoniq-DiskFormats.html)) |
| E5 | 19–22 | first block | reported ([Young Monkey](https://www.youngmonkey.ca/nose/audio_tech/synth/Ensoniq-DiskFormats.html)) |

### File types

| ID | Code | Type | Tag |
|---|---|---|---|
| T1 | `01`–`09` | EPS: OS, sub-directory, instrument, bank, sequence, song, SysEx, parent pointer, macro | reported ([jforsten/epslin](https://github.com/jforsten/epslin), [Young Monkey](https://www.youngmonkey.ca/nose/audio_tech/synth/Ensoniq-DiskFormats.html)) |
| T2 | `17`–`1B` | EPS-16 Plus: bank, effect, sequence, song, OS | reported ([jforsten/epslin](https://github.com/jforsten/epslin)) |
| T3 | `1C`–`22` | ASR-10: sequence, song, bank, audio track, OS, effect, macro | reported ([jforsten/epslin](https://github.com/jforsten/epslin)) |

The two sources disagree on the order of `17`–`1B`: [Young Monkey](https://www.youngmonkey.ca/nose/audio_tech/synth/Ensoniq-DiskFormats.html) lists effect, instrument, bank, effect, OS; [jforsten/epslin](https://github.com/jforsten/epslin), a tool in use, lists bank, effect, sequence, song, OS. Instruments of all three models use type `03`.

### PC image and file formats

| ID | Extension | What it is | Tag |
|---|---|---|---|
| P1 | `.EDE`, `.EDA` | Giebler disk image: a 512-byte header with a table of skipped (all-zero) blocks, then the disk; EPS up to 1,585 blocks, ASR up to 3,167 | reported ([Ensoniq EPS/ASR knowledge base](https://ensoniqsamplers.com/epsasr/012.html)) |
| P2 | `.EFE`, `.EFA` | Giebler file image: a 512-byte header, then one Ensoniq file | reported ([Ensoniq EPS/ASR knowledge base](https://ensoniqsamplers.com/epsasr/012.html)) |
| P3 | `.GKH` | an older image with a short header, disk or file, no block alignment | reported ([Ensoniq EPS/ASR knowledge base](https://ensoniqsamplers.com/epsasr/012.html)) |
| P4 | `.INS` | the same as `.EFE` under another name | reported ([Ensoniq EPS/ASR knowledge base](https://ensoniqsamplers.com/epsasr/012.html)) |

### OS installer

The OS 3.53 file that circulates (R2 in [sources.md](https://wiki.jamtronix.com/asr-10/sources/index.md#firmware-builds-read)) is a Windows installer, not a disk image. What it holds, from the code:

| ID | Layer | What it is | Tag |
|---|---|---|---|
| N1 | Wrapper | a 16-bit Windows self-extractor (MZ, then NE at `0x100`), with an archive appended at file offset `0x5F00` (`ARCV`/`BLCK` records) holding eight files | code |
| N2 | Compression | the OS file in the archive is stored with method `0x21`: LZHUF (adaptive Huffman over LZSS, 4,096-byte window filled with spaces, write cursor `0xDC3`, symbol `256` ends the stream, `257`–`286` are matches of 3 to 32 bytes) | code |
| N3 | The payload | `asr353os.eda`, 275,457 bytes: an Ensoniq disk image as written by Chicken Systems' tools (banner `ASR-10 Disk`, label `ASR353OID`), not a second container | code |
| N4 | The OS inside | a RAM overlay for the boot ROM, in two code segments (see the [Ghidra quick start](https://wiki.jamtronix.com/asr-10/boot-and-firmware/index.md#ghidra-quick-start)), plus the effect catalogue of the ESP | code |

### Tools

| ID | Tool | Reads, writes | Tag |
|---|---|---|---|
| W1 | [jforsten/epslin](https://github.com/jforsten/epslin) and its fork [handsthatstrike/EpsLinNeo](https://github.com/handsthatstrike/EpsLinNeo) | floppies, SCSI and CD media, IMG, EDE/EDA, EFE files; formats disks | reported |
| W2 | [thoralt/ensoniqfs](https://github.com/thoralt/ensoniqfs) ([SourceForge](https://sourceforge.net/projects/ensoniqfs/)) | Total Commander plug-in: disks, ISO, IMG, BIN, GKH, EDE, EDA, EDT, EDV | reported |
| W3 | [mikewolak/epstool](https://github.com/mikewolak/epstool) | images, HFE, EFE import and export | reported |
| W4 | [kmi9000/asr10utils](https://github.com/kmi9000/asr10utils) | disks and files of the EPS, EPS-16 Plus and ASR | reported |
| W5 | [alfnot/asrepstool](https://github.com/alfnot/asrepstool) | WAV to EFE, HFE images for the ASR-10 and EPS-16 Plus | reported |
| W6 | [EnDiskEx](https://sourceforge.net/projects/endiskex/) | bulk extraction from raw, GKH, EDE and EDA images | reported |
| W7 | [Giebler Enterprises](https://www.giebler.com/) | EDE (disk extractor) and EDM (disk manager), DOS | reported |
| W8 | [Chicken Systems Translator](https://www.chickensys.com/translator/) | converts to and from Ensoniq formats | reported |
| W9 | [Awave Studio](https://www.fmjsoft.com/awavestudio.html) | reads EPS-16 Plus and ASR-10 CDs and floppy images | reported |
| W10 | [R-Massive Ensoniq archive tools](https://zine.r-massive.com/ensoniq-asr-eps-archive/) | WAV2EFE, EFE2WAV, image converters | reported |
