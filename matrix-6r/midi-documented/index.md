# Oberheim Matrix-6R: documented MIDI implementation

What Oberheim documents, restated in our own words, and how the 6R's 2.13 program handles it (from a read of the
code; [sources.md](https://wiki.jamtronix.com/matrix-6r/sources/index.md#firmware-builds-read)). Nothing was tried on a unit.

## Sources

The Matrix-6 owner's manual (first edition, August 1985), MASTER EDIT MIDI page; the Revision 2.13 owner's manual
addendum (both on [polynominal](https://www.polynominal.com/oberheim-matrix-6/)); the
[Matrix-1000 owner's manual](https://medias.audiofanzine.com/files/oberheim-matrix-1000-om-2nd-edition-uk-ocr-472950.pdf),
which shares the header and refers to the Matrix-6 MIDI specification; Eli Brandt's
[summary of the 1987 Matrix-6/6R MIDI specification for 2.13](https://www.cs.cmu.edu/~eli/music/m6-sysex.html)
(reported). The specification itself was not found.

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Header | `F0 10 06 op … F7`: Oberheim, the Matrix-6 family | documented (Matrix-1000 manual) |
| N2 | Packing | patch data as two nibbles, low first; checksum the sum of the unpacked bytes masked to 7 bits | documented (Matrix-1000 manual); reported ([CMU](https://www.cs.cmu.edu/~eli/music/m6-sysex.html)) |
| N3 | Pacing | at least 20 ms between SysEx operations | reported ([CMU](https://www.cs.cmu.edu/~eli/music/m6-sysex.html)) |
| N4 | Gate | MASTER 04 SYSTEM EXCLUSIVE on; MIDI memory protect (2.13) refuses incoming data and shows PROTECTED | documented |

## Messages

### MIDI parameters (MASTER EDIT 00–11, 1.0x)

| ID | Parameter | Function | Source | Tag |
|---|---|---|---|---|
| C1 | 00 BASIC CHANNEL | 1–16, send and receive | manual | documented |
| C2 | 01 OMNI MODE | receive on all channels | manual | documented |
| C3 | 02 CONTROLLERS | levers, pedals, velocity, pressure, release velocity, patch changes on or off | manual | documented |
| C4 | 03 PATCH CHANGES | send and receive program changes | manual | documented |
| C5 | 04 SYSTEM EXCLUSIVE | on or off | manual | documented |
| C6 | 05 LOCAL CONTROL | keyboard, levers and pedals on or off (Matrix-6) | manual | documented |
| C7 | 06, 07 PEDAL 1, 2 SELECT | controller 0–121; defaults 7 and 64 | manual | documented |
| C8 | 08, 09 LEVER 2, 3 SELECT | controller 0–121; defaults 1 and 2; lever 1 is pitch bend | manual | documented |
| C9 | 10 SEND PATCH, 11 SEND ALL | the current patch, or all 100 (and splits and master data on SEND ALL) | manual; Matrix-1000 manual | documented |

### Added by 2.13

| ID | Feature | Function | Tag |
|---|---|---|---|
| R1 | 19 MIDI parameters | the MIDI page extended; MIDI settings stored with the master data | documented |
| R2 | MIDI ECHO (12) | MIDI In copied to Out with the unit's own output | documented |
| R3 | Spillover | notes beyond six voices in ROTATE or REASSIGN sent on basic channel + 2 | documented |
| R4 | Patch mapping (15–17) | a table from received program numbers to patches, and echo of the mapped number | documented |
| R5 | MIDI MONO | voice n on basic channel + n−1; keyboard mode forced to ROB | documented |
| R6 | Active sensing | can be switched off | documented |
| R7 | MIDI memory protect | incoming data refused, PROTECTED shown | documented |

### SysEx

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| B1 | `F0 10 06 01 nn <data> cs F7` | single patch nn 0–99 | [CMU](https://www.cs.cmu.edu/~eli/music/m6-sysex.html); Matrix-1000 manual | reported; documented (format) |
| B2 | `F0 10 06 02 <36 bytes> F7` | split | Matrix-1000 manual | documented |
| B3 | `F0 10 06 03 …` | master parameters (sent on SEND ALL) | Matrix-1000 manual | documented |
| B4 | `F0 10 06 04 tt nn F7` | request data: type 0 everything (all patches, splits and master data), 1 a patch, 2 a split, 3 the master data | Matrix-1000 manual | documented (the Matrix-1000's form) |
| B5 | `F0 10 06 05 F7` | select PATCH EDIT, QUICK mode: needed before parameter changes | [CMU](https://www.cs.cmu.edu/~eli/music/m6-sysex.html) | reported |
| B6 | `F0 10 06 06 pp vv F7` | parameter pp 0–99 to vv; vv cannot be negative | [CMU](https://www.cs.cmu.edu/~eli/music/m6-sysex.html) | reported |

The 134-byte patch layout is the Matrix-1000's ([file-formats.md](https://wiki.jamtronix.com/matrix-6r/file-formats/index.md)).

## Where the unit differs from the documents

Nothing was tried on a unit. Rows tagged code are from the 6R's 2.13 program; the others are reported.

| ID | Difference | Tag |
|---|---|---|
| E1 | A burst of parameter changes stops voice updates for seconds: each change that can alter a voice's update stack rebuilds it | reported ([Tauntek code notes](http://www.tauntek.com/codeinfo.txt)) |
| E2 | Parameter changes act only in PATCH EDIT QUICK mode; unison detune is not taken; DCO detune, DCO 1 by LFO 1, DCO 2 pulse width by LFO 2, VCF by envelope 1 and VCF FM by envelope 3 can only be set positive over SysEx | reported ([Stereoping addendum](https://cdn.shopify.com/s/files/1/0024/2352/1341/files/Stereoping_1016R_Manual_Addendum_Oberheim_Matrix.pdf)) |
| E3 | 2.13 or earlier sends SEND ALL faster than a Matrix-1000 takes it | documented (Matrix-1000 manual) |
| E4 | MIDI is parsed in the interrupt routine, not the main loop: the ACIA's FIRQ fills a receive ring, and the timer IRQ drains it into the parser at 0xC501 | code |
| E5 | Channel messages: Note Off and On, controllers, program change, channel pressure and pitch bend are handled; **polyphonic key pressure is ignored** | code |
| E6 | Controllers: besides the four assignable controllers (kept at 0x3490–0x3493), the handler takes the mode messages 7A–7F | code |
| E7 | System messages: **Tune Request (F6) runs a full autotune of the six voices** (routine at 0xACD6); Active Sensing (FE) drives a watchdog; clock, Start and Stop are ignored | code |
| E8 | One flag (0x348E, receive SysEx) gates every SysEx message: when it is off, all SysEx is ignored | code |
| E9 | The opcode must be 00–07; anything higher is dropped, so the Matrix-1000's bank-select and store opcodes (0A, 0B and up) do nothing on the 6R. Opcode 00 does nothing; 07 is not a command (see [U4](https://wiki.jamtronix.com/matrix-6r/midi-undocumented/index.md#U4)) | code |
| E10 | The packing is as documented: two nibbles a byte, low nibble first; the checksum is the sum of the bytes, masked to 7 bits | code |
| E11 | Opcodes 01 (patch, 0–99, 134 bytes) and 02 (split, 0–49, 18 bytes) are refused while the memory-protect switch is on, and the display shows MEMORY PROTECTED; the switch is read on the VIA (bit 1 of 0x1801). No other protect test was found in their handlers | code |
| E12 | **Opcode 03 (master data) is not gated by the memory-protect switch**, only by the SysEx flag: its two forms, 13 and 118 bytes, are written to 0x347F. That address is in RAM0, which the switch never cuts, so the hardware agrees | code |
| E13 | Opcode 04 takes the four request types the Matrix-1000 manual documents ([B4](#B4)): 0 sends everything, all patches, splits and master data, with no key pressed; 1 n patch n, 2 n split n, 3 the master data. It is the only opcode that answers | code |
| E14 | Opcode 05 has no data and changes the operating mode once (a one-shot flag at 0x3B24); its role as the QUICK-mode switch is the reported one ([B5](#B5), [CMU](https://www.cs.cmu.edu/~eli/music/m6-sysex.html)) | code (gate); inferred (function) |
| E15 | Opcode 06 is taken only when two operating-mode bytes (0x39F1 and 0x39F2) are both 1; its two data bytes go to the current mode's input handler through a pointer at 0x3AD1, as a panel entry would, and nothing is written to the battery memory | code (gate); inferred (function) |

Opcodes 01 and 02 test only the rear switch's bit; whether 2.13's MIDI memory protect setting ([R7](#R7)) feeds that
bit was not traced.
