# E-mu Emulator IV and e64: file and filesystem formats

What user data the device stores and how. The firmware image format is in
[boot-and-firmware.md](https://wiki.jamtronix.com/emulator-iv/boot-and-firmware/index.md); how a dump travels over MIDI or USB is in the midi-* files. This
file is the data once it is off the wire or off the disk.

## Storage

| ID | Medium | Holds | Tag |
|---|---|---|---|
| M1 | Sample RAM (SIMMs) | the samples of the bank in memory; lost at power-off | documented |
| M2 | CPU RAM (1 MB, about half for presets) | presets, voices, the bank's structure; lost at power-off | documented (EOS 4.0 manual) |
| M3 | Flash and EEPROM | the OS; the Master settings, saved on leaving the Master module | documented |
| M4 | SCSI disks, magneto-optical, CD-ROM | banks in folders, in E-mu's own disk filesystem; an optional internal hard disk | documented |
| M5 | 3.5-inch HD floppy | banks (one floppy or several), the OS | documented |

A bank holds up to 1,000 samples and 1,000 presets (documented). The EIV reads Emulator III and IIIx, Emax II and Akai S1000/S1100
libraries as well as its own, and imports them on loading (documented: EIV manual); Akai S3000 support came with 4.01
(documented: software history). EOS 3.00b's image holds no "Ensoniq" string, where 4.62's has eight: the Ensoniq EPS/ASR import of EOS 4 is not in 3.00b
(code).

## Formats

No source describes the disk or bank formats as written by versions before EOS 4. Tools that read "EIV" disks and banks
treat them as the EMU3 disk filesystem and the `.E4B` bank, the formats described for EOS 4.62 in
[e6400/file-formats.md](https://wiki.jamtronix.com/e6400/file-formats/index.md): [dagargo/emu3fs](https://github.com/dagargo/emu3fs) mounts EIII and EIV disks,
and [lentferj/mpc2emu](https://github.com/lentferj/mpc2emu), [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss)
and [FireNX70/sampler_doc](https://github.com/FireNX70/sampler_doc) handle `.E4B` (reported). Whether a bank saved by 1.x or 2.x
differs (fewer chunks, fewer cords) is not known: not decoded.
