# Ensoniq ASR-10 and EPS-16 Plus: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Ensoniq ASR service manual (ASR-10, ASR-10R, ASR-88), P/N 9312001801 B | November 1995 | [deepsonic.ch](https://www.deepsonic.ch/deep/docs_manuals/ensoniq_asr_service_manual.pdf) | chips, SIMMs, test procedure, error codes, ROM and OS versions and dates |
| D2 | Ensoniq External Command Specifications (EPS, June 1989; EPS-16 Plus v1.30; ASR-10) | 1989–1990s | listed in the [R-Massive Ensoniq archive](https://zine.r-massive.com/ensoniq-asr-eps-archive/); read here only through the projects below | the SysEx protocol |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | ASR-10 boot ROM ("ROM BIOS") **1.50B**, two 27C010 EPROMs: lower (odd bytes) CRC32 `8e437843`, upper (even bytes) CRC32 `b37cd3b6`; joined, upper byte first | 2 × 131,072; 262,144 joined | joined: `fe290ea4e52e7c9d229cc6e19529fdc6e5b33e74ddfcd54345660121a19cabbf` | a community EPROM-dump archive, [DBWBP's synth EPROM dumps](https://dbwbp.com/index.php/9-misc/37-synth-eprom-dumps); the CRC32s match MAME's `asr10` set ([esqasr.cpp](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esqasr.cpp)) |
| R2 | ASR OS **3.53**, as the Chicken Systems DiskWriter installer `asr353os.exe` | 295,581 | `3276bf47f578398d608f2b33e8350f5db66f95c4ae62e8f8a13fbda38d44a571` | owners' circulation (reported); the installer's format is in [file-formats.md](https://wiki.jamtronix.com/asr-10/file-formats/index.md#os-installer) |
| R3 | ASR OS 3.53 disk image `asr353os.eda`, unpacked from R2 | 275,457 | `d6ff7b93f2ad8f3a554597dba692e8627af4b7ecce8748abcf3c03b94380e7fd` | R2, decoded (code) |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | pdftotext | reading the service manual |
| T2 | [Ghidra](https://ghidra-sre.org/) 12.2, its own `68000:BE:32:default` language | both images (R1, R3); see the [Ghidra quick start](https://wiki.jamtronix.com/asr-10/boot-and-firmware/index.md#ghidra-quick-start) |
| T3 | a short LZHUF decoder (the classic public-domain algorithm) | unpacking R2's archive (F-rows in [file-formats.md](https://wiki.jamtronix.com/asr-10/file-formats/index.md#os-installer)) |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [Ensoniq EPS/ASR knowledge base (Rubber Chicken Software)](https://ensoniqsamplers.com/epsasr/026.html) | OS versions and what each changed, hidden diagnostic pages ([article 21](https://ensoniqsamplers.com/epsasr/021.html)), remaining OS faults ([article 20](https://ensoniqsamplers.com/epsasr/020.html)), PC file formats ([article 12](https://ensoniqsamplers.com/epsasr/012.html)), transport over MIDI ([article 6](https://ensoniqsamplers.com/epsasr/006.html)) |
| A2 | [Young Monkey: Ensoniq disk formats](https://www.youngmonkey.ca/nose/audio_tech/synth/Ensoniq-DiskFormats.html) | EPS and EPS-16 Plus disk layout, device ID and OS blocks, directory, FAT, file types |
| A3 | [jforsten/epslin](https://github.com/jforsten/epslin) | EpsLin by Juha Forsten: disk and image tool; ASR geometry and file types |
| A4 | [handsthatstrike/EpsLinNeo](https://github.com/handsthatstrike/EpsLinNeo) | a maintained fork of EpsLin |
| A5 | [thoralt/ensoniqfs](https://github.com/thoralt/ensoniqfs) | EnsoniqFS file system plug-in for Total Commander ([SourceForge](https://sourceforge.net/projects/ensoniqfs/)) |
| A6 | [mikewolak/epstool](https://github.com/mikewolak/epstool) | disk image tool, and a restatement of the EPS SysEx specification ([eps_sysex.md](https://github.com/mikewolak/epstool/blob/main/eps_sysex.md)) |
| A7 | [kmi9000/asr10utils](https://github.com/kmi9000/asr10utils) | Klaus Michael Indlekofer's disk and file utilities |
| A8 | [alfnot/asrepstool](https://github.com/alfnot/asrepstool) | samples to EFE, HFE images |
| A9 | [EnDiskEx](https://sourceforge.net/projects/endiskex/) | bulk extractor for EPS, EPS-16 Plus and ASR images |
| A10 | [Giebler Enterprises](https://www.giebler.com/) | EDE and EDM DOS utilities, sequence converters |
| A11 | [Chicken Systems Translator](https://www.chickensys.com/translator/) | sample format converter |
| A12 | [Awave Studio](https://www.fmjsoft.com/awavestudio.html) | reads EPS-16 Plus and ASR-10 media |
| A13 | [R-Massive Ensoniq ASR/EPS archive](https://zine.r-massive.com/ensoniq-asr-eps-archive/) | conversion tools, list of documents |
| A14 | [summitt/EnsoniqEPS16Plus](https://github.com/summitt/EnsoniqEPS16Plus) | browser sample transfer to the EPS-16 Plus over SysEx; header and status codes |
| A15 | [alextalan/EPS16plusSmasher](https://github.com/alextalan/EPS16plusSmasher) | macOS sample transfer to the EPS-16 Plus, built on the above |
| A16 | [martincurkovic/AKAISDS](https://github.com/martincurkovic/AKAISDS) | sample transfer tool whose notes compare the EPS, EPS-16 Plus and ASR-10 specifications |
| A17 | [MAME esqasr.cpp](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esqasr.cpp) | ASR-10 skeleton driver by R. Belmont: chips, boot ROM 1.5B, memory map |
| A18 | [MAME esq5505.cpp](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esq5505.cpp) | EPS and EPS-16 Plus driver |
| A19 | [dudumil/Ensoniq-ASR-10-Emulator](https://github.com/dudumil/Ensoniq-ASR-10-Emulator) | emulator running the original ROM and OS, with notes on the chips |
| A20 | [peroberg/OpenASR](https://github.com/peroberg/OpenASR) | MAME-based ASR-10 emulation and hardware research |
| A21 | [Wikipedia: Ensoniq ASR-10](https://en.wikipedia.org/wiki/Ensoniq_ASR-10) | specifications, options |
| A22 | [Wikipedia: Ensoniq EPS-16 Plus](https://en.wikipedia.org/wiki/Ensoniq_EPS-16_Plus) | specifications |
| A23 | [Vintage Synth Explorer: ASR-10](https://www.vintagesynth.com/ensoniq/asr-10) | specifications, dates |
| A24 | [I-Machine: Ensoniq ASR-10 reverse engineering](https://www.i-machine.fr/reverse/asr10) | a chapter series on an emulator built from the two boot EPROMs with Ghidra and a 68000 core: the boot ROM's relocation, a memory map, the floppy and the OS loading; its code is private |
| A25 | [NutsoSix/asr-10-studio](https://github.com/NutsoSix/asr-10-studio) | a Windows recreation of the ASR-10 (VST3 and standalone) with a chop editor and sequencer; plays the original effect programs from the owner's own OS disk |
| A26 | [raouldeejay/ensoniq-asr-filemanager](https://github.com/raouldeejay/ensoniq-asr-filemanager) | manages ASR disk images and ZuluSCSI card layouts |
| A27 | [Ensoniq EPS-16 Plus Emulator](https://github.com/dudumil/Ensoniq-EPS-16-Plus-Emulator) | hardware-level emulator of the EPS-16 Plus (68000, ES5505 OTIS, ES5510 ESP, floppy, SCSI) running the original OS; sibling of the already linked ASR-10 emulator for the page's EPS-16 Plus rows |
| A28 | [mardlib/Ensoniq-EPS-16-Plus](https://github.com/mardlib/Ensoniq-EPS-16-Plus) | independent EPS-16 Plus emulator (AU/VST3) built on MAME and Stenerud's 68k core; routes external MIDI through the original MIDI input |
| A29 | [EPSWave](https://github.com/eliggett/EPSWave) | browser (Web MIDI) wavesample uploader/downloader for the EPS-16+ over SysEx; notes SysEx must be enabled on the unit at each power-up (Edit > System > MIDI SysEx) and that a 1 s 44 kHz wavesample takes about a minute to |
