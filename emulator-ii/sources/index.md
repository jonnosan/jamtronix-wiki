# Emulator II: sources

## Documents

| ID | Title | Version and date | Where from | Used for |
|---|---|---|---|---|
| D1 | EII+ owner's manual (EII, EII+, EII+HD), restored by the Emulator Archive | E-mu 1985–1987, up to OS 3.1; restored June 2002 | [manualslib.com](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html) | MIDI set-up, hard-disk boot and special functions, module structure |
| D2 | Emulator II service manual and schematics | E-mu, undated | [Internet Archive: service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual); [Internet Archive: schematics](https://archive.org/details/e-mu_Emulator_II_Schematics) | not read for these pages; listed for whoever continues |
| D3 | Review by Paul Wiffen | Electronics & Music Maker, November 1984 | [muzines.co.uk](https://www.muzines.co.uk/articles/emulator-ii/7998) | sampling, panel, disks, prices of the first units |
| D4 | Retrozone review by Paul Wiffen, part 2 | Sound On Sound, September 2000 | [soundonsound.com](https://www.soundonsound.com/reviews/emu-systems-emulator-ii) | voices, MIDI, hard disk, CD-ROM, power supplies |
| D5 | "30 Years Of Emu", by Rob Keeble | Sound On Sound, September 2002 | [soundonsound.com](https://www.soundonsound.com/music-business/30-years-emu) | dates, price, sales, later additions |
| D6 | "How I upgraded a 1984 sampler for modern production", by Stefan Wyeth | gearnews, November 2023 | [gearnews.com](https://www.gearnews.com/emu-emulator-ii-how-i-upgraded-a-1984-sampler-for-modern-production/) | computer port, USB adapter, Mac editor |
| D7 | Emulator II software version 3.1 and 3.1 HD (upgrade notes) | E-mu, undated | [Wayback copy of the Emulator Archive's PDF](https://web.archive.org/web/20030823192037/http://www.emulatorarchive.com:80/assets/PDF/EIIOS31.pdf) | OS 3.1 changes, the scanner EPROM it needs, Copy Software, Supermode |

Facts are paraphrased, not quoted.

## Firmware builds read

None. [MAME's driver](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp) lists the boot, debug and scanner ROMs with their CRC and SHA-1.

## Tools

None: desk research only.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME emu2 driver](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp) | skeleton driver by AJR: both Z80s, their peripherals, memory paging, ROM versions; no sound, not working |
| A2 | [HxC Floppy Emulator](https://hxc2001.com/floppy_drive_emulator/) | EII disk images (`.emuiifd`, `.eii`); credits the Software Preservation Society for the floppy format and Kris Van de Cappelle and Jan Kiefer for tests and information |
| A3 | [HxC Gotek firmware: image loaders](https://hxc2001.com/docs/gotek-floppy-emulator-hxc-firmware/pages/emulation-from-images.html) | the two Emulator II loaders on Gotek drives |
| A4 | [Awave Studio 12.9 (KVR news)](https://www.kvraudio.com/news/fmj-software-updates-awave-studio-to-v12-9-63471) | reads `.EII` banks |
| A5 | [EMXP (MATRIXSYNTH post)](https://www.matrixsynth.com/2007/06/emxp.html) | disk and file utility mainly for the Emax, with partial Emulator II support; its own site no longer answers |
| A6 | [EmuComBox / EMuSer USB-to-RS-422 adapter (sequencer.de)](https://sequencer.de/blog/usb-rss422-adapter-for-emu-emax-emax-ii-emulator-ii/8434) | do-it-yourself adapter for the EII, Emax and Emax II computer port |
| A7 | [EMuSer adapter on Tindie](https://www.tindie.com/products/epromfoundry/emu-emuser-emxp-usb-to-rs422-adapter-w-emax-cable) | a built version of the same kind of adapter |
| A8 | [gearnews: upgrading an Emulator II](https://www.gearnews.com/emu-emulator-ii-how-i-upgraded-a-1984-sampler-for-modern-production/) | the EMuSer, Wolfram Niessen's EII editor for Mac OS X, the RS-232 to RS-422 change |
| A9 | [synth-diy.org: Emulator II list archive, CD-ROM thread](https://synth-diy.org/yg-archives2/group/emulatorII-list/thread/11) | an owner's notes on the Optical Media CD-ROM and boot ROM labels |
| A10 | [Wikipedia: E-mu Emulator](https://en.wikipedia.org/wiki/E-mu_Emulator) | specifications and history; the filter part is flagged as needing a citation |
| A11 | [Vintage Synth Explorer: Emulator II](https://www.vintagesynth.com/e-mu/emulator-ii) | specifications |
| A12 | [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) | reads and writes Emulator II disk images; its [Emulator II disk notes](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/EMULATOR2_FORMAT.md) give the track layout, voice and preset records |
