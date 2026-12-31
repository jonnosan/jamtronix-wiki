# MFB Tanzmaus: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | MFB, Tanzmaus User Manual, English | ©2015, file made 7 Jan 2016; 39 printed pages as two-page spreads; SHA-256 `c23caf9eef60419ca5de5f4f7d0ae2fe26fd1bc8041cd9a127f2d7ebb5de1deb` | [Thomann's copy](https://images.static-thomann.de/pics/atg/atgdata/document/manual/tanzmaus_en.pdf) | panel drawing (p. 10), connections, modes, sound parameters, record modes, memory, setup menu, dump, MIDI implementation |
| D2 | MFB, Tanzmaus Bedienungsanleitung, German | file made 7 Jan 2016; SHA-256 `7eac0d331ad89f033a3599cbf0687436860b00e5be2695a5f5262d40106a45c1` | [Thomann's copy](https://images.static-thomann.de/pics/atg/atgdata/document/manual/tanzmaus_dt.pdf) | checked against D1 |
| D3 | MFB, Update Procedure of MFB Tanzmaus and MFB Tanzbär Lite | one page, in the update package; SHA-256 `bd3d314b3d6e6ddba71ba83ccb94ad2a4cb57f3d8cdc985d05d10c6449fd987f` | [MFB's update package, archived](https://web.archive.org/web/20190428161354/http://mfberlin.de/wp-content/sysex/mfb%20tanzmaus%20update.rar) | the update's power-on keys |

Facts are paraphrased, not quoted.

## Firmware builds read

| ID | Build | Bytes | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | 1.63 OS file, `Tanzmaus_v1_63.syx` | 112,743 | `d6b8bd899c4e56fb0bf5de48371cfef61aab101cdce56d34f4774daeaab443df` | [MFB's update package, archived](https://web.archive.org/web/20190428161354/http://mfberlin.de/wp-content/sysex/mfb%20tanzmaus%20update.rar) |
| R2 | 1.63 image decoded from R1 | 109,325 | `b480bf6744f5da0f88aa4d6b84dd7f39f42379f22d39d3e12a1fd36278398634` | decoded here; the same as the published decoder gives |

The other builds others decoded are listed in [boot-and-firmware.md](https://wiki.jamtronix.com/tanzmaus/boot-and-firmware/index.md#firmware-images).

## Tools

None.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [Windfisch/tanzmaus-reversing](https://github.com/Windfisch/tanzmaus-reversing) | the bank dump, decoded from captures: framing, packing, the pattern layout ([write-up](https://windfis.ch/tanzmaus/tanzmaus.html)) |
| A2 | [francoisromain/tanzmaus-specs](https://github.com/francoisromain/tanzmaus-specs) | the sample upload ([sysex.md](https://github.com/francoisromain/tanzmaus-specs/blob/main/sysex.md)), the OS file and its checksum ([firmware.md](https://github.com/francoisromain/tanzmaus-specs/blob/main/reverse/firmware.md)), the board's parts ([pcb-visual-analysis.md](https://github.com/francoisromain/tanzmaus-specs/blob/main/reverse/pcb-visual-analysis.md)); written with AI help, by its author's note |
| A3 | [linuxbender/tanzmaus-app](https://github.com/linuxbender/tanzmaus-app) | a Web MIDI sample manager for the 32 slots |
| A4 | [Elektronauts, MFB Tanzmaus thread, post 85](https://www.elektronauts.com/t/mfb-tanzmaus/13803/85) | where the maker's update package is archived |
| A5 | [Synthtopia, 1 Feb 2016](https://www.synthtopia.com/content/2016/02/01/mfb-tanzmaus-tanzbar-lite-analog-drum-machines-2016-namm-show/) | the NAMM 2016 showing |
| A6 | [Matrixsynth, Aug 2015](https://www.matrixsynth.com/2015/08/new-mfb-tanzmaus-analogue-drumcomputer.html) | the first preview |
| A7 | [CDM, 29 Jun 2021](https://cdm.link/2021/06/rip-berlin-synth-drum-machine-legend-manfred-frickes-of-mfb/) | Manfred Fricke's death |
