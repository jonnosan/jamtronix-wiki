# Akai S5000 and S6000: boot and firmware

## Firmware images

No image was read for this page.

| ID | Version | Date | What is known | Tag |
|---|---|---|---|---|
| V1 | 1.00 | 1998 | the version reviewed; 1.01 followed, fixing the sustain pedal and the second MIDI port | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s6000-s5000)) |
| V2 | 2.0 | 25 Aug 2000 | support for the IB-S56USB board and ak.Sys | documented ([OS 2.0 announcement](https://archive.org/details/akai-s-5000-s-6000-release-announcement-os-v-2.0-s-56k-v-20-8-25-2000)) |
| V3 | 2.1x | 2001 | more ak.Sys support and a disk browser | reported ([Harmony Central](https://www.harmonycentral.com/news/uncategorized/akai-s5000s6000-v21-offers-extensive-new-features-r7634/)) |
| V4 | 2.12 | 11 Oct 2001 | a maintenance release after 2.11a, with no change to operation | documented (Akai's V2.12 notes, copy at [manualmachine.com](https://manualmachine.com/akai/akaiprofessionals6000/27244599-akai-s5000-s6000-v212-operating-system-upgrade); seen in an excerpt) |
| V5 | 2.14 | not found | the last Akai release; both third-party systems build on it | reported ([nkrypth/madlabz-os-ak56](https://github.com/nkrypth/madlabz-os-ak56), [Tubbritt/S56K-Expanded-Edition](https://github.com/Tubbritt/S56K-Expanded-Edition)) |
| V6 | MADLABZ OS 2.15 | Dec 2026 | third party: 50 fixes, built from a rebuilt source of 2.14 whose functions compile 97 % byte-identical to Akai's | reported ([nkrypth/madlabz-os-ak56](https://github.com/nkrypth/madlabz-os-ak56)) |
| V7 | S56K Expanded Edition V1.2 | Nov 2026 | third party: auto sampling and auto looping added to 2.14; the version field still reads 2.14 | reported ([Tubbritt/S56K-Expanded-Edition](https://github.com/Tubbritt/S56K-Expanded-Edition)) |

The image is one 1,048,576-byte file for both models, written to flash (reported:
[Tubbritt/S56K-Expanded-Edition](https://github.com/Tubbritt/S56K-Expanded-Edition/blob/main/docs/INSTALLATION.md)). Its format was not looked at here.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | at power-on, an OS file found on a floppy is booted instead of the one in flash; the boot screen shows its version | reported ([Tubbritt/S56K-Expanded-Edition](https://github.com/Tubbritt/S56K-Expanded-Edition/blob/main/docs/INSTALLATION.md), [nkrypth/madlabz-os-ak56](https://github.com/nkrypth/madlabz-os-ak56)) |
| B2 | the floppy-booted OS then asks whether to write itself to flash (Write Flash OS); NO runs it for this session only | reported ([Tubbritt/S56K-Expanded-Edition](https://github.com/Tubbritt/S56K-Expanded-Edition/blob/main/docs/INSTALLATION.md)) |
| B3 | without a floppy, the OS in flash starts | reported ([Tubbritt/S56K-Expanded-Edition](https://github.com/Tubbritt/S56K-Expanded-Edition/blob/main/docs/INSTALLATION.md)) |

No key held at power-on, test mode or service mode was found in any source read.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | **floppy**: copy the OS file to a floppy (as a file, not a disk image), insert it and switch on, then answer YES to Write Flash OS. Don't switch off while it writes | reported ([Tubbritt/S56K-Expanded-Edition](https://github.com/Tubbritt/S56K-Expanded-Edition/blob/main/docs/INSTALLATION.md)); reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s6000-s5000), floppy updates) |
| U2 | **USB**: from OS 2.0, with the IB-S56USB board, Akai's ak.Sys OS Loader writes a new OS; ak.Sys 1.70 works only with OS 2.10 or later | documented (ak.Sys 1.70 user's guide, copy at [manualmachine.com](https://manualmachine.com/akai/aksys/14938673-operators-manual); seen in an excerpt, not read in full); reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-z8), ak.Sys as an OS updater) |
| U3 | a third-party Windows updater also writes the OS over USB, and checks the file's SHA-256 against the images it knows (2.14 and its own) | reported ([Tubbritt/S56K-Expanded-Edition](https://github.com/Tubbritt/S56K-Expanded-Edition/blob/main/docs/INSTALLATION.md)) |
| U4 | recovery: going back to a stock OS is the same procedure with a stock OS floppy | reported ([nkrypth/madlabz-os-ak56](https://github.com/nkrypth/madlabz-os-ak56)) |
| U5 | the OS update can replace stored settings | reported ([Tubbritt/S56K-Expanded-Edition](https://github.com/Tubbritt/S56K-Expanded-Edition/blob/main/docs/INSTALLATION.md)) |

Since a floppy-booted OS runs without touching flash (B2), an OS that fails in flash can be started again from a floppy (inferred), but
no source says what protects the code that reads the floppy.

## Open questions

| ID | Question |
|---|---|
| Q1 | The main processor and the voice-engine chip |
| Q2 | Whether a boot loader stays untouched by a flash update |
| Q3 | Dates of 2.13 and 2.14, and what changed in each |
| Q4 | Whether any key held at power-on does something |
