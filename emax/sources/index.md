# Emax: sources

## Documents

| ID | Title | Version and date | Where from | Used for |
|---|---|---|---|---|
| D1 | Emax Service Manual, searchable copy | E-mu, 1987 (the manual is version 2.0) | [Internet Archive](https://archive.org/details/e-mu_systems_emax_service_manual_searchable) | interfaces, MIDI chart, Supermode, theory of operation, E-chip, parts |
| D2 | Emax Diagnostics and Trims (12-bit Digital Sound System) | E-mu, 1987; edited by the Emulator Archive, 1999 | [Internet Archive](https://archive.org/details/E-mu-EMAX-Diagnostics) | boot LED tests, hidden diagnostics, trims, common faults, functional test |
| D3 | Emax Owner's Manual, by Craig Anderton | version 2.0, E-mu 1986; edited by the Emulator Archive, 2001 | [vintagesynth.com](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf) | modules and functions, MIDI set-up, Special functions, MIDI chart of 16 Dec 1986 |
| D4 | Emax SE Update Manual, rev A (filed as "Emax SE BIOS Upgrade Instructions & Manual") | E-mu, 1988, part FI349 rev A; enhanced by the Emulator Archive, 2000 | [Internet Archive](https://archive.org/details/EmaxSEBiosUpgrade) | the SE update steps and what the SE adds; the same text as D11 |
| D11 | Emax SE Update Manual, rev C | E-mu, 1988, part FI349 rev C | [Internet Archive](https://archive.org/details/emax-se-update-manual-rev-c) | SE update steps, digital effects, stack presets, MIDI Master, HD bank load by MIDI |
| D12 | Emax SE SCSI Port / Emax Plus Retrofit Instructions | E-mu, part FI360; enhanced by the Emulator Archive | [Internet Archive](https://archive.org/details/EMAX-SCSI-Retrofit-Instructions) | CPU board revisions, kits, HD boot EPROM and PAL, SCSI chip, boot display |
| D13 | Emax service notes | E-mu, 1987; the same document as D2 (Diagnostics and Trims, as enhanced by the Emulator Archive in 1999) | [Internet Archive](https://archive.org/details/E-mu_Emax_service_notes) | checked against D2; E-chip clock trim |
| D5 | Preview by Paul Wiffen | Electronics & Music Maker, August 1986 | [muzines.co.uk](https://www.muzines.co.uk/articles/e-mu-systems-emax/1938) | prototype, E-chip, sample format shared with the EII, prices |
| D6 | Review by Paul Wiffen | Music Technology, January 1987 | [muzines.co.uk](https://www.muzines.co.uk/articles/e-mu-emax-sampler/226) | sample rates, MIDI, song pointers, chorus |
| D7 | "Emu Emax HD", by Alastair Gavin | Making Music, September 1987 | [muzines.co.uk](https://www.muzines.co.uk/articles/emu-emax-hd/13177) | hard disk, presets, display |
| D8 | "E-Mu Emax SE HD", by Bob O'Donnell | Music Technology, June 1988 | [muzines.co.uk](https://www.muzines.co.uk/articles/e-mu-emax-se-hd/1103) | SE software, sample dump, spectrum synthesis, prices |
| D9 | "30 Years Of Emu", by Rob Keeble | Sound On Sound, September 2002 | [soundonsound.com](https://www.soundonsound.com/music-business/30-years-emu) | dates |
| D10 | Emax MIDI and RS-422 specs | E-mu, software 3.0, 16 Dec 1986; shared by an owner in the Emax users' group | [synth-diy.org](https://synth-diy.org/yg-archives2/raw/emax/files/32_EmaxMIDI.pdf) | the SysEx command set (read for the [Emax II](https://wiki.jamtronix.com/emax-ii/sources/index.md) folder) |

Facts are paraphrased, not quoted.

## Firmware builds read

The boot ROM only: no operating system disk was read. Both images are the ones [MAME's driver](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp) lists, and each matches MAME's SHA-1.

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | boot ROM v2, Rev C main board, non-SE (2732) | 4,096 bytes | `6113e5ee8e3312dcd352ca7182bd3f1af39f803b67f4a269489cc7026b857538` | the image MAME's `emax` set names |
| R2 | boot ROM IP424A, SCSI units (2764; not read) | 8,192 bytes | `bf7c5db8f66e7cb6076928d166ca8235f985ec08ec4be76e4b33b99fb57bb64b` | the image MAME's `emaxp` set names |

## Tools

R1 was disassembled off line in Ghidra with the NS32016 module of [aleph-void/Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare) (language `NS32016:LE:32:default`; source: [aleph-void's NS32016 SLEIGH module](https://github.com/aleph-void/AV-Ghidra-SLEIGH-NationalSemiconductor-NS32016), forked from [raybellis/ghidra-NS32016](https://github.com/raybellis/ghidra-NS32016)), with the memory map from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp); a linear listing from MAME's NS32000 disassembler was used beside it; `strings` with offsets, and the two halves compared byte for byte. Steps: [quick start](https://wiki.jamtronix.com/emax/boot-and-firmware/index.md#ghidra-quick-start).

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME emax driver](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp) | skeleton driver by AJR for the Emax, the SCSI Emax and the Emax II: CPU, peripherals, addresses, ROM parts; no sound |
| A2 | [HxC Floppy Emulator](https://hxc2001.com/floppy_drive_emulator/) | Emax and Emax II floppy images (`.em1`, `.em2`, with the OS image beside them) |
| A3 | [HxC Gotek firmware: image loaders](https://hxc2001.com/docs/gotek-floppy-emulator-hxc-firmware/pages/emulation-from-images.html) | the EMAX EM1 and EM2 loader on Gotek drives |
| A4 | [EMXP](https://www.emxp.net/) ([MATRIXSYNTH post](https://www.matrixsynth.com/2007/06/emxp.html)) | disk and file utility for the Emax, Emax II, Emulator I to III, ESI and SP-12, version 3.11.5; its developer named as Kris Van de Cappelle by [HxC](https://hxc2001.com/floppy_drive_emulator/) |
| A5 | [HxC forum: HFE back to EM1](https://hxc2001.com/floppy/forum/viewtopic.php?p=10204) | owners converting between image formats with EMXP |
| A6 | [Awave Studio 12.9 (KVR news)](https://www.kvraudio.com/news/fmj-software-updates-awave-studio-to-v12-9-63471) | reads `.EB1` and `.EM1` banks |
| A7 | [EmuComBox / EMuSer USB-to-RS-422 adapter (sequencer.de)](https://sequencer.de/blog/usb-rss422-adapter-for-emu-emax-emax-ii-emulator-ii/8434) | do-it-yourself adapter for the Emax's computer port |
| A8 | [EMuSer adapter on Tindie](https://www.tindie.com/products/epromfoundry/emu-emuser-emxp-usb-to-rs422-adapter-w-emax-cable) | a built version, with an Emax cable |
| A9 | [synth-diy.org: Emax list, SysEx post (2003)](https://synth-diy.org/yg-archives2/group/emax/message/1567/) | an owner's SysEx header and voice-parameter command |
| A10 | [synth-diy.org: Emax list, converter thread](https://synth-diy.org/yg-archives2/group/emax/thread/4826/) | Translator's partial Emax I support; EMXP as the way round |
| A11 | [Wikipedia: E-mu Emax](https://en.wikipedia.org/wiki/E-mu_Emax) | models, prices, dates; flagged as needing more citations |
| A12 | [Vintage Synth Explorer: Emax](https://www.vintagesynth.com/e-mu/emax) | specifications |
| A13 | [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) | reads and writes Emax and Emax II banks; its [Emax bank notes](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/EMAX_FORMAT.md) give the bank header, preset, voice and sample records |
| A14 | [EMAX 4.4 Loop Bar Seq (MATRIXSYNTH post)](https://www.matrixsynth.com/2026/10/new-os-with-loop-bar-sequencer-for-emax.html) | an unofficial OS for the Emax I with the SE software, built on 4.2.2: a looping bar sequencer with overdub, track mutes, quantise and swing, count-in; beta, its author not named |
| A15 | [futschikato/EMuSer](https://github.com/futschikato/EMuSer) ([EMXP's EMuSer page](https://www.emxp.net/EMuSer.htm)) | the USB-to-RS-422 adapter's design, forked from Kris Van de Cappelle's |
| A16 | [aselstyne/E4B-Repair-Tool](https://github.com/aselstyne/E4B-Repair-Tool) | Emax II banks translated by an Emulator IV: which E4B fields the translation gets wrong, and their correction |
| A17 | [aleph-void/Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare) | Ghidra processor modules for rare CPUs, among them the NS32016 module that decodes the Emax's NS32008 |
