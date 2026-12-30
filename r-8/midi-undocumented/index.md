# Roland R-8, R-8M and R-8 MkII: undocumented MIDI

## Summary

One undocumented behaviour, read from the R-8 2.02 code and untried on a unit: **the R-8 answers a data request
(RQ1) with the contents of its memory**. Roland prints the RQ1 format for the R-8 (model `28`, four-byte address and
size) but lists only the bulk dump and Sound Edit's ENTER as the times it sends, so a computer reading the R-8's
memory on request is not documented. No other undocumented message was found: no Identity Reply, no screen read and
no key press by MIDI. Roland's implementations are unusually full (address maps down to single parameters), so most
of what a librarian needs is documented in [midi-documented.md](https://wiki.jamtronix.com/r-8/midi-documented/index.md). The R-8M's and MkII's code was
not read for SysEx.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | `F0 41 dev 28 11 a1 a2 a3 a4 s1 s2 s3 s4 sum F7` (R-8) | **Answered with DT1 messages holding the memory at that address.** The parser (`C217`) marks the message as a request at `C27A`; once the checksum passes, `C329` calls `93B0`, which checks the address at `9361` and sends through the same DT1 senders as the bulk dump (`9114` for the parameter areas, `9A8F` for songs, `9BF1` or `9C00` for patterns, each called between `9458` and `945F`). The parameter areas (first address byte `00`, second below `09`) answer with as many bytes as the size asks for, and a size of 0 gets nothing; songs (`01 …`) only for size `01 00 00 00`; patterns (`02 …`, `03 …`) only for one pattern, `00 02 00 00`, or all, `01 48 00 00`. Whether the EXCLSV switch or a running sequencer stops an answer is not traced | code; format documented |
| U2 | `F0 41 dev 5E 11 …` (MkII) | the same RQ1 format is printed for the MkII, with the same list of times it sends; whether it answers is not known (its code was not read) | documented (format); behaviour unknown |
| U3 | R-8 performance-parameter and ROM-card areas | `00 03 00 00` is marked as ignored on receive; `00 02 00 00` holds card data read by LOAD ROM. What a write to the card area does is not stated | documented |
| U4 | Identity request `F0 7E 7F 06 01 F7` | not in the implementations, and the R-8's parser takes only Roland's `41` after `F0`, so no answer is expected | code (R-8); inferred (R-8M, MkII) |

## How it was found

From Roland's owner's manuals and the R-8 MkII service notes ([ManualsLib](https://www.manualslib.com/manual/4053635/Roland-R-8-Mkii.html)),
with the hardware from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_r8.cpp). The R-8 2.02
program was then read off line with a 78K/II disassembler built from MAME's `upd78k2` decoder
([quick start](https://wiki.jamtronix.com/r-8/boot-and-firmware/index.md#ghidra-quick-start)): from the MIDI receive interrupt (vector `22` to `A9BE`,
which fills a ring buffer) to the SysEx parser that the main loop runs on it (`C217`), and from there to the RQ1
answer. Every address here was checked against the image's bytes. Nothing was sent to a unit.

## Practical notes

| ID | Note |
|---|---|
| N1 | A first try that writes nothing: with EXCLSV on and the sequencer stopped, `F0 41 00 28 11 00 00 00 00 00 00 00 0A 76 F7` asks an R-8 on basic channel 1 for instrument 1's ten sound-parameter bytes. Never send command `12` to try it out ([X2](https://wiki.jamtronix.com/r-8/midi-documented/index.md#X2)) |
| N2 | The device ID is the basic channel minus 1; the parser compares it with the stored value and ignores a message for another ID (code) |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether an R-8 answers RQ1 on a unit as its code says, and whether the EXCLSV switch or a running sequencer stops the answer |
| Q2 | The block grammar of each DT1 sender (how many messages, and how big, an answer is split into) |
| Q3 | Whether the R-8 MkII answers RQ1, and whether the R-8M's parser works the same way |
| Q4 | What BULK LOAD's HANDSHAKE choice sends and expects |
| Q5 | Whether the test mode, or anything else, can be reached by SysEx; nothing in the R-8's parser leads to it |
| Q6 | What changed between R-8 program versions besides the fixes reported for 2.02 |
