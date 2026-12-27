# Emulator II: file and filesystem formats

What user data the device stores and how. The firmware image format is in
[boot-and-firmware.md](https://wiki.jamtronix.com/emulator-ii/boot-and-firmware/index.md); how a dump travels over MIDI or USB is in the midi-* files. This
file is the data once it is off the wire or off the disk.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | RAM, not kept at power-off | the bank: samples, presets, sequences, settings | the panel | documented ([owner's manual](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=127)); reported (no battery-backed memory: [Electronics & Music Maker, Nov 1984](https://www.muzines.co.uk/articles/emulator-ii/7998)) |
| M2 | 5.25-inch floppy, DS/DD | library disks (samples and the OS) and performance disks (banks with presets) | Disk module | documented ([owner's manual](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=13)); reported ([Electronics & Music Maker, Nov 1984](https://www.muzines.co.uk/articles/emulator-ii/7998)) |
| M3 | Internal hard disk (EII+HD) | banks and the OS; it cannot read or write library-disk data | Disk 2 and Disk 7, Special 17–22 | documented ([owner's manual, hard disk supplement](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=151)) |
| M4 | CD-ROM, with an Optical Media drive | sound library | the computer port or SCSI, by different reports | reported ([synth-diy.org EII list archive](https://synth-diy.org/yg-archives2/group/emulatorII-list/thread/11); [Sound On Sound, Sep 2000](https://www.soundonsound.com/reviews/emu-systems-emulator-ii)) |

## Formats

The byte layout is not restated here: [ConvertWithMoss's Emulator II disk notes](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/EMULATOR2_FORMAT.md) describe it. What others have decoded:

| ID | Item | What is known | Tag |
|---|---|---|---|
| D1 | Floppy track format | reverse-engineered by the Software Preservation Society, with tests and information from Kris Van de Cappelle and Jan Kiefer | reported ([HxC Floppy Emulator](https://hxc2001.com/floppy_drive_emulator/)) |
| D2 | Disk images | `.emuiifd` and `.eii`; on an HxC or Gotek the OS image `emuiios.emuiifd` must sit in the folder with the bank files | reported ([HxC Floppy Emulator](https://hxc2001.com/floppy_drive_emulator/); [HxC Gotek image loaders](https://hxc2001.com/docs/gotek-floppy-emulator-hxc-firmware/pages/emulation-from-images.html)) |
| D3 | Bank file | `.EII`, read (not written) by Awave Studio from version 12.9 | reported ([Awave Studio 12.9, KVR news](https://www.kvraudio.com/news/fmj-software-updates-awave-studio-to-v12-9-63471)) |
| D4 | Bank, in EOS | EOS on the E6400 recognises an EII bank and converts it as it loads | reported ([E6400 file formats](https://wiki.jamtronix.com/e6400/file-formats/index.md#formats)) |
| D5 | Sample data | 8-bit companded words ([hardware.md](https://wiki.jamtronix.com/emulator-ii/hardware/index.md#block-by-block)); the companding curve is not published here | reported |
| D6 | Converter software | [EMXP](https://www.matrixsynth.com/2007/06/emxp.html) supports the Emulator II in part | reported ([MATRIXSYNTH](https://www.matrixsynth.com/2007/06/emxp.html)) |
| D7 | Bank layout | a double-sided disk of 573,440 bytes, which is E-mu's 160 tracks of `0xE00` bytes (documented: the debug ROM in the [service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual); the match is inferred); the first 22 tracks may hold the OS, the rest a bank of up to 100 voices (sample, loop, settings) and up to 100 presets over the 61 keys; voices at a fixed 27,777 Hz | reported ([git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss)) |
| D8 | Converter | [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) reads and writes Emulator II banks as HxC `.hfe` or raw `.emuiifd` images | reported ([ConvertWithMoss formats](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/README-FORMATS.md#e-mu-emulator-ii)) |
