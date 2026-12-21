# MOTU 828mk3: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | *828mk3 User Guide* | — | [manualslib (a third-party copy)](https://www.manualslib.com/manual/454634/Motu-828mk3.html) | that the unit has MIDI IN and OUT; not read in full |
| D2 | MOTU firmware tech note and updater readme | — | [tech note](https://motu.com/techsupport/technotes/firmware), [readme](https://cdn-data.motu.com/downloads/audio/MOTU_Audio_Interface_Firmware_README.html) | how firmware is updated |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

None.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | the Linux kernel source (read, not built) | the model IDs, the MIDI transport and the register offsets |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [Linux `snd-firewire-motu`](https://github.com/torvalds/linux/tree/master/sound/firewire/motu) (Takashi Sakamoto) | the FireWire driver: audio, MIDI, clock; both 828mk3 versions in [`motu-protocol-v3.c`](https://github.com/torvalds/linux/blob/master/sound/firewire/motu/motu-protocol-v3.c) |
| A2 | [alsa-project/snd-firewire-ctl-services](https://github.com/alsa-project/snd-firewire-ctl-services) ([announcement](https://lists.linuxaudio.org/archives/linux-audio-dev/2021-October/038237.html)) | user-space mixer and DSP control: registers and the command-DSP protocol, with an 828mk3 model for each version |
| A3 | [alsa-project/libhinawa](https://github.com/alsa-project/libhinawa) | the FireWire transaction library A2 is built on |
| A4 | [takaswie/hinawa-utils](https://github.com/takaswie/hinawa-utils) | older Python control tools from the same author |
| A5 | [FFADO](https://en.wikipedia.org/wiki/FFADO) | an older user-space FireWire audio stack that supports MOTU units; one [report of its MIDI crashing](https://discourse.ardour.org/t/motu-828mkii-midi-issues/104556) on the earlier 828mkII |
| A6 | [Khron's Cave: MOTU 828 mk3 teardown](https://khronscave.blogspot.com/2021/07/72-motu-828-mk3-teardown.html) | the chips and the board's USB header |
| A7 | [altstrument](https://altstrument.org/) ([its data](https://github.com/philmillman/altstrument)) | lists no custom firmware or tool for the 828mk3 |

We found no MOTU protocol document, firmware disassembly, update-file description, service manual or test-mode
report.
