# Yamaha QY70: documented MIDI implementation

What Yamaha documents, restated in our own words. The QY70 is two MIDI devices at once: an XG multi-timbral tone
generator, and its own 16-track sequencer, each with its own SysEx model ID. The last section notes where the
Ver 1.10 code adds to, or appears to depart from, the documents. **None of it has been confirmed on a unit**, and the facts below
are paraphrased from the maker's documents, not quoted.

## Sources

| ID | Document | Used for |
|---|---|---|
| D1 | QY70 List Book (1997), "MIDI Data Format" and the two MIDI implementation charts dated 24 Apr 1997 | the tone-generator and sequencer SysEx, the identity reply, the channel and system-message surface |
| D2 | QY70 Owner's Manual (1997) | the ports, the TO HOST / HOST SELECT scheme |
| D3 | QY Data Filer owner's manual (1997) | the bulk save/send librarian over TO HOST or MIDI |
| D4 | Yamaha XG Format Specifications, ver. 1.26 (1996) | the XG parameter model on model ID `4C` |

Details and links in [sources.md](https://wiki.jamtronix.com/qy70/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | Ports | 5-pin DIN MIDI IN and OUT (no THRU jack), and an 8-pin mini-DIN **TO HOST** serial port to a PC or Mac | documented |
| C2 | HOST SELECT | a four-way switch, **Mac / PC-1 / PC-2 / MIDI**, chooses whether the computer link or the DIN jacks carry MIDI, and the serial rate | documented |
| C3 | Baud | the DIN MIDI runs at the standard 31250 baud | documented; code |
| C4 | Yamaha SysEx ID | manufacturer byte `43`; a device-number nibble follows | documented |
| C5 | Model IDs | `4C` = XG tone generator; `5F` = the QY70's native sequencer | documented |

## Messages

### Channel and system messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| M1 | Note, velocity, program change, control change | the XG tone generator responds as a 16-part multi-timbral source, 32-note polyphony | D1, D4 | documented |
| M2 | Clock, Start, Stop, Continue, Song Position Pointer | the sequencer's transport and sync surface (as laid out in the two implementation charts) | D1 | documented |

### XG tone generator (model `4C`)

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| X1 | `F0 43 1n 4C <addr hi mid lo> <data> F7` | XG **parameter change**: set one XG parameter by its three-byte address | D1, D4 | documented |
| X2 | `F0 43 0n 4C <count> <addr> <data> <checksum> F7` | XG **bulk dump**: a block of XG parameter memory | D1, D4 | documented |
| X3 | `F0 43 2n 4C <addr> F7` | XG **dump request** | D1, D4 | documented |
| X4 | `F0 43 3n 4C <addr> F7` | XG **parameter request** | D1, D4 | documented |

`n` is the device-number nibble. The `4C` model and its address map are the standard XG set shared with Yamaha's
other XG instruments of the period.

### Native sequencer (model `5F`)

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| Q1 | `F0 43 <device> 5F <addr…> <data…> F7` | the QY70's own **song / pattern / phrase** data: parameter change and bulk dump in **147-byte SEQ blocks**, the format the QY Data Filer backs up and restores. Third byte: `0n` bulk dump, `1n` parameter change, `2n` dump request, `3n` parameter request | D1, D3 | documented |

The List Book gives the `5F` address table and the SEQ block layout; this is the format a librarian uses to save
and reload a unit's user memory.

The parameter changes on `5F` (three address bytes, one data byte `dd`, no checksum):

| ID | Message | Function | Tag |
|---|---|---|---|
| Q2 | `F0 43 10 5F 00 00 00 dd F7` | bulk mode on / off (also requestable) | documented |
| Q3 | `F0 43 10 5F 08 00 00 dd F7` | clear song (received only) | documented |
| Q4 | `F0 43 10 5F 08 01 00 dd F7` | clear pattern (received only) | documented |

### Universal messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | Identity Reply `F0 7E 7F 06 02 43 00 41 02 55 00 00 00 01 F7` | the QY70's answer to a Universal Device Inquiry: Yamaha manufacturer `43`, followed by the device-family and member bytes | documented |
| U2 | `F0 43 7E 00 ss 7F F7` (`7F` = on), **Section Control**: `ss` = `08` INTRO, `09` MAIN A, `0A` MAIN B, `0B` FILL AB, `0C` FILL BA, `0D` ENDING, `0E` BLANK (song mode only) | changes section like the white keys; it can't press any other key. The byte after `ss` is on / off | documented; code |

## Where the unit differs from the documents

Nothing has been measured on a unit. From the Ver 1.10 code and from [ryanmgilmore/schwung-qy70-editor](https://github.com/ryanmgilmore/schwung-qy70-editor):

| ID | Item | Finding | Tag |
|---|---|---|---|
| W1 | XG requests | The unit is reported not to answer XG requests. The code answers them only when `XG PARM OUT` is on, and a factory reset turns it off | reported ([ryanmgilmore/schwung-qy70-editor](https://github.com/ryanmgilmore/schwung-qy70-editor)); code |
| W2 | Extra SysEx | Besides the documented messages the dispatch has two undocumented ones, the **test-mode entry** and the gated **screen dump**, and one undocumented sequencer command that clears all user memory: see [midi-undocumented.md](https://wiki.jamtronix.com/qy70/midi-undocumented/index.md) | code |
| W3 | TO HOST rate | The serial rate on the computer link is set from the HOST SELECT switch position; the code selects one of two baud-rate divisors accordingly | code |
