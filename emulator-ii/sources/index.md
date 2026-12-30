# Emulator II: sources

## Documents

| ID | Title | Version and date | Where from | Used for |
|---|---|---|---|---|
| D1 | EII+ owner's manual (EII, EII+, EII+HD), restored by the Emulator Archive | E-mu 1985–1987, up to OS 3.1; restored June 2002 | [manualslib.com](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html) | MIDI set-up, hard-disk boot and special functions, module structure |
| D2 | Emulator II service manual (control summary, theory of operation, service procedures, diagnostics, specifications, schematics, ECOs, parts list), and the schematics alone | E-mu, 1985 (schematics dated June 1985, ECOs 1984–85); enhanced by the Emulator Archive, 2000; read in the Internet Archive's text versions | [Internet Archive: service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual); [Internet Archive: schematics](https://archive.org/details/e-mu_Emulator_II_Schematics) (the same sheets as the manual's section 7) | chips and block diagrams, specifications, the debug EPROM's settings and commands, test disks, trims, MIDI hardware, change orders |
| D3 | Review by Paul Wiffen | Electronics & Music Maker, November 1984 | [muzines.co.uk](https://www.muzines.co.uk/articles/emulator-ii/7998) | sampling, panel, disks, prices of the first units |
| D4 | Retrozone review by Paul Wiffen, part 2 | Sound On Sound, September 2000 | [soundonsound.com](https://www.soundonsound.com/reviews/emu-systems-emulator-ii) | voices, MIDI, hard disk, CD-ROM, power supplies |
| D5 | "30 Years Of Emu", by Rob Keeble | Sound On Sound, September 2002 | [soundonsound.com](https://www.soundonsound.com/music-business/30-years-emu) | dates, price, sales, later additions |
| D6 | "How I upgraded a 1984 sampler for modern production", by Stefan Wyeth | gearnews, November 2023 | [gearnews.com](https://www.gearnews.com/emu-emulator-ii-how-i-upgraded-a-1984-sampler-for-modern-production/) | computer port, USB adapter, Mac editor |
| D7 | Emulator II software version 3.1 and 3.1 HD (upgrade notes) | E-mu, undated | [Wayback copy of the Emulator Archive's PDF](https://web.archive.org/web/20030823192037/http://www.emulatorarchive.com:80/assets/PDF/EIIOS31.pdf) | OS 3.1 changes, the scanner EPROM it needs, Copy Software, Supermode |

Facts are paraphrased, not quoted.

## Firmware builds read

Board ROMs only: no operating system disk image was read. R1–R5 are the images [MAME's driver](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)
lists, and each matches MAME's SHA-1; R6–R8 are not in MAME's set (it lists the two PROMs as not dumped).

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | main boot 2.1 | 8,192 bytes | `5082f8f815e873803929dc570ab8e4083646c6d79368b17b931a0328f06de226` | the image MAME's emu2 set names |
| R2 | main boot, hard-disk units | 8,192 bytes | `f559c0be681fd50eea21198eca8fc4b436822715a283c3926357d0e893f844e1` | as R1 |
| R3 | scanner 2.1 | 8,192 bytes | `250d16517b93cc4294d195e006e8d3c63082e29df70f9698946f98df516e35d3` | as R1 |
| R4 | scanner 3.1 | 8,192 bytes | `478cf8e0956aadf27c51c58a26f24926d4e6f2658a991877dd3d0f3aa98a6227` | as R1 |
| R5 | debug ROM IP341 | 8,192 bytes | `6632df9a4be2a0cc84a804eede03d3a2c158357dedee67eb3eef6cf2c97f2d1e` | as R1 |
| R6 | hard-disk / SCSI board ROM | 8,192 bytes | `30ede4ccc5a9909c9013ad65436b8e22d08468bdb44125ef86addfa5333525e2` | an owners' dump, shared publicly |
| R7 | microcontroller PROM, IC135 (not read) | 512 bytes | `725cd24f9e98f201efcd7cfac4e07f38713495fa960b3f37664e76bd079927f5` | as R6 |
| R8 | microcontroller PROM, IC137 (not read) | 512 bytes | `874b9ec1214977fb95fa77b337b7cb254d243c9a143547af3b440cd2d9ff9116` | as R6 |

## Tools

`strings` with offsets; the images were compared byte for byte; the IP341 debug ROM and the scanner ROMs were
disassembled off line (a headless Ghidra run, `z80:LE:16:default`, and a second disassembler for each handler) to
map the command dispatch and the dormant scanner monitor.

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
| A13 | [emu2utils](https://sourceforge.net/projects/emu2utils/) | by Klaus Michael Indlekofer (GPL-2.0, 2019): `e2bank2wav`, `e2codec`, `sfil2wav` and `cds3list`, tools that convert Emulator II formats |
| A14 | [Arturia Emulator II V](https://www.arturia.com/products/software-instruments/emulator-ii-v/overview) | a commercial software instrument modelled on the EII, with its factory sample bank; its page does not say it runs the EII's firmware |
