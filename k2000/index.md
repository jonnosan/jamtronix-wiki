# Kurzweil K2000R, K2500R and K2600R

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Kurzweil Music Systems, a product line of Young Chang |
| I2 | Model(s) covered | the rack models K2000R, K2500R and K2600R and their sampling versions (K2000RS, K2500RS, K2600RS, the K2vxR); the keyboards share their programs. The family is called K2 below. Where a fact is for one generation only, it says so |
| I3 | Firmware studied | none: no firmware image was read. Facts are from Kurzweil's manuals and support pages, MAME and other people's published work |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | K2000 1991, K2500 1996, K2600 1999 (reported: [Vintage Synth Explorer K2000](https://www.vintagesynth.com/kurzweil/k2000), [K2500](https://www.vintagesynth.com/kurzweil/k2500), [K2600](https://www.vintagesynth.com/kurzweil/k2600)) |
| I8 | Latest official firmware | K2000 OS 3.87, in EPROMs (documented: [Kurzweil K2000 support page](https://kurzweil.com/k2000/)); K2500 OS 3.02 without KDFX and 5.01 with KDFX (documented: [Kurzweil K2500R page](https://kurzweil.com/k2500r/)); K2600 OS 4.11 (documented: [Kurzweil K2600R page](https://kurzweil.com/k2600r/)) |
| I9 | Program storage | EPROMs on the K2000, flash on the K2500 and K2600 (documented); the K2000 has two engine EPROMs for the OS and two setup EPROMs for the factory objects; whether a K2vx has flash is not settled ([V1 to V5](https://wiki.jamtronix.com/k2000/boot-and-firmware/index.md#firmware-images)) |
| I10 | Update path | K2000 EPROM swap, K2500 and K2600 OS file from floppy or SCSI (documented); the K2000's by a service centre; the later models install through the boot loader, OS then objects; Kurzweil still publishes those files ([U1 to U4](https://wiki.jamtronix.com/k2000/boot-and-firmware/index.md#firmware-update)) |
| I11 | Tools to start with | [rommix0/kurzweil-k2000-reborn](https://github.com/rommix0/kurzweil-k2000-reborn) runs the original K2000 OS (reported); [MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp) is a skeleton without sound; [psobot/k2000](https://github.com/psobot/k2000) speaks the whole SysEx protocol, screen read included; files: [KurzFiler](https://sourceforge.net/projects/kurzfiler/), [xrisw-aeae/wav2krz](https://github.com/xrisw-aeae/wav2krz), [c-g-dev/krz2wav](https://github.com/c-g-dev/krz2wav) (reported) |
| I12 | Hazards | SysEx DELBANK deletes RAM banks without asking (documented); type 0 and bank 127 delete all of them; DEL, CHANGE, WRITE and MOVEBANK also delete or replace objects (documented, [X6 to X8](https://wiki.jamtronix.com/k2000/midi-documented/index.md#X6), [B4, B5](https://wiki.jamtronix.com/k2000/midi-documented/index.md#B4)); Hard Reset from the boot loader or from 1 + 2 + 3 erases user RAM, as do some diagnostics (documented, [K1, K2](https://wiki.jamtronix.com/k2000/boot-and-firmware/index.md#K1)); an OS install cannot be interrupted (documented, [U2](https://wiki.jamtronix.com/k2000/boot-and-firmware/index.md#U2)) |
| I13 | How a custom build gets in | An OS file through the boot loader (K2500, K2600) or new EPROMs (K2000) (inferred); untried; a failed or missing OS leaves the boot loader, which can install again (inferred, [U5](https://wiki.jamtronix.com/k2000/boot-and-firmware/index.md#U5)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete: Kurzweil's SysEx chapter (object dump and load, bank messages, remote button presses, screen read) restated | [midi-documented.md](https://wiki.jamtronix.com/k2000/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found; owners' timing notes on the screen read | [midi-undocumented.md](https://wiki.jamtronix.com/k2000/midi-undocumented/index.md) |
| S3 | Hardware and memory map | K2000 chips and a partial memory map from MAME and an emulator project; K2500 and K2600 chips not found | [hardware.md](https://wiki.jamtronix.com/k2000/hardware/index.md) |
| S4 | Boot and firmware update | boot loader and its menu, power-on keys, the EPROM and flash update paths, OS versions | [boot-and-firmware.md](https://wiki.jamtronix.com/k2000/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | DOS-format media; the KRZ object file's header and object framing, reported | [file-formats.md](https://wiki.jamtronix.com/k2000/file-formats/index.md) |
| S6 | Menu map | modes and the boot loader from the manuals, and the hidden Pong game and random DSP generator from Kurzweil's FAQ; a script can press every button and read the screen | [menu-map.md](https://wiki.jamtronix.com/k2000/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **A documented remote front panel**: SysEx `PANEL` (`14h`) presses any button or turns the wheel, and `ALLTEXT`, `PARAMVALUE`, `PARAMNAME` and `GETGRAPHICS` (`15h`–`18h`) read the 8 × 40 text screen and the 240 × 64 graphics layer; with the Buttons parameter on, the unit sends its own button presses | documented |
| F2 | **SysEx header `F0 07 dd 78`** (Kurzweil `07`, device ID, product `78h`) for every object operation: dump, load, write, read, directory, new, delete, rename, whole-bank read, list, delete and move | documented |
| F3 | **A boot loader**, reached by pressing EXIT while Please wait shows: install the OS or ROM objects into flash from floppy or SCSI, run the system, hard reset, run the OS's diagnostics or the boot block's own; the K2000 instead offers Hard Reset and Diagnostics when 1, 2 and 3 are held at power-on | documented ([Kurzweil support pages](https://kurzweil.com/k2500r/), manuals) |
| F4 | K2000 OS updates are EPROM swaps by a service centre, with Calvin ("C") and Janis ("J") builds for the two sample-addressing chips; the K2500 and K2600 update their flash from a DOS floppy or SCSI. A 1999 K2000-series guide describes a flash boot loader for the K2vx, which conflicts with Kurzweil's support pages | documented |
| F5 | Files (`.KRZ`, `.K25`, `.K26`) start with a 32-byte header whose magic is `PRAM`, followed by objects each prefixed with a negative size, then big-endian 16-bit sample data | reported ([xrisw-aeae/wav2krz](https://github.com/xrisw-aeae/wav2krz)) |
| F6 | K2000 CPU is a Toshiba TMP68301 (68000 core); voices come from two Hobbes DSP chips and a Calvin or Janis sample chip | reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp)) |
| F7 | **Hidden features** that Kurzweil's FAQ says are not in the manual: a Pong game (Master, Util, the blank soft button, Setup; or a Search String for game or pong) that plays notes on MIDI channel 16, and a random DSP generator on the same page (Effects makes new ALLPASS code, Quick Access shows or takes a 4-digit seed) | documented ([Kurzweil support FAQ, Hidden Features](https://kurzweil.com/k2500r/)) |

Across models: [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/k2000/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
