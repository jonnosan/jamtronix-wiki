# LinnDrum: undocumented MIDI

## Summary

**There is no MIDI on a stock LinnDrum** (documented); it is added by modifications. This page lists what the program does that the copy of the
owner's manual read here doesn't say; a later manual may. Only parts of the program have been read, so there may be more.

## Messages

None. Undocumented behaviour of the panel and the tape:

| ID | Do this | What happens | Tag |
|---|---|---|---|
| U1 | type a pattern's two digits and **keep the second one held** | after a countdown the program scans the keys, and if that digit is still down it adds 49 to the pattern number: a second bank of 49 | code (2.1 `0x059A`, 3.1 `0x04BF`) |
| U2 | the same while holding COPY or ERASE | a second check for the held digit, in the routine that reads a pattern number, also adds 49. Which jobs use it was not traced | code (3.1 `0x0984`) |
| U3 | load a tape saved in the 49-pattern layout | its pointers are moved and the second bank filled with empty patterns ([format](https://wiki.jamtronix.com/linndrum/file-formats/index.md#old-tapes)) | code (2.1, 3.1) |

The two layouts were described before this by [linndrumcass](https://sourceforge.net/projects/linndrumcass/), as "version 1" and "version 2", and [Wikipedia](https://en.wikipedia.org/wiki/LinnDrum) lists 98 patterns in all.

## How it was found

The memory addresses [linndrumcass](https://sourceforge.net/projects/linndrumcass/) gives for the two layouts were looked up in both programs. Both use the 98-pattern one, and following its pattern
number back led to the key scan.

## Open questions

| ID | Question |
|---|---|
| Q1 | How long the digit has to be held |
| Q2 | What the display shows for a pattern in the second bank. The program changes one display bit for them |
| Q3 | Which program version used the 49-pattern layout |
