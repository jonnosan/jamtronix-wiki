# Alesis DM Pro: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Main and trigger programs | two socketed EPROMs: main 27C4002 (marked 9-61-0007), trigger 27C512 (9-61-0008) | main 1.00 and trigger 1.00 (the manual's example); 1.02 named by Alesis; **2.00** of 27 Dec 1999 on both chips | documented (1.00, 1.02); reported (parts, markings, date); code (2.00) |

Alesis published no image or update file.

## Interesting strings

From the 2.00 main image ([R1](https://wiki.jamtronix.com/dm-pro/sources/index.md#R1)); curated, not every string. Addresses are offsets in the main image
with each 16-bit word's bytes swapped, as elsewhere on this page. Most labels are fixed-width fields packed end to
end (6, 7, 10, 14 or 16 characters); the lists below split them.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x779D | errors | INVALID INTERUPT, INVALID INSTRCTN, DIVIDE-0 ERROR, TRAP/V INSTRCTN, ADDRESS ERROR | processor fault screens, shown if the code traps (inferred) |
| W2 | 0x859E | voices | AcKick ElKick AcSnar ElSnar Tom Hi Hat Cymbal AcPrc1 AcPrc2 ElPerc SndEfx Reverb Chrmtc … CART 1 … CRT D6 | the sound groups, then card groups; the gaps are filled GRP 13 … GRP 63 |
| W3 | 0xF001 | parameters | Linear Exp 1 … Exp 5 Log 1 Log 2 Offst1 Offst2 JCurv1 JCurv2 Invert Max Fixed | velocity curve names (inferred) |
| W4 | 0xF0CF, 0xF0F0 | parameters | Int48kHz Int44.1k Ext48kHz Ext44.1k; MIDI, MAC 1MHz, PC 38.4Kbd, PC31.25Kbd | a sample clock choice and a MIDI or computer port speed; neither is described on this site (inferred) |
| W5 | 0xF1F9 | algorithms | 1 REVERB, 2 REVRBS, LEZLIE+REVERB, 1 REVERB + EQ, OVERDRIVE+LZLY, CONFIG 5 … CONFIG 8 | the effect configurations; 5 to 8 look like unused slots (inferred) |
| W6 | 0xF419 | algorithms | PLATE 1 PLATE 2 ROOM HALL LARGE GATE REVERSE SPARE 1 SPARE 2 | the reverb types, two of them spare |
| W7 | 0xAD23 | errors | NO CARD IN SLOT!, CARD BANK IS ROMONLY. CANT STR, CARD IS FLASH MEM. CANT STR., NOT DM BANK. | card messages: no card, a read-only card, a card of another format |
| W8 | 0x95FB, 0x979B, 0x16F84 | status | Play Autodemo 1 <STORE>, PLAYING DEMO....<KIT>=STOP, LOADING DEMO... | a built-in demo player; entry not found (inferred) |
| W9 | 0x12ECE | menu | Load USER from Factory? (STR), Load TRIGS from Factory? (STR) | the Store functions that restore the factory set ([menu-map T4](https://wiki.jamtronix.com/dm-pro/menu-map/index.md#T4), [K2](#K2)) |
| W10 | 0x161F3 | test mode | 0:TEST EPROM … 8:TEST AUDIO (Press STORE) | the test menu's items, 16 characters each ([T0](#T0)) |
| W11 | 0x16A91 | test mode | EPROM CHECKSUM, PROCESSOR SRAM, EFFECTS DRAM..., MIDI IN/OUT, SOUND ROM TEST, SWITCH TEST, AUDIO TEST | the test menu's result screens |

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

In the 2.00 main image; how it is opened was not found: Alesis's trigger test procedure ([K2](#K2)) does not use it. The main program reads none of its processor's port registers, so the keys likely reach it through an external latch or the trigger processor (inferred).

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
| Q1 | The trigger processor; how the test menu is opened |
| Q2 | What changed in 1.02 and 2.00 |
| Q3 | Whether the unit can boot or update from a card, as some Alesis units of its time could not |
