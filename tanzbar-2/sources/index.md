# MFB Tanzbär 2: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | MFB, Tanzbär 2 Operating Manual, English | made 14 Dec 2018, OS 1.03; 28 pp.; SHA-256 `05b174860616046d67d5298c6ff3535582ea51fdb191899170c3451e69e21e45` | [a dealer's copy (allfordj.ru)](https://www.allfordj.ru/upload/iblock/fc5/rukovodstvo_polzovatelya_mfb_tanzbar_2.pdf) | panel drawing (p. 8), legend (p. 9), modes, shift functions, sample transfer, update (keys DATA3 + DATA4), MIDI CC table |
| D2 | MFB, Tanzbär 2 Bedienungsanleitung, German | made 14 Dec 2018, OS 1.03; 28 pp.; SHA-256 `68510c6d5dbb2a5b346636c76146d40a6641f7f04e09defe51d4196d9f8dcf9a` | [a dealer's copy (korn.eu)](https://cdn.korn.eu/documents/product/265803_m.pdf) | the same, with the update keys DATA1 + DATA2 (encoders) and MIDI-only update |

Facts are paraphrased, not quoted.

## Firmware builds read

None. MFB's tools package (`tanzbaer2_tools.zip` on mfberlin.de) is known only by name.

## Tools

None.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [linuxbender/tanzbaer-2-app](https://github.com/linuxbender/tanzbaer-2-app) | a Web MIDI sample manager ([live page](https://linuxbender.github.io/tanzbaer-2-app/)); its code holds the sample-transfer SysEx, the slot list and the CRC (built file read at commit d415184f, 9 Apr 2026) |
| A2 | [francoisromain/tanzmaus-specs](https://github.com/francoisromain/tanzmaus-specs) | the Tanzmaus's sample and OS SysEx; the same CRC routine |
| A3 | [Windfisch/tanzmaus-reversing](https://github.com/Windfisch/tanzmaus-reversing) | the Tanzmaus bank dump; MFB's maker ID |
| A4 | [Gearspace, Tanzbar 2 thread](https://gearspace.com/threads/tanzbar-2.1214164/page-14) | owners' reports of OS 1.07 and 1.08b, the update by MIDI only, a unit stuck in the loader (pages 14–17); read through search excerpts, as the site refuses scripted reads |
| A5 | [gearnews, Superbooth 2018](https://www.gearnews.com/superbooth-2018-mfb-announce-tanzbar-2-hybrid-drum-machine) | the announcement |
| A6 | [gearnews, Oct 2018](https://www.gearnews.com/tanzbar-2-the-hybrid-drum-computer-from-mfb-is-ready-to-make-beats) | availability and price |
| A7 | [CDM, 29 Jun 2021](https://cdm.link/2021/06/rip-berlin-synth-drum-machine-legend-manfred-frickes-of-mfb/) | Manfred Fricke's death |
| A8 | [Elektronauts, MFB Tanzbär 2 thread](https://www.elektronauts.com/t/mfb-tanzbar-2/55737) | owners' discussion from the launch on |
