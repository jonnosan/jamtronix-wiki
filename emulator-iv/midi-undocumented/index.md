# E-mu Emulator IV and e64: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for this device describes.

## Summary

Nothing found for the operating systems before EOS 4. The one known undocumented surface of the EIV family is E-mu's remote
front panel: an E-mu document of 1996 described remote control of the Emulator IV series over MIDI and SMDI, but was never
published, and the protocol was worked out again by others on EOS 4 units. Its full command set, read from EOS 4.62, is in
[e6400/midi-undocumented.md](https://wiki.jamtronix.com/e6400/midi-undocumented/index.md).

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | `F0 18 7F dd …` (E-mu product `7F`) | remote front panel on EOS 4: press keys, turn the wheel, read the screen and LEDs. E-mu's 1996 document, *SMDIPepTalk*, names the Emulator IV series and SMDI as well as MIDI | reported ([lentferj/eosed](https://github.com/lentferj/eosed), [midimachines, 2016](https://midimachines.wordpress.com/2016/04/30/arduino-midi-and-sampler-ultra-series/)); on EOS 4.62 read from the code and tried on a unit in [e6400](https://wiki.jamtronix.com/e6400/midi-undocumented/index.md) |
| U2 | Front panel over SCSI | E-mu made front-panel emulation software for the Emulator III, used from a Macintosh on the SCSI bus; the EIV's Mac-on-SCSI setting is there for such software | reported ([Sound On Sound, April 1995](https://web.archive.org/web/20150607005839/http://www.soundonsound.com/sos/1995_articles/apr95/emuemulator4.html)) |

## How it was found

Not by reading firmware. From the manuals, E-mu's technical documents, reviews and the projects linked above.

## Open questions

| ID | Question |
|---|---|
| Q1 | Which version first answered the remote-panel messages: the 1996 date of E-mu's document suggests a 2.x or 3.x OS [inferred] |
| Q2 | Which version first had the `F0 18 21` editor SysEx of Draft #30 (EOS 3.0 is reported to add computer preset editing) |
| Q3 | Whether versions before 4 answer the identity request, and with which member code |
