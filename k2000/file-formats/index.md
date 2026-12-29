# Kurzweil K2000R, K2500R and K2600R: file and filesystem formats

What user data the device stores and how. The firmware image format is in
[boot-and-firmware.md](https://wiki.jamtronix.com/k2000/boot-and-firmware/index.md); how a dump travels over MIDI is in the midi-* files. This
file is the data once it is off the wire or off the disk.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | battery-backed object RAM (PRAM) | programs, setups, keymaps, songs, other objects | kept by three AA cells | documented |
| M2 | sample RAM (SIMMs) | samples | lost at power-off | documented |
| M3 | 3.5-inch floppy | DOS format, 720 KB or 1.44 MB | Disk mode | documented ([Kurzweil K2500R page](https://kurzweil.com/k2500r/)) |
| M4 | SCSI disks | DOS FAT partitions of up to 2 GB; drives to 8 GB with K2500 OS 2.98 (no KDFX) or 4.44 (KDFX), and the K2600 | Disk mode | documented ([Kurzweil K2500R page](https://kurzweil.com/k2500r/)) |
| M5 | CD-ROM | ISO 9660 from K2000 3.87, K2500 2.88B or 4.21B, and every K2600; earlier, images of a Kurzweil hard disk | Disk mode | documented ([Kurzweil K2000 support page](https://kurzweil.com/k2000/)) |
| M6 | SCSI sample transfer | SMDI to and from a computer | | documented ([Kurzweil K2500R page](https://kurzweil.com/k2500r/)) |
| M7 | Foreign files | WAV, AIFF, standard MIDI files; Akai, Roland, Ensoniq and other sampler formats | Disk mode, import | documented ([Kurzweil K2000 support page](https://kurzweil.com/k2000/)) |

## Formats

### File kinds

| ID | Extension | Holds | Tag |
|---|---|---|---|
| Y1 | `.KRZ` | K2000 objects (programs, keymaps, samples …) | documented |
| Y2 | `.K25`, `.K26` | the same for the K2500 and K2600; the newer models load older files, and compatibility files help the other way | documented ([Kurzweil K2500R page](https://kurzweil.com/k2500r/)) |
| Y3 | `.KOS` | an operating system for the boot loader ([layout](#os-file-kos)) | documented (K2vx guide) |
| Y4 | `BOOT.MAC` | a macro the unit loads at start-up | documented ([Kurzweil K2500R page](https://kurzweil.com/k2500r/)); reported ([lentferj/k2kremote](https://github.com/lentferj/k2kremote)) |

### Object file (`.KRZ`, `.K25`, `.K26`)

| ID | Part | Contents | Tag |
|---|---|---|---|
| F1 | Header, 32 bytes | magic `PRAM`, then a 4-byte offset to the sample data, then six words of which one holds a software version | reported ([xrisw-aeae/wav2krz](https://github.com/xrisw-aeae/wav2krz)) |
| F2 | Objects | each starts with its size as a negative 4-byte number, then a 2-byte hash (type × 1,024 + ID), a 2-byte size, the name and the data, padded to 4 bytes | reported ([xrisw-aeae/wav2krz](https://github.com/xrisw-aeae/wav2krz)) |
| F3 | Object types in files | program 36, keymap 37, sample 38 (the file's own numbering) | reported ([xrisw-aeae/wav2krz](https://github.com/xrisw-aeae/wav2krz)) |
| F4 | End | a zero word | reported ([xrisw-aeae/wav2krz](https://github.com/xrisw-aeae/wav2krz)) |
| F5 | Sample data | 16-bit big-endian PCM, one block after the objects | reported ([xrisw-aeae/wav2krz](https://github.com/xrisw-aeae/wav2krz)) |

The writer credits [KurzFiler](https://sourceforge.net/projects/kurzfiler/), the older Java tool, for the format. Whether SysEx object data (WRITE messages) carries the same per-object bytes is not established here (inferred: likely, since both are the unit's object database).

### OS file (`.KOS`)

The layout as [psobot's KOS packer](https://gist.github.com/psobot/bf50c2090bb0fbe5380aefaafea17eed) reads and writes it. The K2500 5.01 and 3.02 and K2600 4.11 files ([R3](https://wiki.jamtronix.com/k2000/sources/index.md#R3)–[R6](https://wiki.jamtronix.com/k2000/sources/index.md#R6)) parse this way: `SYS0` followed directly by the blocks, `SYS2` by the three words (code).

| ID | Part | Contents | Tag |
|---|---|---|---|
| O1 | Header | `SYS0` (K2500), or `SYS2` (K2600) followed by three 4-byte words: the number of files in the set, this file's index, its number of blocks | reported ([psobot's KOS packer](https://gist.github.com/psobot/bf50c2090bb0fbe5380aefaafea17eed)) |
| O2 | Blocks | each a 4-byte big-endian flash address, then 128 KB (`0x20000`) of data, then a 4-byte checksum | reported ([psobot's KOS packer](https://gist.github.com/psobot/bf50c2090bb0fbe5380aefaafea17eed)) |
| O3 | Block checksum | over the block's bytes: add the byte, then rotate the 32-bit sum left by one bit | reported ([psobot's KOS packer](https://gist.github.com/psobot/bf50c2090bb0fbe5380aefaafea17eed)) |
| O4 | K2600 sets | the OS is split over several `.KOS` files (A, B …), at most 11 blocks each | reported ([psobot's KOS packer](https://gist.github.com/psobot/bf50c2090bb0fbe5380aefaafea17eed)) |

The packer is reported to work for the K2500 and K2600 and not the K2661. [Peter Sobot, "Patching the
K2500"](https://petersobot.com/blog/patching-the-k2500/) describes flashing an OS changed this way.

### Tools

| ID | Tool | Reads, writes | Tag |
|---|---|---|---|
| W1 | [KurzFiler](https://sourceforge.net/projects/kurzfiler/) | KRZ, K25, K26 files: list, edit, extract and build | reported |
| W2 | [xrisw-aeae/wav2krz](https://github.com/xrisw-aeae/wav2krz) | WAV to KRZ, K25, K26 and Forte files | reported |
| W3 | [c-g-dev/krz2wav](https://github.com/c-g-dev/krz2wav) | KRZ to WAV; extracts KRZ files from Kurzweil CD images | reported |
| W4 | [lentferj/mpc2emu](https://github.com/lentferj/mpc2emu) | converts libraries to the K2000 and builds disk and CD images | reported |
| W5 | [psobot/k2000](https://github.com/psobot/k2000) | reads and writes objects over SysEx | reported |
| W6 | [Chicken Systems Translator](https://www.chickensys.com/translator/) | converts to and from Kurzweil formats | reported |
| W7 | [Awave Studio](https://www.fmjsoft.com/awavestudio.html) | reads K2000, K2500 and K2600 CDs, native and ISO 9660 | reported |
