# SP-12: undocumented MIDI

## Summary

OS 2.6 has a SysEx receive path: after `F0` its MIDI parser checks for E-mu's ID `18` and moves to a receive state
machine whose command set is not traced, and no SysEx sending was found (code). It also takes Song Select, which the
owner's manual 2.3 doesn't list (code). Two later additions are reported but not documented in the manuals read: MIDI
storage of sounds and sequences, used by a Mac librarian, and support for the JL Cooper MIDIdisk, a MIDI data
recorder; where 2.6 handles them is not found.

## Messages

In OS 2.6 (code; addresses for 2.6):

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | `F0 18 …` | SysEx present: the parser (`0x173E`) takes `F0`, fetches the next byte and, when it is E-mu's ID `18`, advances a receive state; the command set behind it is not traced | code |
| U2 | SysEx out | no `F0` … `F7` sending was found in the read; how 2.6 carries the MIDI transfers of X1, X2 and X5 is not found | code |
| U3 | Song Select `F3 ss` | a song number below 100 selects that song; larger numbers are ignored | code |

Reported:

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | sound and sequence dumps and loads over MIDI | the [SP-12 Librarian](http://www.watersedgesoftware.com/05Solutions/SP-12Librarian/) (Mac) saves and loads all 32 sounds (ROM sounds' settings included) and segments and songs, at full MIDI speed; it can set ROM sounds' tuning and decay beyond what the panel allows | reported ([SP-12 Librarian](http://www.watersedgesoftware.com/05Solutions/SP-12Librarian/)) |
| X2 | JL Cooper MIDIdisk | software 2.4 saves to and loads from a MIDIdisk, faster than tape or the 1541 | reported ([Electronics & Music Maker, May 1986](https://www.muzines.co.uk/articles/emulator-sp12-updates/1684)) |
| X3 | a MIDI sample dump | owners disagree: one reports MIDI sample dump on 2.4 and later, another that it needs custom handshaking and never worked for them; the messages are not published | reported ([SP-1200 owners' forum](https://www.tapatalk.com/groups/sp1200/sample-dump-for-both-sp-12-sp-1200-t289.html)) |
| X4 | upload of samples to the SP-12 | [EMXP](https://www.emxp.net/) sends samples to an SP-12 over MIDI, upload only | reported ([EMXP](https://www.emxp.net/)) |
| X5 | MIDI disk drive | the [SP-12 Turbo Tool](https://github.com/UliAtroma/sp12-tool) acts as the SP-12's MIDI disk drive, reached from the Cassette/Disk module with 3, then 1 to save sequences, 2 sounds, 3 to load sequences, 5 sounds | reported ([SP-12 Turbo Tool](https://github.com/UliAtroma/sp12-tool)) |

The SP-1200's power-on importer reads SP-12 sequences and sounds from cassette or from a MIDIdisk (documented:
[SP-1200 owner's manual](https://archive.org/details/synthmanual-emu-sp-1200-owners-manual)). A MIDIdisk records what
the SP-12 sends over MIDI, so X1, X2, X4 and X5 may share one protocol (inferred), and the E-mu ID path of U1 is where to
look for it in 2.6 (inferred).

## How it was found

From reviews, the [SP-12 Librarian](http://www.watersedgesoftware.com/05Solutions/SP-12Librarian/)'s description and the owners' forum ([SP-12 OS upgrade](https://www.tapatalk.com/groups/sp1200/sp-12-os-upgrade-t1187.html), [sample dump](https://www.tapatalk.com/groups/sp1200/sample-dump-for-both-sp-12-sp-1200-t289.html)). OS 2.6 was read off line: the MIDI receive interrupt (`0x16FD`, on SIO channel A) feeds the parser at `0x173E`, which
branches on the running status ([J5](https://wiki.jamtronix.com/sp-12/boot-and-firmware/index.md#J5)). Nothing was tried on a unit.

## Open questions

| ID | Question |
|---|---|
| Q1 | The dump protocol: its header (E-mu's ID `18`, as the U1 path suggests, or the Sample Dump Standard `7E`), and which software version added it |
| Q4 | The SysEx commands behind U1 |
| Q2 | Whether the SP-12 sends MIDI clock, start and stop |
| Q3 | What changed in 2.4 and 2.6 besides the MIDIdisk |
