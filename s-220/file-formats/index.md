# Roland S-220, MKS-100 and S-10: file and filesystem formats

What user data the units store and how. The program image is in [boot-and-firmware.md](https://wiki.jamtronix.com/s-220/boot-and-firmware/index.md); how a
dump travels over MIDI is in [midi-documented.md](https://wiki.jamtronix.com/s-220/midi-documented/index.md).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Sample memory | four banks of 32,768 twelve-bit words | sampling, Quick Disk, SysEx | documented |
| M2 | Battery RAM, 8 KB | parameters, MIDI functions and settings, kept through power-off | the program | documented (kept); reported (the size: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s10.cpp)) |
| M3 | 2.8-inch Quick Disk (QD-10), two sides | one bank per side: wave data, wave parameters, performance parameters, split points, structure, bank and file name; more settings on a Type I disk | LOAD, SAVE | documented |
| M4 | MIDI | everything in M1 and M2 as Roland SysEx, model `10` | see [midi-documented.md](https://wiki.jamtronix.com/s-220/midi-documented/index.md#sysex-bulk-dump-mode) | documented |

A disk has a protect tab: with it removed, saving is refused (documented). Disks from any of the three models load
on the others (documented).

## Formats

### Quick Disk types

| ID | Type | Made by | Holds | Tag |
|---|---|---|---|---|
| T1 | Type II | basic saving on the S-220 | sound data, wave and performance parameters, split points | documented |
| T2 | Type I | saving with F2 pressed before SAVE (S-220) | the same plus output levels, balance and their aftertouch control, per-structure MIDI channels, ranges and levels, the basic channel, the MIDI mode and all other MIDI functions | documented |
| T3 | Type III | an S-10 or MKS-100 | the S-10 family's subset | documented |

A bank larger than one side (a joined or four-bank structure) spans both sides or two disks, and the unit asks for
the next side (documented). Loading with F2 pressed first leaves the performance parameters and the Type I settings
as they were (documented). The disk's own sector layout and the way the controller writes it are not decoded here.

### Wave data

12-bit two's complement words, sent and presumably stored as two 7-bit bytes, top 7 bits then the low 5 bits shifted
up by 2 (documented, [X32](https://wiki.jamtronix.com/s-220/midi-documented/index.md#X32)); 64 words make a segment of 128 SysEx addresses (documented).

### Parameter records

The wave-parameter and performance records are documented field by field in two layouts: one in the normal-mode
map, a byte per field ([midi-documented.md](https://wiki.jamtronix.com/s-220/midi-documented/index.md#wave-parameter-block-00-0b-00)), and a packed one in the
bulk-dump map, 73 bytes a block and 28 for the performance record ([B1](https://wiki.jamtronix.com/s-220/midi-documented/index.md#B1), [B2](https://wiki.jamtronix.com/s-220/midi-documented/index.md#B2)).
Whether the disk uses the bulk-dump layout is not known. [ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss)
reads SysEx dumps of the family; its notes call S-220 files untested and say it does not read Quick Disk images
(reported: [its format notes](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/README-FORMATS.md)).
