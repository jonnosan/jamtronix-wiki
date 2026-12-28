# ESI: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | E-mu, ESI-32 operation manual | undated; mentions software 1.04 | [ManualsLib](https://www.manualslib.com/manual/2450386/E-Mu-Esi-32.html) | modules, menu map, Special, MIDI functions, sample dump, the MIDI implementation chart (read from the page's text layer), specifications |
| D2 | E-mu, ESI operation manual (filed as ESI2000 on ManualsLib; covers the 64-voice ESI, Turbo option, OS 3.00, ©1997 on its version page) | undated | [ManualsLib](https://www.manualslib.com/manual/1105146/Esi-Esi2000.html) | MIDI implementation chart, software version page, RAM test, specifications |
| D3 | E-mu, ESI-4000 brochure | 1999 | [Audiofanzine](https://medias.audiofanzine.com/files/brochure-esi-4000-480200.pdf) | ESI-4000 models, memory, panel, Turbo option, specifications |
| D4 | E-mu, EOS 4.0 operation manual | 1998 | [Audiofanzine](https://medias.audiofanzine.com/files/e-mu-eos-4-manual-476441.pdf) | EOS samplers reading ESI-32 banks and drives |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | EPROMs | Size | SHA-256 | Where from |
|---|---|---|---|---|---|
| R1 | 1.04, joined | two 27C2001, MSB (even bytes) and LSB (odd), interleaved | 524,288 bytes | `df91a617c276697314ac89e4711982721c11ff7c6439b1c56328f57089fa5870` | an owner's two chips, from a public archive |
| R2 | 2.10, joined | ESI-32: AMD AM27C020, IP808 (MSB) and IP807 (LSB), interleaved; the ESI-4000 set is byte-identical | 524,288 bytes | `7994a8fc89d9e509a84155f86baffe519f922ae0a103007fa9d7eeaab423428e` | as R1 |
| R3 | 3.0, joined | two chips, interleaved | 524,288 bytes | `c34ee4c720ee61c9860986c79e54680122fb283c42887316482b07171709957a` | as R1 |
| R4 | 3.02, joined; the build disassembled | ESI-4000: ST M27C2001, IP1006 (MSB) and IP1005 (LSB), interleaved; the ESI-32 3.02 set is byte-identical | 524,288 bytes | `048e2131f4fc26f21c61235f01329d7559f2183061fcb9fb0d6a56da9f5e7dc5` | as R1 |

The hashes are of the interleaved images. Interleaving each pair of 256 KB chip dumps, MSB first, reproduces the
combined image byte for byte.

## Tools

Ghidra 12.2 (68000 family), headless: a full listing with cross-references and a decompile of 3.02; the same regions of 1.04, 2.10 and 3.0 compared with it; an exhaustive scan of the 3.02 image for any reference (call, jump, pushed address, data pointer, immediate) to the monitor's arming routine.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [dagargo/emu3fs](https://github.com/dagargo/emu3fs) | by David García Goñi: Linux kernel module for EMU3 (EIII, ESI, EIV) disks; notes the 14 GB limit of OS 3.02 |
| A2 | [dagargo/emu3bm](https://github.com/dagargo/emu3bm) | by the same author: EIII-family bank manager |
| A3 | [FireNX70/sampler_doc](https://github.com/FireNX70/sampler_doc/tree/master/E-MU) | documentation of the EMU3 filesystem and the EIII, EIIIX and ESI bank formats |
| A4 | [lentferj/mpc2emu](https://github.com/lentferj/mpc2emu) | converter that reads and writes Emulator IIIX/ESI banks and EMU3 disk images |
| A5 | [Mistahbrock/EMU3-Editor](https://github.com/Mistahbrock/EMU3-Editor) | macOS editor for EOS and Emulator 3X/ESI-32 banks |
| A6 | [bmxcode/samplerdisc](https://github.com/bmxcode/samplerdisc) | converts EMU3 CD-ROM images (ESI-32/4000 among them) to WAV |
| A7 | [EMXP](https://www.emxp.net/) | free Windows software for vintage E-mu samplers, ESI-32, 2000 and 4000 included |
| A8 | [Sound On Sound, Nov 1994: ESi32 preview](https://www.soundonsound.com/reviews/emu-esi32) | first description, the EIII relation |
| A9 | [Sound On Sound, Jan 1995: ESi32 review](https://www.soundonsound.com/reviews/emu-esi32-1) | OS on board (no boot disk), SIMMs, SCSI board, imports |
| A10 | [Sound On Sound, Jan 1998: ESI4000](https://www.soundonsound.com/reviews/emu-esi4000) | ESI-4000 review |
| A11 | [Sound On Sound, May 2000: ESI2000](https://www.soundonsound.com/reviews/emu-systems-esi2000) | ESI-2000 review, Turbo board |
| A12 | [Sound On Sound, Dec 2001: ESI samplers masterclass](https://www.soundonsound.com/techniques/emu-esi-samplers-masterclass) | the diagnostics code, SysEx limits, tips |
| A13 | [soundprogramming.net: ESI-32](https://soundprogramming.net/samplers/e-mu/e-mu-esi-32/) | specifications; listings of an OS upgrade and a 3.02 OS chip |
| A14 | [Vintage Synth Explorer: ESI-32](https://www.vintagesynth.com/e-mu/esi-32) | years, options |
| A15 | [HxC floppy emulator](https://hxc2001.com/) | an E-mu ESI/EOS interface mode |
| A16 | [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) | reads and writes ESI banks (`.esi`) and EMU3 disk and CD images; [EIII bank notes](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/EIII_FORMAT.md) cover the ESI variant |
| A17 | [MAME emu3.cpp](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp) | skeleton driver for the Emulator III (not the ESI): its floppy, SCSI (NCR 5380), timer and serial chips; not working |
| A18 | [VinSamLib](https://github.com/lentferj/VinSamLib) | same repo; reads E-mu EIII/ESI-32 banks (not the 4000/2000 EOS explicitly) |
