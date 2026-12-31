# Strymon BigSky: boot and firmware

## Firmware images

Firmware is distributed as a SysEx file and installed over MIDI IN. Strymon issued these builds; all are still
downloadable (sizes and SHA-256 in [sources.md](https://wiki.jamtronix.com/bigsky/sources/index.md)):

| ID | Build | Date | What changed (from Strymon's release notes) | Tag |
|---|---|---|---|---|
| B1 | 1.11 | Oct 2013 | not in the release notes (the earliest file in Strymon's store) | documented (the file) |
| B2 | 1.15 | Feb 2014 | MIDI clock added; **a level test added to the test mode**; fixes to MIDI preset loading above 255, PARAM display text and the Tone and Mod CCs | documented |
| B3 | 1.19 | Jun 2014 | Reverse coefficient fix and minor fixes | documented |
| B4 | 1.23 | Feb 2015 | MultiSwitch support on EXP (TAP, BANK, PRESET modes); `MIDICL` global to turn off clock response; preset-name display fix | documented |
| B5 | 1.44 | Nov 2017 | MIDI clock per preset (`MIDI CL` moves from Globals to the preset parameters); MIDI Through gains THRU (the old ON becomes MERGE); Nixie 1.0 support; first-cycle clock count fix | documented |
| B6 | 1.49 | Mar 2019 | MultiSwitch Plus support (the current release) | documented |

Dates and changes from Strymon's [release notes](https://www.strymon.net/faq/bigsky-firmware-download-revision-release-notes/); 1.11's date is its file's. The notes call 1.15 and 1.19 no longer available, but both files are still in Strymon's file store.

### The update file at message level

Each file is a fixed recording of the boot-loader protocol (the opcodes are in
[midi-undocumented.md](https://wiki.jamtronix.com/bigsky/midi-undocumented/index.md)). For 1.49:

| ID | Messages | What | Tag |
|---|---|---|---|
| W1 | 1 × `F0 00 01 55 12 03 1B F7` | private reset of the running pedal | code (the file) |
| W2 | 1,279 × `F0 00 01 55 42 11 F7` | enable recovery, repeated so that one lands in the boot loader's window after the reset whatever the sender's timing | code (the file); inferred (why so many) |
| W3 | 1,199 × 319 bytes, plus two of 23 bytes and one of 167 bytes, `F0 00 01 55 42 0C …` | firmware packets; byte 6 is `00` or `08` | code (the file) |
| W4 | 1 × `F0 00 01 55 42 01 F7` | leave the boot loader | code (the file) |

1.11 has the same shape (2,423 messages). Each 319-byte `42 0C` packet carries a block number (contiguous: 0 to
1,198 in 1.49), constant header bytes and 296 bytes of 7-bit data, about 259 image bytes each, about 310 KB in all
for 1.49, then one more byte, probably a check (code, the files). How the 8-bit image is packed into the 7-bit bytes
is not yet solved. The image is not encrypted as a whole: a run of 116 zero bytes survives packing, which only plain
data can do (code). Its first 64 bytes, starting with the fixed bytes `62 17 2C 63`, are the same in all six
versions, so it starts with a container header, very likely Strymon's own application format rather than a bare
Analog Devices loader stream; the DSP would then boot from a first-stage loader kept in its flash (inferred).

## Boot sequence

| ID | At power-on | What happens | Tag |
|---|---|---|---|
| P1 | nothing held | the last active bank is shown | documented |
| P2 | A + C held, kept 5 s after start-up | `REINIT`: all 300 presets are replaced by the factory set (the first 100, repeated at 33B–66B and 66C–99C) | documented |
| P3 | TYPE encoder held | all Globals go back to their defaults ([Strymon FAQ](https://www.strymon.net/faq/how-to-perform-a-factory-reset-on-timeline-and-mobius/)) | documented |
| P4 | private reset (U8) then enable recovery (U14) within ~300 ms | the pedal stays in its boot loader | code |

**A test mode exists**: the 1.15 release notes say a level test was added to it. How it is entered is not documented and not known.

## Firmware update

| ID | Item | What | Tag |
|---|---|---|---|
| F1 | Route | MIDI IN (and OUT for the replies) from Strymon Update, or from any SysEx sender with no pause between messages: Strymon's own instructions name SysEx Librarian (macOS) and SendSX (Windows) | documented |
| F2 | Banks | the boot loader keeps **two firmware banks**, reports each one's state (`02` = invalid) and can activate one and deactivate the other | code |
| F3 | Checks | per packet: good / bad packet / failed; the status names include checksum errors and a checksum-good report | code (names) |
| F4 | Recovery | the updater has a "recovery" path: enter the boot loader by reset + enable recovery even when the application doesn't answer | code |
| F5 | Same file everywhere | 1.49 from the update zip, from the file store and inside Strymon Update 2.0.4.8 are byte-identical | inferred (compared 20 Dec 2026) |

## Open questions

| ID | Question |
|---|---|
| Q1 | How the 8-bit image is packed into the 7-bit data, and what each packet's last byte checks |
| Q2 | What the 14-byte bank-information reply holds (version, size, checksum?) |
| Q3 | Does a failed update fall back to the other bank by itself? |
| Q4 | The layout of the container that starts `62 17 2C 63`, and the part number of the boot flash at U4 |
| Q5 | How the test mode is entered (a power-on key, or a private command such as U9 boot option), and what its pages test |
