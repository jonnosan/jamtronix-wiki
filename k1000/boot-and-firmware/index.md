# Kurzweil 1000 series: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | PRO PGM (OS) | two 27C512, U21 and U32, high and low bytes | V2.2 on a GX; the "version 5" OS later | reported ([yuyoi/Kurzweil-1000-Rosetta](https://github.com/yuyoi/Kurzweil-1000-Rosetta/blob/main/docs/FINDINGS.md), [Sound On Sound](https://www.soundonsound.com/reviews/kurzweil-10001200-series)) |
| V2 | SETUP | two 27C512, U22 and U33; one set for each model and ROM fit | V2.5 on a GX | reported |
| V3 | Wave ROMs | up to twelve 512 KB parts | one set for each sound block (PXA, PXB, HXA, SXA and the base sets) | reported ([K1000.net](https://www.k1000.net/upgrades/upgradeprocess1/)) |
| V4 | OS 2.1 (read here) | two 27C010 (128 KB each), the high and low bytes of the bus, giving one 256 KB image: program `0x00000`–`0x1FFFF` (the Test Supervisor at `0x10000` and up), SETUP `0x20000`–`0x3FFFF` | 2.1, with a 16 KB keyscan program ("KMSI PORTABLE KEYBOARDS 2.0"), 6502-family by its vectors and opcodes | code; the keyscan CPU family inferred |

Kurzweil published no images. The OS chips and the SETUP chips must be the same version family and must suit the wave
ROMs fitted (reported: [K1000.net](https://www.k1000.net/upgrades/upgradeprocess1/)). Each SETUP chip ends with a
16-bit sum of its other bytes; the OS's own check was not found (reported:
[yuyoi/Kurzweil-1000-Rosetta](https://github.com/yuyoi/Kurzweil-1000-Rosetta/blob/main/docs/FINDINGS.md)).

## Boot sequence

From the 2.1 code (the boot routine at `0xADC`), which agrees with the GX's ([yuyoi/Kurzweil-1000-Rosetta](https://github.com/yuyoi/Kurzweil-1000-Rosetta/blob/main/docs/FINDINGS.md)); untried on a unit:

| ID | Step | Tag |
|---|---|---|
| B1 | reads the buttons at `0x700001` (`0xFF` with none held) | code; reported |
| B2 | `0xCF`, bits 4 and 5 low (both PROGRAM buttons): jumps to the Test Supervisor at `0x10B0A` | code; reported |
| B3 | `0x3F`, bits 6 and 7 low (VALUE YES and NO): clears user RAM, a hard reset | code; reported |
| B4 | checks the OS and SETUP version fields against each other; on a mismatch shows SVMM and stops | code; reported |
| B5 | walks the SETUP's blocks and indexes its objects by type and ID | reported |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | both PROGRAM buttons (PROGRAM/PARAMETER Down + Up on the PX, HX, SX, GX; other buttons on the K1000 keyboard, EX, EGP and Mark III), held until the display shows KURZWEIL 1000 TEST SUPERVISOR | Test Supervisor | RUN ALL TESTS, RUN SELF TESTS and RUN RAM TEST clear user programs | documented ([service manual, chapter 1](https://www.k1000.net/manuals/service-manual-chapter-1/)); code (2.1: `0xCF`) |
| K2 | VALUE YES + NO | hard reset | yes: user programs and settings | code (2.1: `0x3F` clears `0x808000`–`0x80DFFF`); reported ([K1000.net](https://www.k1000.net/upgrades/upgradeprocess1/)) |

## Firmware update

| ID | Route | Tag |
|---|---|---|
| U1 | replace the four OS and SETUP EPROMs (27C512, 120 ns or faster), with matching wave ROMs in U50–U61; on motherboard 33037001 JP03 and JP04 change so U22 and U33 can take the 64 KB SETUP parts (the original PX has 32 KB ones) | reported ([K1000.net](https://www.k1000.net/upgrades/upgradeprocess1/)) |
| U2 | a new SETUP pair with appended objects adds programs without touching the OS ([K1000 Studio](https://github.com/yuyoi/Kurzweil-1000-Rosetta)); keep the old chips to go back | reported; untried on a unit by its authors at the time of writing |
| U3 | the original K1000 keyboard takes upgrades only with a daughterboard, no longer made | reported ([Sound On Sound](https://www.soundonsound.com/reviews/kurzweil-10001200-series)) |

## Ghidra quick start

| ID | Row | What it says | Tag |
|---|---|---|---|
| J1 | Image | OS 2.1: two 131,072-byte chips, high byte (U21) SHA-256 `f28376134fad3ead887c5f2868379cd95480f78b66d9585412f30a66b2767b12` and low byte (U32) SHA-256 `0e45513abd34926bf90b578c28930f68bf5d98e3665717670d94c7b3eca49858`; interleave high byte first (`image[2i]` = high, `image[2i+1]` = low) into one 262,144-byte image, SHA-256 `13f2710f596cd91d7ca6ee24eb36255286830c86cb95c525b9a7d18097a5b297`. Swapped lanes give a stack pointer of `0x8000F003`, the right order `0x008003F0` | code |
| J2 | Language | Ghidra's built-in `68000:BE:32:default`, raw binary loader | code |
| J3 | Memory blocks | the image at `0x000000` (program to `0x1FFFF`, SETUP `0x20000`–`0x3FFFF`); RAM at `0x800000`; small I/O blocks at `0x400000`, `0x480000` (Arnold), `0x500001` (timer), `0x580001`, `0x600001` (LCD), `0x680001`, `0x700001` (buttons), `0x780001` so references resolve ([A4](https://wiki.jamtronix.com/k1000/hardware/index.md#A4)–[A9](https://wiki.jamtronix.com/k1000/hardware/index.md#A9)) | code; device roles reported |
| J4 | Entry points | reset: stack `0x008003F0`, PC `0x404` (on to the boot routine `0xADC`); the vectors at `0x0`–`0xFF` point into low ROM, except the level 2 and 5 autovectors, which point to RAM stubs (`0x80092A`, `0x800932`) filled at start-up; level 2 goes to `0x21DE`, the timer interrupt | code |
| J5 | Where to start | the SysEx maker table `0x8230` and the Kurzweil handler `0x8276`, its tables `0x829E` (packet protocol) and `0x83FE` (product messages); the version reply `0x86AC`, the display reply `0x86DC`; packet unpack `0x8564` and send `0x8808`; the LCD routines `0xBFA`, `0xC2C`, `0xC72`; the Test Supervisor `0x10B0A`. The labels file is [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/k1000/ghidra-labels.csv) | code |
| J6 | Traps | the 256 KB is program **and** SETUP, two images on two chips' byte lanes; the kernel addresses its data relative to A5 (device ID at A5+`0x86A`), so flat labels for those can't be given; the SysEx handlers are reached by computed jumps (`adda.w (a0),a0; jmp (a0)`), which Ghidra's flow analysis misses: disassemble the table targets by hand; the level 2 interrupt at `0x21DE` reads the timer at `0x500001`–`0x500005`, not a MIDI port | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | The OS versions between 2.2 and 5, and what each changed |
| Q2 | How the OS checks its own EPROMs |
| Q3 | Whether the PX, SX and HX read the same keys at boot as the GX |
