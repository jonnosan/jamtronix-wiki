# Behringer V-AMP PRO and BASS V-AMP PRO: sources

## Documents

| ID | Title | Version and date | Where from | Used for |
|---|---|---|---|---|
| D1 | V-AMPIRE / V-AMP PRO / V-AMP 2 user's manual | 1.1, March 2003 | [manualsdir copy](https://www.manualsdir.com/manuals/52249/behringer-v-amp-pro-v-amp-2-v-ampire.html) | V-AMP PRO controls, MIDI chart, connections, specifications, the panel drawing |
| D2 | BASS V-AMP / BASS V-AMP PRO user's manual | a later edition, no date | [manualsdir copy](https://www.manualsdir.com/manuals/53706/behringer-lx1b-pro-lx1b.html) | BASS controls, MIDI chart, the panel dumps (§8.4.1), the panel drawing |

The two manuals are cited as A1 and A2 in [midi-documented.md](https://wiki.jamtronix.com/v-amp-pro/midi-documented/index.md#sources). The separate SysEx
document both charts refer to was not found.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | V-AMP PRO 2.2.3 | 65,536 | `13ab73071a13b3a1df9d38bab6ccdc1b6f6b38b01b49a35f5f77657d1d2e31bc` | dumped from the program chip by [Edward d-tech](https://www.dtech.lv), in the Internet Archive's [vintage-synth-firmware-collection](https://archive.org/details/vintage-synth-firmware-collection) |
| B2 | BASS V-AMP PRO 1.09 | 131,072 | `aaaa52976c5ff957821a1baf534ecb916f30c2b5402c7100429098db0b1e2136` | the same collection, also dumped by [Edward d-tech](https://www.dtech.lv) |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | [Ghidra](https://github.com/NationalSecurityAgency/ghidra), 8051 setting | the 80C32 programs, one 64 KB bank at a time |
| T2 | [xemu dsp56300](https://github.com/xemu-project/dsp56300) disassembler | checking that the BASS's second bank is not DSP code |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| PA1 | [linux-audio-user, "Anybody compiled Free V-Amp?" (2006)](https://lists.linuxaudio.org/hyperkitty/list/linux-audio-user@lists.linuxaudio.org/message/MF3WLTMTO2ZJPIB4OSAUFEQSZHYWJHHN/) | a V-AMP PRO owner on the dump: one chunk for all 125 patches, about 58 bytes a patch; a Qt editor design |
| PA2 | [creepingnet, The Behringer V-AMP 2/PRO Page](https://creepingnet.neocities.org/geartech/geartech/digital/vamp) | an owner's page on the V-AMP PRO and V-AMP 2 |
| PA3 | [Edward d-tech](https://www.dtech.lv) | both public images and their chip lists |
