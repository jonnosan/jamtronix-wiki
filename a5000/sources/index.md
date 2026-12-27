# Yamaha A3000, A4000 and A5000: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | A3000 owner's manual, with MIDI data format and chart | 1997; chart 4 Feb 1997 | [Yamaha](https://ca.yamaha.com/files/download/other_assets/3/328693/A3000E.PDF) | A3000 MIDI, identity, Test Entry |
| D2 | A5000/A4000 owner's manual, with MIDI data format and chart | 1999; MIDI data 14 Sep 1999 | [Yamaha](https://br.yamaha.com/files/download/other_assets/1/328621/A5000E.PDF) | everything documented on these pages for the A4000/A5000 |
| D3 | Yamaha FAQ: Tiny Wave Editor | — | [Yamaha](https://faq.yamaha.com/usa/s/article/U0001430) | the maker's SCSI sample editor |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

None. The OS file names and the version `V1.50A` are those reported by the [A-Series emulator](https://github.com/finny76/A5005-FB); no image was
downloaded or read for these pages.

## Tools

| ID | Tool | What it does |
|---|---|---|
| L1 | [tphzz/axklib](https://github.com/tphzz/axklib) ([documentation](https://tphzz.github.io/axklib/)) | library, command-line tool and desktop app (axkdeck) for A-series floppies, SFS hard disks and CD-ROMs, plus EX5 and SU700 disks: browse, audition, import, export, author images; tested on A4000 and A5000 |
| L2 | [A-Series emulator, finny76/A5005-FB](https://github.com/finny76/A5005-FB) | emulates the A4000 and A5000 (SH-2 CPUs, SWP30B, LCD, panel, SCSI, AIEB1) running the owner's OS file; plug-in and browser panel, with an editor that uses the documented SysEx |
| L3 | [Tiny Wave Editor](https://faq.yamaha.com/usa/s/article/U0001430) | Yamaha's own editor, moving samples over SCSI |
| L4 | [jonyism/a4000-mouse](https://github.com/jonyism/a4000-mouse) | replaces failed knobs with a PS/2 mouse through an Arduino |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [A-Series emulator findings](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md) | what the emulator's author read in the A4000/A5000 firmware: memory map, chips, debug monitor, test-mode tables, SFS disks, the SysEx in use |
| A2 | [axklib format pages](https://tphzz.github.io/axklib/axklib/formats.html) | floppy, SFS, CD-ROM, sample generations, objects |
| A3 | [Sound On Sound: A3000, July 1997](https://www.soundonsound.com/reviews/yamaha-a3000) | review when new |
| A4 | [Sound On Sound: A3000 Version 2, September 1998](https://www.soundonsound.com/reviews/yamaha-a3000-v2) | what Version 2 changed |
| A5 | [Sound On Sound: A4000 and A5000, April 2000](https://www.soundonsound.com/reviews/yamaha-a5000) | review when new |
| A6 | [Wikipedia: Yamaha A3000](https://en.wikipedia.org/wiki/Yamaha_A3000) | history, Version 2 kit |
| A7 | [MusicTech: Vintage Rewind, A3000](https://musictech.com/reviews/vintage-rewind-yamaha-a3000/) | retrospective |
| A8 | [Sweetwater: current A5000 OS](https://www.sweetwater.com/sweetcare/articles/what-current-os-for-a5000/) | the 1.50 version, July 2002 (the page refuses scripts; read through a search summary) |

No [MAME](https://github.com/mamedev/mame/tree/master/src/mame/yamaha) driver for any A-series sampler exists as of 28 Dec 2026.
