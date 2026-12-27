# Kurzweil K2000R, K2500R and K2600R: boot and firmware

## Firmware images

| ID | Model | Where the program lives | Versions | Tag |
|---|---|---|---|---|
| V1 | K2000 | two engine EPROMs (HI, LO) for the OS, two setup EPROMs for the factory objects | last OS 3.87; 3.54 shipped on the K2000VP; MAME holds 2.0J with setup v12ts | documented ([Kurzweil K2000 support page](https://kurzweil.com/k2000/)); reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp), [Wikipedia](https://en.wikipedia.org/wiki/Kurzweil_K2000)) |
| V2 | K2000 builds | a "J" after the version (e.g. 3.87J) is for the later Janis board, none (or "C") for the Calvin board | | documented ([Kurzweil K2000 support page](https://kurzweil.com/k2000/)); reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp)) |
| V3 | K2000 before OS 2.00 | the setup data sat in the OS EPROMs; going from version 1 to a later OS needs new setup EPROMs as well | | documented ([Kurzweil K2000 support page](https://kurzweil.com/k2000/)) |
| V4 | K2500 | flash: OS (`.KOS`) and ROM objects (`.KRZ`, `.K25`) | non-KDFX units to 3.02; KDFX units to 5.01 | documented ([Kurzweil K2500R page](https://kurzweil.com/k2500r/)) |
| V5 | K2600 | flash, larger than the K2500's | to 4.11 | documented ([Kurzweil K2600R page](https://kurzweil.com/k2600r/)) |

Kurzweil publishes the K2500 and K2600 OS updates and object files itself: [K2600 v4.11](https://kurzweil.com/wp-content/uploads/2019/10/K26V411.zip), [K2500 v5.01 (KDFX)](https://kurzweil.com/wp-content/uploads/2019/10/K25V501.zip), [K2500 v3.02 (no KDFX)](https://kurzweil.com/wp-content/uploads/2019/10/K25V302.zip). They were not downloaded for this page. K2000 EPROM patterns go to service centres only.

What 3.87 added over 3.54 on the K2000: twice-as-fast SCSI loads and saves, type 1 MIDI file export, ISO 9660 CD-ROMs, looped WAV import and export, loading K2500 programs (documented: [Kurzweil K2000 support page](https://kurzweil.com/k2000/)).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | power on: Please wait for about two seconds; the K2600 rack's LEDs flash three times | documented |
| B2 | the boot loader checks that the OS and objects are intact and runs the OS; a missing part is reported | documented (K2vx guide) |
| B3 | the sound-chip self-tests are in the engine ROM: version 0.4 in OS 1.0C (described as unreliable by the service manual), 2.1.15 in OS 3.87C | reported ([rommix0/kurzweil-k2000-reborn](https://github.com/rommix0/kurzweil-k2000-reborn)) |

| ID | Keys | Result | Tag |
|---|---|---|---|
| K1 | EXIT pressed and released while Please wait shows (K2500, K2600, K2vx) | the boot loader: Install System, Install Objects, Run System, Hard Reset, Run Diags, Fixed Diags | documented (K2vx guide; [Kurzweil K2500R page](https://kurzweil.com/k2500r/)) |
| K2 | 1, 2 and 3 held at power-on (K2000) | a menu of Hard Reset (selected) and Diagnostics | documented ([Kurzweil K2000 support page](https://kurzweil.com/k2000/)) |
| K3 | 4, 5 and 6 together in Program mode | scanner diagnostics: battery voltage, wheel centre, the name of each button pressed, the alpha wheel's count; EXIT and ENTER leave | documented (K2600 guide, K2vx guide) |

The boot loader's Hard Reset asks for the up and down cursor keys together before it erases user RAM; Run Diags runs diagnostics shipped with the OS, Fixed Diags those in the boot block; some tests erase user RAM and warn first (documented: K2vx guide). The K2vx loader of the 1999 guide reports itself as version 1.01.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | K2000: a service centre fits new engine EPROMs (and setup EPROMs when coming from version 1), and may move a jumper for the board revision | documented ([Kurzweil K2000 support page](https://kurzweil.com/k2000/)) |
| U2 | K2500, K2600: boot loader, Install System, choose the floppy or a SCSI drive, choose the `.KOS` file; the top line shows progress; it cannot be interrupted | documented (K2vx guide; [Kurzweil K2600R page](https://kurzweil.com/k2600r/)) |
| U3 | then Install Objects with the matching objects file; an OS file in the objects slot is refused as corrupt, and the other way round | documented (K2vx guide) |
| U4 | the OS and the base objects go together: K2600 OS 2.20 needs base objects 2.90 | reported ([Sweetwater](https://www.sweetwater.com/insync/kurzweil-os-base-rom-incompatibilities/)) |
| U5 | a failed or missing OS leaves the boot loader, which can install again | inferred (B2, U2) |

The 1999 K2000-series guide on Kurzweil's site describes this flash boot loader for the K2vx; Kurzweil's K2000 support page says the whole K2000 series updates by EPROM. Which K2vx units have flash is not settled here.

## Open questions

| ID | Question |
|---|---|
| Q1 | What the Fixed Diags and Run Diags menus contain |
| Q2 | Which K2000 or K2vx boards, if any, have flash and the boot loader |
| Q3 | The K2000 OS versions between 1.0 and 3.87, with dates |
