# Emulator (Emulator I): file and filesystem formats

What user data the device stores and how. The firmware image format is in
[boot-and-firmware.md](https://wiki.jamtronix.com/emulator/boot-and-firmware/index.md); how a dump travels over MIDI or USB is in the midi-* files. This
file is the data once it is off the wire or off the disk.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | RAM, 128 KB, not kept at power-off | the two sounds in play | the panel | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| M2 | 5.25-inch floppy | two sounds, upper and lower; loading one takes about 7 s, saving both about 20 s | GET UPPER, GET LOWER, SAVE | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |

## Formats

The byte layout of the disk is not restated here: [ConvertWithMoss's Emulator disk notes](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/EMULATOR1_FORMAT.md) describe it in full. In outline, from others' work:

| ID | Item | What is known | Tag |
|---|---|---|---|
| D1 | Track format | first dumped and decoded by the Software Preservation Society, credited by the [HxC Floppy Emulator](https://hxc2001.com/floppy_drive_emulator/) | reported ([HxC Floppy Emulator](https://hxc2001.com/floppy_drive_emulator/)) |
| D2 | Disk image | `.emufd`, readable and writable by the HxC software and served by its Gotek firmware's Emulator I loader | reported ([HxC Floppy Emulator](https://hxc2001.com/floppy_drive_emulator/); [HxC Gotek image loaders](https://hxc2001.com/docs/gotek-floppy-emulator-hxc-firmware/pages/emulation-from-images.html)) |
| D3 | Bank files | `.E1B` and `.E1H`, read (not written) by Awave Studio from version 12.9 | reported ([Awave Studio 12.9, KVR news](https://www.kvraudio.com/news/fmj-software-updates-awave-studio-to-v12-9-63471)) |
| D4 | Factory library | about 120 disks | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| D5 | Physical layout | one side of 35 tracks, FM, one 3,584-byte sector a track; tracks 0–1 the OS, 2–17 the lower bank, 18–33 the upper, 34 the sequencer | reported ([git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss)) |
| D6 | Bank | for each half of the keyboard: up to 57,088 bytes of 8-bit companded audio, 1, 2, 3, 4, 6 or 8 zones of equal width, one forward loop and a 3-bit filter setting a sample, and a table of sample clocks, one a key; no names or envelopes | reported ([git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss)) |
| D7 | Converter | [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) reads and writes Emulator disks as HxC `.hfe` or raw `.emufd` images | reported ([ConvertWithMoss formats](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/README-FORMATS.md#e-mu-emulator)) |
