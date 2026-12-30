# Casio RZ-1: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Casio, RZ-1 owner's manual (English), a typeset copy | 36 pages | [manuals.fdiskc.com](https://manuals.fdiskc.com/flat/Casio%20RZ-1%20owners%20Manualpdf.pdf) | modes, displays, MIDI and its implementation chart (last page), memory backup, specifications; the control-panel figure on page 6 for [panel.json](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/rz-1/panel.json) |
| D2 | Casio, RZ-1 service manual and parts list | — | [ManualsLib](https://www.manualslib.com/manual/984885/Casio-Rz-1.html) | not read; cited by [R-Massive](https://zine.r-massive.com/casio-rz-1-mt-jack/) for the tape format |

Facts are paraphrased from these documents, not quoted; screen texts are quoted as the manual shows them.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | µPD7811 internal mask ROM (`upd7811g-120`) | 4,096 bytes | `da38606405c83cad55b10f945bf55f324bb2d5c25c9e733e66cc7e8dfa9b88fe` | the MAME `rz1` set, matching it byte for byte; not linked, as Casio never issued it |
| R2 | program mask ROM (`program`), mapped at `4000` | 16,384 bytes | `7d944d7b574568112eb298349991ebb6e1a5d2b53ee5b48e316ff9934c5b5eed` | the MAME `rz1` set, matching it byte for byte; not linked |
| R3 | sound ROMs `sound_a` (CM5) and `sound_b` (CM6) | 32,768 bytes each | `sound_a` `98eae24b28a055c22b1c90525695fda5cc8d38255c570d866d6fe6495d159ba8`; `sound_b` `0ff39cdf9ed7fb683890b0bca056dab0528f545b72ca1b528b1dc03480ca483a` | the MAME `rz1` set, matching it byte for byte; identified only, not read |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | Ghidra with the UPD78XX module of [aleph-void/Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare), `upd78:LE:16:default` | reading R1 and R2 as one image ([quick start](https://wiki.jamtronix.com/rz-1/boot-and-firmware/index.md#ghidra-quick-start)) |
| T2 | [MAME rz1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/casio/rz1.cpp) | the memory map used to set up the read; the ROM set the images were matched against |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME rz1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/casio/rz1.cpp) | working emulation: chips, memory map, ports, the RAM-test keys, tape and MIDI |
| A2 | [MAME upd934g.cpp](https://github.com/mamedev/mame/blob/master/src/devices/sound/upd934g.cpp) | the µPD934G percussion generator |
| A3 | [MAME rz1_cass software list](https://github.com/mamedev/mame/blob/master/hash/rz1_cass.xml) | Casio's sound tape and owners' data tapes |
| A4 | [R-Massive: RZ-1 MIDI SysEx](https://zine.r-massive.com/casio-rz-1-midi-sysex/) | the sample and rhythm dump protocol, with a dump utility and WAV converter |
| A5 | [R-Massive: RZ-1 MT jack](https://zine.r-massive.com/casio-rz-1-mt-jack/) | the tape format, an encoder and decoder |
| A6 | [R-Massive: RZ-1 firmware hacking](https://zine.r-massive.com/casio-rz-1-firmware-hacking/) | CPU, program ROMs, reading the internal ROM |
| A7 | [R-Massive: RZ-1 custom firmware](https://zine.r-massive.com/casio-rz-1-custom-firmware/) | third-party firmware v1.96 and v2.0u |
| A8 | [R-Massive: RZ-1 CPU replacement](https://zine.r-massive.com/casio-rz1-cpu-replacement/) | a µPD7810 with one EPROM for both programs |
| A9 | [R-Massive: RZ-1 PCM sound ROM hacking](https://zine.r-massive.com/casio-rz-1-pcm-sound-rom-hacking/) | the sound ROM layout and EPROM swaps |
| A10 | [Circuitbenders: RZ-1](https://www.circuitbenders.co.uk/newsarchive/RZ1.html) | bending modifications; the rear tone controls |
| A11 | [Vintage Synth Explorer: RZ-1](https://www.vintagesynth.com/casio/rz-1) | overview |
| A12 | [Sound On Sound, May 1986: Sampling Perc!](https://www.muzines.co.uk/articles/sampling-perc/1561) | review |
| A13 | [Electronics & Music Maker, Apr 1986: Beauty and the Beat](https://www.muzines.co.uk/articles/beauty-and-the-beat/9279) | review |
| A14 | [International Musician, Apr 1986: Casio RZ-1](https://www.muzines.co.uk/articles/casio-digital-sampling-rhythm-composer-rz-1/5164) | review |
| A15 | [armandvedel/Casio-RZ-1](https://github.com/armandvedel/Casio-RZ-1) | [MAME's RZ-1 driver](https://github.com/mamedev/mame/blob/master/src/mame/casio/rz1.cpp) as a VST3 and AU instrument, with the panel drawn and played |
| A16 | [Vintage Emulator Studio](https://github.com/antoniograzioli/VintageEmulatorStudio) | a MAME-based plug-in (AU, VST3) whose machines include the RZ-1 |
| A17 | [jamiegrier7-alt/Drum-Rom-Designer-Casio-Rz-1](https://github.com/jamiegrier7-alt/Drum-Rom-Designer-Casio-Rz-1) | builds RZ-1 sample ROM images from synthesised or sampled sounds, and loads them live into a modified unit; early work |
| A18 | [bhamadicharef/Casio-RZ1-Schematics](https://github.com/bhamadicharef/Casio-RZ1-Schematics) | Scanned RZ-1 service schematics: main PCB (3 sheets), multiplexer/amp, sub PCB, console and display PCBs, block diagram, plus a combined PDF (~17 MB). Useful for the hardware/ROM address rows |
