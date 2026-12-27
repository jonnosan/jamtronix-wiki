# Emax: file and filesystem formats

What user data the device stores and how. The firmware image format is in
[boot-and-firmware.md](https://wiki.jamtronix.com/emax/boot-and-firmware/index.md); how a dump travels over MIDI or USB is in the midi-* files. This
file is the data once it is off the wire or off the disk.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Sound and program RAM, lost at power-off | the bank: up to 99 presets, samples, sequences; the OS | the panel | documented ([owner's manual](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)); reported (99 presets: [Making Music, Sep 1987](https://www.muzines.co.uk/articles/emu-emax-hd/13177)) |
| M2 | EEPROM (NS 9306) | filter trims and controller calibration | Recalibrate, Filter Trims | documented ([service manual](https://archive.org/details/e-mu_systems_emax_service_manual_searchable); [diagnostics manual](https://archive.org/details/E-mu-EMAX-Diagnostics)) |
| M3 | 3.5-inch DS/DD floppy | one bank and the OS; loading a full one takes about 26 s | Load All, Preset Management, Sequencer Manage | documented ([owner's manual](https://www.vintagesynth.com/sites/default/files/2017-05/EmaxManual.pdf)); reported (time: [Music Technology, Jan 1987](https://www.muzines.co.uk/articles/e-mu-emax-sampler/226)) |
| M4 | Internal 20 MB hard disk (HD) | about 36 banks, each loading in 3 to 4 s | hard-disk functions; program change on the SE HD | reported ([Making Music, Sep 1987](https://www.muzines.co.uk/articles/emu-emax-hd/13177); [Music Technology, Jun 1988](https://www.muzines.co.uk/articles/e-mu-emax-se-hd/1103)) |
| M5 | CD-ROM | libraries; the SE software added a CD-ROM interface | read only | reported ([Music Technology, Jun 1988](https://www.muzines.co.uk/articles/e-mu-emax-se-hd/1103)) |

## Formats

The byte layout is not restated here: [ConvertWithMoss's Emax bank notes](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/EMAX_FORMAT.md) describe it, reverse-engineered from factory banks. What others have done:

| ID | Item | What is known | Tag |
|---|---|---|---|
| D1 | Sample data | E-mu's own compressed format, about 8 bits a sample on average (not plain companding); shared with the Emulator II's sampling format | documented ([service manual](https://archive.org/details/e-mu_systems_emax_service_manual_searchable)); reported ([Electronics & Music Maker, Aug 1986](https://www.muzines.co.uk/articles/e-mu-systems-emax/1938)) |
| D2 | Bank files | `.EM1` for the Emax (and `.EM2` for the Emax II); `.EB1` too, in Awave's list | reported ([HxC Floppy Emulator](https://hxc2001.com/floppy_drive_emulator/); [Awave Studio 12.9, KVR](https://www.kvraudio.com/news/fmj-software-updates-awave-studio-to-v12-9-63471)) |
| D3 | Floppy images | read and written by the HxC software; its Gotek firmware's EMAX loader serves `.em1` files, with the OS image `emaxos.emx` in the same folder. Plain `.IMG` images are also listed | reported ([HxC Floppy Emulator](https://hxc2001.com/floppy_drive_emulator/); [HxC Gotek image loaders](https://hxc2001.com/docs/gotek-floppy-emulator-hxc-firmware/pages/emulation-from-images.html)) |
| D4 | EMXP | reads and writes Emax sound and OS data on floppies, Zip disks and CD-ROMs, converts WAV to Emax; partly also Emulator II and III. Users convert raw images to `.em1` with it, or with a later IMG2EMX tool | reported ([MATRIXSYNTH](https://www.matrixsynth.com/2007/06/emxp.html); [HxC forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=10204)) |
| D5 | Converters | Chicken Systems' Translator added Emax I banks as a source format; a 2008 user found its support incomplete | reported ([synth-diy.org Emax list](https://synth-diy.org/yg-archives2/group/emax/thread/4826/)) |
| D6 | Sample transfer | the SE takes samples by the MIDI Sample Dump Standard; E-mu's SysEx includes MMA sample dump | reported ([Music Technology, Jun 1988](https://www.muzines.co.uk/articles/e-mu-emax-se-hd/1103)); documented ([service manual](https://archive.org/details/e-mu_systems_emax_service_manual_searchable)) |
| D7 | Bank | one bank holds up to 100 presets, their voices and all the sample audio, a straight copy of memory; the same bank is on floppies, hard disks and the `.EM1` and `.EB2` library files; a voice's 48 parameters are packed into 32 bytes | reported ([git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss)) |
| D8 | Converter | [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) reads and writes Emax and Emax II banks from files and floppy, hard-disk and CD images; its author says written banks are not yet tried on hardware | reported ([ConvertWithMoss formats](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/README-FORMATS.md#e-mu-emax--emax-ii)) |
