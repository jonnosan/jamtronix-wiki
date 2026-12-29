# MIDItemp MP-44 MIDI Player

| ID | Item | Value |
|---|---|---|
| I1 | Maker | MIDItemp, a German maker (reported: [Sound On Sound, MP88W review](https://www.soundonsound.com/reviews/miditemp-mp88w)) |
| I2 | Model(s) covered | MP-44: a 1U rack unit that plays and records Standard MIDI Files from a double-density floppy, with a 4-in, 4-out MIDI matrix and real-time MIDI processor (reported: [Music Technology, December 1990](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)). The later MP-22 and MP-88 W and CD models are a different, flash-based series and are not covered |
| I3 | Firmware studied | 1.09, the floppy-drive version, read 29 Dec 2026 ([sources.md](https://wiki.jamtronix.com/mp-44/sources/index.md#firmware-builds-read)): its start, MIDI engine and SysEx path. No maker's document for the MP-44 was found, so everything else is from a review and owners' reports |
| I4 | Units examined | none |
| I5 | Findings as of | 29 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | by late 1990: reviewed in the December 1990 Music Technology at £899 (reported: [Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)); launch date not found |
| I8 | Latest official firmware | 1.09, which MIDItemp told the reviewer improved the manual and the firmware over 1.04 (reported: [Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)); later versions not found |
| I9 | Program storage | A socketed EPROM (reported: [VOGONS forum](https://www.vogons.org/viewtopic.php?p=790152), read through a search summary); a 27C256, 32 KB, by the v1.09 image's label (inferred); the image is 32 KB, at the top of a 6502's address space (code) |
| I10 | Update path | A new EPROM (reported: [VOGONS forum](https://www.vogons.org/viewtopic.php?p=790152)); .MPF function files load extra functions from floppy, but no OS update from disk is reported ([boot-and-firmware.md](https://wiki.jamtronix.com/mp-44/boot-and-firmware/index.md#U2)) |
| I11 | Tools to start with | Ghidra's built-in `6502:LE:16:default` on the image at `0x8000` (code); our labels file is in the [Ghidra quick start](https://wiki.jamtronix.com/mp-44/boot-and-firmware/index.md#ghidra-quick-start); any FAT12 tool reads its floppies (inferred from the Atari ST and PC formats) |
| I12 | Hazards | Function files from disk run code the unit loads (inferred); the review copy had no format function, which comes in an .MPF file (reported: [Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)); the unit runs hot, so leave 1U free above and below (reported: the same review) |
| I13 | How a custom build gets in | A burned EPROM in the socket, undone by refitting the old one (inferred); an .MPF file is a second way in if it holds code (inferred); no custom firmware is known, see [hardware.md](https://wiki.jamtronix.com/mp-44/hardware/index.md#logical-modified-firmware) |

Rows I9 to I13 are the device's firmware starter: the wiki shows each one's first clause, up to the first `;`, in a box
at the top of the device page.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | none found from the maker; the messages a 1990 review describes | [midi-documented.md](https://wiki.jamtronix.com/mp-44/midi-documented/index.md) |
| S2 | Undocumented MIDI | none: SysEx is passed on and recorded, not answered; no SysEx of its own in 1.09 | [midi-undocumented.md](https://wiki.jamtronix.com/mp-44/midi-undocumented/index.md) |
| S3 | Hardware and memory map | panel and sockets from the review; a 6502 CPU and the address map from the code | [hardware.md](https://wiki.jamtronix.com/mp-44/hardware/index.md) |
| S4 | Boot and firmware update | EPROM in a socket; three versions named; the start from the code; Ghidra quick start | [boot-and-firmware.md](https://wiki.jamtronix.com/mp-44/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | SMF format 1 on FAT floppies; the unit's own file types named | [file-formats.md](https://wiki.jamtronix.com/mp-44/file-formats/index.md) |
| S6 | Menu map | modes and the numbered functions the review names; no remote key press is known | [menu-map.md](https://wiki.jamtronix.com/mp-44/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | A rack SMF player and recorder: songs in two banks of 128 (P and S), each bank chosen by program change on its own channel, and song select; 64 tracks over 4 outputs at 384 ppqn | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| F2 | Each matrix program can send up to 250 bytes of any MIDI data per output when it is called, and set volume and program per channel and output | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| F3 | Jobs: macros of stop, matrix, song, footswitch, start and wait-for-stop, saved as .MPJ files and called over MIDI | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| F4 | Extra functions, formatting among them, are loaded from disk as .MPF files through function 88 | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| F5 | The firmware is a socketed EPROM; units on 0.92 and on 1.x versions are reported | reported ([VOGONS forum](https://www.vogons.org/viewtopic.php?p=790152), through a search summary) |
| F7 | **A 6502 runs it**: the 1.09 image fills `0x8000`–`0xFFFF` and starts at `0x80A3`; the NMI and IRQ vectors point into RAM, where the program puts its handlers at start-up | code |
| F8 | **SysEx is passed through, not answered**: the MIDI engine handles each input port with its own running status, routes, filters, splits and transposes, and buffers SysEx as data to pass on or record; 1.09 has no SysEx of its own, no dump of its memory and no remote panel. Its REMOTE page makes one input a remote-control port for ordinary messages | code |
| F9 | Later 4.41 images exist for the MP-44 W, MP-88, MP-22 and the CD, P-W and WII models, 128 KB each; very probably 27C010 EPROM images for that line, not for this floppy MP-44; how they were installed is not known | reported (the files and MIDItemp's key to their names); inferred (what they are) |
| F6 | Version 1.04 did not handle SysEx split into packets, by the reviewer's test; MIDItemp said it did | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |

## Sources

[sources.md](https://wiki.jamtronix.com/mp-44/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
