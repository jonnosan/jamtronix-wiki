# Emax: undocumented MIDI

## Summary

E-mu's SysEx command set, [E-mu's Emax MIDI and RS-422 specs](https://synth-diy.org/yg-archives2/raw/emax/files/32_EmaxMIDI.pdf), is restated on the [documented MIDI page](https://wiki.jamtronix.com/emax/midi-documented/index.md#sysex).
It sets and requests parameters, presets, samples and machine status; no command in it presses a key or reads the
display (inferred, from the command list). What is left here is what owners report beyond the documents.

**Not in the firmware read here**: the boot ROM ([boot ROM read](https://wiki.jamtronix.com/emax/boot-and-firmware/index.md#boot-rom-read)) only resets the 6850 and acts on no MIDI byte (code). The MIDI implementation is in the operating system on disk, which was not read, so nothing on this page comes from code.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | `F0 18 02 …` | header: E-mu's ID `18`, then `02` for the Emax, as in E-mu's document ([midi-documented.md](https://wiki.jamtronix.com/emax/midi-documented/index.md#sysex)) | reported ([synth-diy.org Emax list, 2003](https://synth-diy.org/yg-archives2/group/emax/message/1567/)) |
| U2 | `F0 18 02 1A …` | changes a voice parameter; the owner drove filter cutoff from a fader with it. The change is heard from the next note on, not on a held note | reported ([synth-diy.org Emax list, 2003](https://synth-diy.org/yg-archives2/group/emax/message/1567/)) |
| U3 | `F2` song position | reported to work, though the chart says it is not implemented ([midi-documented.md](https://wiki.jamtronix.com/emax/midi-documented/index.md#where-the-unit-differs-from-the-documents)) | reported ([Music Technology, Jan 1987](https://www.muzines.co.uk/articles/e-mu-emax-sampler/226)) |
| U5 | (boot ROM) | no MIDI or serial command at all: no SysEx, monitor or loader before the OS is in | code ([BR7](https://wiki.jamtronix.com/emax/boot-and-firmware/index.md#BR7)) |
| U4 | SysEx over RS-422 | the same SysEx is said to work over the 500 kbaud port, which Sound Designer and newer editors use | documented ([Emax service manual](https://archive.org/details/e-mu_systems_emax_service_manual_searchable)); reported ([sequencer.de](https://sequencer.de/blog/usb-rss422-adapter-for-emu-emax-emax-ii-emulator-ii/8434)) |

The owner who reported U1 and U2 said a SysEx PDF for the Emax was then on the Emulator Archive's site
(reported: [synth-diy.org Emax list, 2003](https://synth-diy.org/yg-archives2/group/emax/message/1567/)); that site's domain is now parked,
and the document is now in the Emax users' group's files ([E-mu's Emax MIDI and RS-422 specs](https://synth-diy.org/yg-archives2/raw/emax/files/32_EmaxMIDI.pdf)).

## How it was found

Desk research for the messages; the boot ROM was disassembled off line ([boot ROM read](https://wiki.jamtronix.com/emax/boot-and-firmware/index.md#boot-rom-read)) and has none. The mailing-list archive refuses scripts; the post was read through a search engine's copy, so
the bytes beyond the header and command are not given here.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether later OS versions (SE) added commands to E-mu's 1986 set |
| Q2 | What the owner's device-number byte, if any, is |
| Q3 | Whether song position works in every OS version |
