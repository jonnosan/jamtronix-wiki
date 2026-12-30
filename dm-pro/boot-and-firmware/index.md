# Alesis DM Pro: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Main and trigger programs | two socketed EPROMs: main 27C4002 (marked 9-61-0007), trigger 27C512 (9-61-0008) | main 1.00 and trigger 1.00 (the manual's example); 1.02 named by Alesis; **2.00** of 27 Dec 1999 on both chips | documented (1.00, 1.02); reported (parts, markings, date); code (2.00) |

Alesis published no image or update file.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | KIT, then both sides of CURSOR held, shows the main and trigger versions until released | documented |
| B2 | unsaved edits often survive a power cycle | documented |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **< CURSOR >** (both sides) held at power-on, released after a few seconds | re-initialise | edit buffers only; the user bank and trigger setups stay | documented |
| K2 | **CURSOR** held while powering up, then **STORE** | the factory trigger test procedure: the unit offers to load the user bank and then the trigger setups from the factory set, before the trigger and audio checks | the user bank and trigger setups, if accepted | documented ([Alesis's trigger test procedure for software 2.00](https://www.manualslib.com/manual/2787947/Alesis-Dm-Pro.html?page=8), rev D, 28 Dec 1999) |

Not at power-on: the Store functions restore the user bank, single kits or the trigger setups from the factory set
(documented).

### Test menu

In the 2.00 main image; how it is opened was not found: Alesis's trigger test procedure ([K2](#K2)) does not use it.

All rows: code (the item names in the image).

| ID | Item | ID | Item |
|---|---|---|---|
| T0 | 0:TEST EPROM | T5 | 5:TEST SWITCHES |
| T1 | 1:TEST SRAM | T6 | 6:TEST Encdr/LED |
| T2 | 2:TEST MIDI I/O | T7 | 7:TEST Display |
| T3 | 3:TEST FX DRAM | T8 | 8:TEST AUDIO (Press STORE) |
| T4 | 4:TEST SOUND ROM | | |

Its result screens include EPROM CHECKSUM, PROCESSOR SRAM, EFFECTS DRAM, MIDI IN/OUT, SOUND ROM TEST, SWITCH TEST
and AUDIO TEST (code).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | no update path is documented: no file, no loader message, no card update | documented (none named); inferred (a chip change) |
| U2 | the card protocol (`11`, `12`, `13`) writes and reads card memory, which holds samples, banks and sequences, not code | documented |
| U3 | back up first: SysEx `0C` returns the whole user memory | documented |

## Open questions

| ID | Question |
|---|---|
| Q1 | The main and trigger processors; how the test menu is opened |
| Q2 | What changed in 1.02 and 2.00 |
| Q3 | Whether the unit can boot or update from a card, as some Alesis units of its time could not |
