# Emulator III: sources

## Documents

| ID | Title | Version and date | Where from | Used for |
|---|---|---|---|---|
| D1 | Emulator Three Reference Manual: Diagnostics and Trims | E-mu, 1988 | [Internet Archive](https://archive.org/details/e-mu_Emulator_III_Diagnostics); also [synthmania.com](https://synthmania.com/wp-content/uploads/2020/06/EmulatorIII_Diagnostics.pdf) | the hidden diagnostics, trims, serial ports, floppy geometry, analogue parts |
| D2 | Emulator III service manual | E-mu, 1988 | [Internet Archive](https://archive.org/details/e-mu_Emulator_III_Service_Manual) | not read for these pages |
| D3 | EIIIx operations manual | E-mu | [Internet Archive](https://archive.org/details/eiiix-operations-manual) | not read for these pages |
| D4 | Emulator III memory upgrade manual | E-mu | [Internet Archive](https://archive.org/details/eiii-memory-upgrade) | not read; cited for the upgrade's existence |
| D5 | "E-mu Systems Emulator III Version 1.21", review by Chris Meyer | Music Technology, August 1988 | [muzines.co.uk](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349) | specifications, I/O, voices, sequencer, prices |
| D6 | "Emu EIIIX Roundup", by Mike Barnes | Sound On Sound, October 1994 | [soundonsound.com](https://www.soundonsound.com/node/4926530) | EIIIX 2.03 and 2.1, remote librarian, memory |
| D7 | "30 Years Of Emu", by Rob Keeble | Sound On Sound, September 2002 | [soundonsound.com](https://www.soundonsound.com/music-business/30-years-emu) | dates, sales, recall, EIIIX |

Facts are paraphrased, not quoted.

## Firmware builds read

None. [MAME's driver](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp) lists the boot PROMs with their CRC and SHA-1.

## Tools

None: desk research only.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME emu3 driver](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp) | skeleton driver by AJR: CPU, peripherals, memory map, interrupts, a debug board; SCSI not yet working, no sound |
| A2 | [dagargo/emu3fs](https://github.com/dagargo/emu3fs) | Linux kernel module that mounts EIII, ESi and EIV disks |
| A3 | [dagargo/emu3bm](https://github.com/dagargo/emu3bm) | command-line EIII bank manager: create banks, add and extract samples, edit presets, import SFZ |
| A4 | [FireNX70/sampler_doc](https://github.com/FireNX70/sampler_doc/tree/master/E-MU) | written notes on the E-mu filesystem and the EIII, EIIIX and ESi bank formats |
| A5 | [Phil Tipping: decode-emu](http://www.philizound.co.uk/freebies/software/decode-emu/decode-emu.html) | earlier annotations of E-mu bank data |
| A6 | [Awave Studio 12.9 (KVR news)](https://www.kvraudio.com/news/fmj-software-updates-awave-studio-to-v12-9-63471) | reads `.EB3`, `.E3B` and `.E3X` banks |
| A7 | [polynominal.com: Emulator III](https://www.polynominal.com/emu-emulator-iii/) | CPU, converters, filters, memory, panel |
| A8 | [soundprogramming.net: Emulator IIIX](https://soundprogramming.net/samplers/e-mu/e-mu-emulator-iiix) | EIIIX voices and date |
| A9 | [synth-diy.org: Emax list, EIIIX thread](https://synth-diy.org/yg-archives2/group/emax/thread/4749/) | owners on how the EIIIX relates to the Emax II |
| A10 | [Wikipedia: E-mu Emulator](https://en.wikipedia.org/wiki/E-mu_Emulator) | dates and prices |
| A11 | [Vintage Synth Explorer: Emulator III](https://www.vintagesynth.com/e-mu/emulator-iii) | specifications |
| A12 | [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) | reads and writes EIII-family banks and EMU3 images; [EIII bank notes](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/EIII_FORMAT.md) |
