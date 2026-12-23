# Roland TR-707: boot and firmware

Addresses are for MAME's dump (see [README.md](https://wiki.jamtronix.com/tr-707/index.md)). Nothing here has been tried on a unit.

## Firmware images

The OS is a plain 16 KB image in IC13, at `$8000-$BFFF` and mirrored at `$C000-$FFFF`; the code runs in the upper
copy, so the image's first byte is the reset entry `$C000` and its last 22 bytes are the vectors `$FFEA-$FFFF`.
There is no header, no version string and no checksum. (code)

Roland's service notes list three OS versions and their parts (documented, service notes p.3):

| ID | Version | Part | Notes |
|---|---|---|---|
| R1 | Ver.0 | EPROM HN4827128G-25 | can re-initialise as at power-on when the pattern scale is changed during repeated STOP and START/CONTINUE |
| R2 | Ver.1 | EPROM HN4827128G-25, or mask ROM HN613128PE95 | as master, can send a stray F8 after more than 30 STOP/CONTINUE; as slave, can miss an F8 followed by STOP within 1 ms |
| R3 | Ver.2 | mask ROM HN613128PG24, from serial 533100 | Roland recommends Ver.2 or later as the spare |

### The three builds read

| ID | Build | Tag |
|---|---|---|
| B1 | **MAME's dump** (the OS image in [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp)'s `tr707` ROM set). Not labelled. **Ver.2 or later**: it carries changes exactly where the service notes place the Ver.1 bugs, but no labelled Ver.1 or Ver.2 dump exists to compare, and the mechanism of the 30-repetition bug was not found. The file is described as a 27128 EPROM, which fits a Ver.2 EPROM upgrade of the kind [reported on the Yahoo tr-707 list](https://www.florian-anwander.de/yahoo/tr-707/1270.html) and [on MatrixSynth](https://www.matrixsynth.com/2010/07/roland-tr-707-rhythm-composer-drum.html) | inferred; not independently confirmed |
| B2 | **Ver.0**, as labelled by the owner who dumped it. Not in MAME's set; a different revision, not a bad copy of B1 | reported (the label); code (the differences below) |
| B3 | **TR-727 OS v1.0**, the image in MAME's `tr727` set | code |

All 200 functions pair one-to-one across the three. (code)

| ID | Pair | Differences | Tag |
|---|---|---|---|
| W1 | MAME's dump against **Ver.0** | 16 instruction runs in 6 functions. (1) MAME's dump adds three calls that reset the bar position when a pattern is chosen while stopped, and after a song select or a bulk transfer (`$C6B2`, `$C702`, `$E112`). (2) It ends a step on `>=` (BLT) where Ver.0 tests `=` (BNE, Ver.0 `$E8FB`): in Ver.0 a step index that overshoots (one step case advances it by a variable amount) indexes past the 8-entry step jump table (Ver.0 `$FE6A`; `$FE9D` in MAME's dump) into the bitmask data just after it, so the computed `JMP` leaves the code, and the HD6303 faults through its TRAP vector `$FFEE` = `$C000` (the reset entry) — a reboot that keeps only the pattern/song RAM. **This is the documented Ver.0 "re-initialise as at power-on"**; later builds' `>=` test cannot overshoot and so never trip it. (3) It defers a STOP that arrives during a MIDI clock tick (`$BB` bits 3-4). (4) It gives master F8 its own transmit slot (`$2FB1`) and sends FC through the priority slot. (5) It no longer echoes FE in MIDI sync. The factory demo data is byte-identical | code; only the final "runaway → undefined opcode → TRAP" hop inferred |
| W2 | MAME's dump against **TR-727 v1.0** | 6 runs in 3 places: the demo track ends (the 727 has one 75-bar demo on track I), the default receive map (727: notes 60-74), the test-mode LED-walk delay. Data: demo patterns, receive map, transmit Setting A (727: 60-74) and B, the flam-out tables. **No code tests which model it is.** The 727 v1.0 contains every change of W1 | code |
| W3 | Ver.0 filler | `$FF97-$FFE9` holds `00 00 FF FF` following address bit A1 exactly and is never referenced: a fill artefact of how it was programmed or read, not used by the firmware. The other two fill with `FF` | code |

- Leads for the Ver.1 master bug, not followed to the end: the transmit-ring writer has no full check and is not
  atomic; the stop routine's CLI re-enables interrupts inside the handlers that call it; and `$2FB0` is shared by
  the echo, FC and tape-mode F8. (code; consequences inferred)
- A TR-727 is [reported to run the 707 OS](https://www.florian-anwander.de/yahoo/tr-707/1270.html); the code agrees
  as far as checked (no model test, the same hardware addresses). (reported; not confirmed)

The handler addresses shift by small amounts between the builds: Ver.0's IRQ2, SCI, TOI and OCI handlers sit 25
bytes lower than MAME's dump's and its ICI handler 11 bytes lower; the 727's are all 6 bytes lower. (code)

## Boot sequence

The reset path (`$C000-$C114`) (code):

1. Read the LCD reset strobe twice and blank the LCD; stack at `$2FFF`.
2. Clear the on-chip RAM and `$2F50-$2FFF` (the work area; the stored data below `$2F50` is kept).
3. Set the cartridge latch to `$63FF` (A10 = A11 = 0); set up ports, timers and the serial port.
4. Run the memory check (below).
5. Select Track Play and track I; wait about 0.36 s (inferred) while the tick debounces the keys.
6. Mask interrupts and test the held keys (table below), then clear the key events, so a held key never reaches
   the main loop.
7. Render the display and enter the main loop at `$C11B`.

### Power-on key combinations

The code tests **exactly two** combinations, each with nothing else held; the first has two outcomes, depending on
the cartridge.

| ID | Hold at power-on | Effect | Documented? | Tag |
|---|---|---|---|---|
| K1 | **PATTERN CLEAR + INST SELECT**, no cartridge | the **test mode** (below) | yes (service notes p.8) | code (`$C089-$C0B3`); documented |
| K2 | **PATTERN CLEAR + INST SELECT with a cartridge inserted** (P54 low) | **`JMP $3000`: runs code from the cartridge RAM** instead of the test mode. MIDI and the tempo clock are off; the timer tick keeps scanning keys and refreshing the LEDs and LCD for it | **no** | code (`$C0AB-$C0B0`, byte-identical in all three builds) |
| K3 | **TRACK + GROUP A**, SHIFT not held | demo restore ("factory reset"): clears `$2000-$2EFF`, copies the demo from ROM, writes the validity word `$707A`. **It keeps the MIDI channel, OMNI and the receive note map** (`$2F00-$2F4F`) | the demo restore yes (owner's manual p.8); that the MIDI settings survive, no | code (`$C0B6-$C0F5`); documented |

Published versions of K3 name it "TRACK + PATTERN GROUP A"
([HKA Design install manual](https://www.hkadesign.org.uk/tr707expansion/tr707expansion-manual-rev2.pdf)) and
"TRACK WRITE + TRACK 1" ([Yahoo tr-707 list, msg 367](https://www.florian-anwander.de/yahoo/tr-707/367.html);
[Polynominal](https://www.polynominal.com/Roland-Tr707/index.html)). These are the same two keys, since GROUP A is
track I in the track modes (`$CB66`). (reported; code)

The ENTER + step 1-8 bank select of the
[HKA Design expansion](https://hkadesign.org.uk/tr707expansion.html) belongs to the microcontroller on that board,
which watches the switch matrix; the stock OS has no such combination. (reported; code)

### K2: the cartridge boot

- The branch is taken only when the cartridge-present line P54 is low; the CPU then jumps to `$3000`, the first
  byte of the cartridge window, and runs whatever the cartridge RAM holds there. (code)
- At this point the cartridge latch has A10 = A11 = 0. On the M-64C that makes the cartridge's bank line (A12) 0,
  so the **lower chip pair** is what runs at `$3000` — the boot half is fixed. What is **not** settled is which of
  the OS's two numbered banks (2 or 3) maps onto that A12 = 0 half: the host drives A10 for bank 2 and A11 for bank
  3, and how the main board folds those onto the cartridge's single A12 is not on the M-64C schematic;
  [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp) models only A10. (code; schematic; the bank↔half mapping open)
- No document mentions it. A cartridge of patterns run as code would do whatever those bytes decode to; treat the
  combination as unsafe with a data cartridge inserted. (inferred)

### K1: the test mode

Documented in the service notes (p.8-9); the code (`$EE98-$F06A`) agrees step for step:

| ID | Step | What the code does | Tag |
|---|---|---|---|
| T1 | LED walk | one LED at a time (main keys 1-16, then the scale and group LEDs; the cartridge LED red and green alternately); ENTER advances | code; documented |
| T2 | All on | every LED and all 26 LCD bytes; ENTER advances | code; documented |
| T3 | Keys and accent | clears the dot matrix, then for ever shows held keys 1-16 on the bass-drum row and 17-32 on the snare row, and the accent reading 1-16 in the digits | code; documented |
| T4 | Accent trim | uses the T3 reading (trimmers TM2, TM3) | documented (service notes p.9) |

- **No exit except power-off, no hidden further step, MIDI off** (serial interrupts disabled). It writes only the
  on-chip RAM, the stack area (already cleared) and hardware latches: **non-destructive**. (code)
- T3 clears only the dot matrix (`$E0-$F3`); the annunciators lit in T2 (LCD addresses 23-25) stay lit, where the
  service notes say the whole LCD clears (`$EF4E-$EF5C`). (code; the visible result inferred)
- The service notes' 32 numbered buttons map as: 1-16 main keys, 17 SHIFT, 18 START, 19 STOP/CONT, 20 PATTERN
  CLEAR, 21 SCALE, 22 LAST STEP, 23 INST SELECT, 24 SHUFFLE/FLAM, 25 TEMPO, 26 TRACK, 27 PATTERN, 28-31 GROUP A-D,
  32 ENTER. (code, table `$F06B`; key names reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp)))
- Ver.0 and the 727 run the same test mode; only the T1 step delay differs (707 `$7000` loops, 727 `$4000`).
  (code)

### The memory check

Run at every boot, after a cartridge bank change and after every bulk SysEx exchange (`$D916-$D984`) (code):

- It passes when `$2E00` holds `$707A`, the four track-end words never decrease, and the last is at most 998.
- On failure it rewrites the validity word, sets **MIDI channel 10, OMNI off and the factory receive map**, zeroes
  the track ends (in the *selected* bank, which may be a cartridge bank) and clears bits 6-7 of the four group-end
  attribute bytes `$2E4F`, `$2E5F`, `$2E6F`, `$2E7F`.
- **Patterns are never checked or cleared, and there is no checksum anywhere.**
- The validity word is always read from internal RAM, so **selecting a cartridge bank with bad track ends also
  resets the internal MIDI settings** (`$CC2A`, `$D91C`). (code; consequence inferred)

## Firmware update

There is no loader of any kind: no SysEx, tape or cartridge route writes program memory, and nothing reached over
MIDI can reboot the unit into another mode. An update is a **chip swap**: Ver.0 and Ver.1 units carry a 27128
EPROM, and Ver.2 EPROM copies are [reported](https://www.florian-anwander.de/yahoo/tr-707/1270.html) as an upgrade.
(code; the parts documented, the upgrade reported.) Because the reset path has no ROM self-check, a modified image
would run as burned (code), and recovery is putting the old chip back (inferred). Whether IC13 is socketed on a
given unit was not checked.

## Open questions

| ID | Question |
|---|---|
| Q1 | Which build a given unit has: the IC13 part (EPROM HN4827128 = Ver.0 or Ver.1; HN613128PE95 = Ver.1; HN613128PG24 = Ver.2) and the serial number tell it |
| Q2 | The Ver.1 master bug (an extra F8 after more than 30 STOP/CONTINUE): run Ver.0 and MAME's dump in an emulator as master and log the serial output |
| Q4 | With an M-64C: which cartridge half is bank 2 and which bank 3, and which appears at `$3000` at boot (K2). An M-64C schematic is [reported on the midibox forum](https://forum.midibox.org/t/yamaha-data-cartridges/6060) to have been in the Yahoo tr-707 group's files |
| Q5 | Test mode T3: do the annunciators stay lit on a unit? |
| Q6 | Any labelled Ver.1 or Ver.2 dump, to settle which MAME's dump is |
