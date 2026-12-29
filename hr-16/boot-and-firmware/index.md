# Alesis HR-16 and HR-16B: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Program EPROM U11, 32 KB | main board | see the history below; [MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp) names builds 1.06, 1.07, 1.09 and 2.00 for the HR-16 and 2.00 for the HR-16B | documented ([service manual](https://www.manualsdir.com/manuals/46570/alesis-hr-16.html?page=9)); builds reported |
| V2 | Sample mask ROMs | main board | one set per model | documented; part numbers in [hardware.md](https://wiki.jamtronix.com/hr-16/hardware/index.md#chips) |

No image is linked here; Alesis never published one.

### Software history

From the service manual's software history ([pages 1](https://www.manualsdir.com/manuals/46570/alesis-hr-16.html?page=26), [2](https://www.manualsdir.com/manuals/46570/alesis-hr-16.html?page=27), [3](https://www.manualsdir.com/manuals/46570/alesis-hr-16.html?page=28)); all documented.

All rows: documented (the service manual's software history), unless a row says otherwise.

| ID | Version | Date | Models | Changes |
|---|---|---|---|---|
| H1 | 1.01 | 1 Nov 1987 | HR-16 | first production |
| H2 | 1.02 | 1 Dec 1987 | HR-16 | steady tape sync pulse width with more than four drums on a beat; an extra byte before the MIDI test for 8051 UARTs |
| H3 | 1.03 | 14 Dec 1987 | HR-16 | song position fix after a tempo in the first song step; the test display reads HR-16 instead of MMT-8 |
| H4 | 1.04 | 16 Dec 1987 | HR-16 | cassette output fix |
| H5 | 1.05 | 30 Dec 1987 | HR-16 | cassette load fixes (pattern 99, voice settings) |
| H6 | 1.06 | 4 Jan 1988 | HR-16 | cassette load erased pattern 99 |
| H7 | 1.07 | 15 Jun 1988 | HR-16 | program change picks the next pattern while playing; song select in song mode when stopped; the DAC test reached with PATT + VOICE when stopped; display timing for production |
| H8 | 1.08 | — | — | not released |
| H9 | 1.09 | 25 Aug 1988 | HR-16 | song position after tempo-change steps; spot erase in record with quantize off; finer shuffle steps |
| H10 | 2.00 | 1989, day not given | HR-16, HR-16B | many fixes and features, not listed |
| H11 | 2.01 | 1990, day not given | HR-16B | JAM BLOCK renamed BLOCK |
| H12 | 2.02 | 3 Jul 1990 | both | swing in single step at 1/16; a copyright notice at power-on |
| H13 | 2.03 | 10 Mar 1992 | both | silence at the start of a pattern shortened from the top; SysEx loads garbled by real-time bytes; developers' names removed |

The version can be read from a dump: five ASCII bytes at offset `0E7`, the first a space (HR-16) or `B` (HR-16B), then
the number, such as `2.00` (documented: [service manual](https://www.manualsdir.com/manuals/46570/alesis-hr-16.html?page=30)).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | a reset circuit compares the raw +10 V with the regulated +5 V and holds the 8031 in reset until the supply is steady, and again at power-off so the SRAM is not corrupted | documented ([service manual](https://www.manualsdir.com/manuals/46570/alesis-hr-16.html?page=9)) |
| B2 | from 2.02 a copyright notice shows at power-on | documented |

### Power-on keys

From the service manual's hidden-key list ([page](https://www.manualsdir.com/manuals/46570/alesis-hr-16.html?page=14)); all documented.

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **QUANT + MIDI/UTIL** held at power-on | self test: ROM, RAM, MIDI loop-back, tape loop-back, LEDs, then the DAC adjust. Needs a MIDI cable Out to In and a 1/8" cable tape out to tape in | yes: all user memory | documented |
| K2 | **ERASE + DELETE + RECORD** held at power-on | clears memory and reinitialises | yes | documented |
| K3 | **PATT + VOICE**, held, when stopped (1.07 on) | DAC adjust: a tom plays quietly once a second while R90 is trimmed for least noise; STOP leaves | no | documented |

The self test does not test the address bus; Alesis suggests filling memory by copying patterns for that (documented).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Change the EPROM U11 for one with the new version; there is no loader | inferred from the service manual (program in EPROM, no update procedure) |
| U2 | Save the memory to tape or SysEx first: an update by chip keeps the battery SRAM, but a reinitialise (K2) or self test (K1) clears it | inferred; K1, K2 documented |
| U3 | Hardware updates in the service manual: a new SRAM supply circuit (needed with a 58257 SRAM) and metal zener diodes in place of glass ones on revision A and CA boards | documented ([service manual](https://www.manualsdir.com/manuals/46570/alesis-hr-16.html?page=15)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | What 2.00 added; the history says only "many" |
| Q2 | Whether versions before 2.03 show the developers' names anywhere, and how |
| Q3 | Whether the self test has more steps than the six listed, or a way to skip the memory erase |
