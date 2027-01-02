# Roland Juno-60: boot and firmware

## Firmware images

Both programs are in the mask ROMs of two NEC µPD8049C microcontrollers; there is no EPROM and no loader (documented:
service notes, parts list; inferred: mask parts). Roland issued no image. Nothing was read for this folder.

| ID | Part | Where it lives | Versions | Dump known | Tag |
|---|---|---|---|---|---|
| V1 | Key assigner program, 2 KB | IC56 on the CPU board, inside a µPD8049C | `-238`, then `-380`; fitting a `-380` in place of a `-238` needs a changed reset circuit. The same program runs the Juno-6, which it tells from the Juno-60 by a port pin read at reset | **yes for `-238`**: the image MAME's juno6 set names, `upd8049c-238.ic56`, 2,048 bytes, CRC32 `18fa7cc5`, also in a public firmware collection labelled Juno-6 and read here ([sources.md](https://wiki.jamtronix.com/juno-60/sources/index.md#firmware-builds-read)), SHA-1 `eebda5bbe6c3153a5549de1853e69da403811df3`; none found for `-380` | documented (parts, change); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/juno6.cpp): the set) |
| V2 | Panel program, 2 KB | IC14 on panel board B, inside a µPD8049C-028 | one part number known | none found | documented (part); reported (IC14: [Miditec MK-60 instructions](https://archive.org/details/Miditec_MK-60_Roland_Juno-60_MIDI_Retrofit_1989)) |
| V3 | Test data | the panel program's banks 8 and 9: panel settings used for the adjustments | in V2 | with V2 | documented |

Whether a µPD8049C's mask ROM can be read out depends on the part: an 8049 can be read in its verify mode with EA held
high, which is how such images are usually made (inferred).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | At reset the assigner sends a fixed bit pattern into its key-scan decoder and reads the answer on port 1: three bits give the voice count (six) and bit 7 the model (low on the Juno-60) | documented (service notes) |
| B2 | The panel CPU's main loop takes 7.2 ms: switch scan, then the display on the same port, pot reading and sample-and-hold refresh | documented (service notes) |
| B3 | The unit starts in play with the last patch; the service notes give no sign-on display | inferred |

### Power-on keys

All rows: documented (service notes, Adjustment section and RAM memory test), unless a row says otherwise.

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **KEY TRANSPOSE** held at power-on and for 2 s more | assigner test mode: the ARPEGGIO MODE switch picks one of three key-assign modes, UP unison (all six voices on one key), UP & DOWN rotary, DOWN non-rotary (lowest free channel first); used to tune the voices. Power off, wait 3 s, to leave | no | documented |
| K2 | a **bare plug in PATCH SHIFT** | panel test mode: the display shows `11`, and banks 8 and 9 hold the adjustment settings (bank 8: hold BANK 5, press 3); in this mode the sound does not follow the knobs once a patch is chosen | no | documented |
| K3 | bare plug in PATCH SHIFT, then **CHORUS OFF + CHORUS II** held at power-on | RAM test: each RAM cell written and read back from the lowest address; a failing address is shown in hex on the display and the test stops there; at the end every patch is filled with a plain test sound and the display shows manual mode | **all 56 patches** | documented |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Roland: a chip swap. A failing `-238` assigner is replaced by a `-380`, with the reset circuit changed as the service notes' circuit diagram shows | documented (service notes) |
| U2 | [Tubbutec Juno-66](https://tubbutec.de/juno-66/): the original CPU on the CPU board is desoldered and a socket fitted; the Juno-66 goes in the socket, MIDI sockets on the back (on the Juno-60 a new panel in the DCB opening, without drilling). The original chip can go back in the socket, which brings back the DCB. Its firmware is updated over MIDI with Tubbutec's updater | reported ([Tubbutec](https://tubbutec.de/juno-66/), [installation manual](https://tubbutec.de/files/Juno-66-Installation-Manual.pdf)) |
| U3 | No Roland loader, no update over the DCB or tape: the tape interface carries patch data only | documented (owner's manual, service notes) |

Listed on neither [altstrument](https://altstrument.org/) (no Juno-60 page) nor the
[awesome list](https://github.com/Lapin/awesome-music-gear-firmware) (no Juno-60 entry), both checked 31 Dec 2026.

## Ghidra quick start

For your own session on your own copy of the image; we publish no image. The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/juno-60/ghidra-labels.csv) (11 addresses), loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the `-238` assigner, 2,048 bytes ([R1](https://wiki.jamtronix.com/juno-60/sources/index.md#R1)) | code |
| J2 | Language | Ghidra's built-in `8048:LE:16:default`, raw binary | code |
| J3 | Memory blocks | the image at CODE `0x0000`; no other block needed for these labels | code |
| J4 | Entry points | reset `0x0000`, on to `0x00A0`; external interrupt `0x0003`; timer `0x0007` | code |
| J5 | Where to start | the DCB side: set-up `0x0600`, the 8251 `0x0607`, the receive check `0x0048`, sending `0x071F`, `0x074A`, `0x0756` | code |
| J6 | Traps | the external bus carries several chips at the same addresses, told apart by port 2, so a bus access alone doesn't say which chip it reaches ([A3](https://wiki.jamtronix.com/juno-60/hardware/index.md#A3)); `0x02DC`–`0x0403` is a table, not code | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Is the panel CPU's `-028` program dumped anywhere, and is there more than one version? |
| Q2 | What differs between the `-238` and `-380` assigners? |
| Q3 | Do the test modes of [K1](#K1) and [K2](#K2) hold anything the service notes don't list (more assign modes, more test banks)? |
| Q4 | Is the Juno-6 / Juno-60 model bit ([B1](#B1)) the only switch, or does the program change other behaviour by model? |
