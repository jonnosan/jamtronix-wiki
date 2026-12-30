# Drumulator: boot and firmware

## Firmware images

One 2764 EPROM in socket 12K holds the program; its label carries a release date such as 830405 (documented:
[E-mu, Drumulator service manual](https://manuals.fdiskc.com/tree/EMU/EMU%20Drumulator%20Service%20Manual.pdf)). E-mu asked owners to get written permission before copying it for service.

| ID | Version | Label date | What changed | Tag |
|---|---|---|---|---|
| V1 | P1.05 | 830405 (5 Apr 1983) | the release the service manual describes | documented ([service manual, ECO 058](https://manuals.fdiskc.com/tree/EMU/EMU%20Drumulator%20Service%20Manual.pdf)) |
| V2 | P2.00 | 831006 (6 Oct 1983) | 64 songs and a song edit mode, with memory-saving changes; software release notice 48, ECO 058; update kits for service centres. A known fault listed with it: a song caught in an endless loop could only be stopped by switching off (handwritten, partly illegible) | documented ([service manual](https://manuals.fdiskc.com/tree/EMU/EMU%20Drumulator%20Service%20Manual.pdf)) |
| V3 | P3.00 | 840917 (17 Sep 1984) by the image's file name | the final version; it takes MIDI notes in the computer-control mode. An image of it was read here ([R1](https://wiki.jamtronix.com/drumulator/sources/index.md#R1)): 8,192 bytes, E-mu's 1984 copyright at `0x0002` | reported ([HKA Design](https://hkadesign.org.uk/d8km.html); [D8KM manual](https://www.hkadesign.org.uk/d8km/d8km_manual.pdf)); the date reported (file name); the size and copyright code |
| V4 | Debug program PROM, debug sound PROM A | — | service set for 12K and 1E (below) | documented |

An [Electronic Soundmaker survey of May 1984](https://www.muzines.co.uk/articles/d-is-for-drum/3314) mentions a chip update that increased memory (reported), which fits P2.00's memory savings (inferred).
No image is reproduced or linked here. The version number is not stored as text in the image; MEM + CASSETTE ([K1](#K1)) shows it on the unit (documented); where the program keeps it was not found.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | a power-good detector holds the Z80 in reset and blocks writes to the battery RAM until the supply is up; a low mains voltage can cause repeated resets | documented |
| B2 | every LED and display segment lights for about four seconds (four 8s and their points) | documented |
| B3 | the display then shows 01 and the segment in song 01's first step | documented |
| B4 | if the battery RAM changed while the power was off, the display shows bAd and the memory must be cleared (POOF, K3) | documented |
| B5 | OS 3.00: the reset at `0x0000` is a relative jump over the copyright text to the boot routine at `0x006A`, which calls a second stage at `0x0159` | code |
| B6 | OS 3.00's boot sets the stack to `0x6400`, interrupt mode 2 with the vector table (48 bytes at `0x003A`) copied to `0x6000`, and starts CTC channels 0 and 3 as timers; then the lamp test, then the battery RAM check | reported ([Lemus firmware notes](https://github.com/lemus-dev/lemus/blob/main/machines/drumulator/docs/firmware.md)) |
| B7 | `RST 38` at `0x0038` is a two-byte jump, used as a one-byte call 18 times in the boot code; `RST 08` at `0x0008` is a 92-byte routine | code |

### Hidden keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **MEM held, then CASSETTE held** | the software revision number | no | documented |
| K2 | **EXTERNAL CLOCK held, then RUN/STOP** | External Computer Control: the panel goes dark and serial bytes on CLK/CASS IN play sounds ([midi-documented.md](https://wiki.jamtronix.com/drumulator/midi-documented/index.md#serial-control-bytes)); ENTER returns | no | documented |
| K3 | segment mode, **ERASE held, then CASSETTE** (POOF flashes), still holding ERASE, ENTER | clears all data; a beep confirms | everything | documented |
| K4 | **EXTERNAL CLOCK held, then RECORD held** | PADS, described as not implemented; EXTERNAL CLOCK or CASSETTE leaves it | not stated | documented |
| K5 | EXTERNAL CLOCK held | EC and the clock divider; < and > change it | no | documented |

No key held at power-on is documented, and the boot code read here (about a fifth of the image) tests none (code).

### The debug package

Fit the debug program PROM in 12K and the debug sound PROM A in 1E (which removes the ride sound). At power-on the
display shows -- 00; PLAY A (called Play1) steps the test number and RUN/STOP runs it (documented).

| ID | Test | What it does | Tag |
|---|---|---|---|
| T0 | All lamps on | until RUN/STOP | documented |
| T1 | Stepped segments | one LED segment at a time, advanced by PLAY A; two lit at once means a short | documented |
| T2 | Pushbuttons | shows each key's code, counting from RUN/STOP = 0, PLAY A–D = 1–4, left to right and bottom to top | documented |
| T3 | Click | 1 kHz square wave on the click output | documented |
| T4 | Scratchpad RAM | pattern test of the two 2114s: Good, or the failing address; PLAY A shows expected and read data | documented |
| T5 | Battery RAM | the same on the 6116s | documented |
| T6, T7 | Retention set-up | write an address pattern (T7 its complement) and show OFF or OFF-: switch off, preferably overnight | documented |
| T8 | Retention check | finds the T6 or T7 pattern: Good, or the address | documented |
| T9 | Erase | clears the battery RAM, shows PooF and lights every LED | documented |
| T10 | Sound loop | S. nn chooses one of 20 sounds (sine waves from 81.3 Hz to 2,604 Hz, square waves at 5,208 and 10,416.5 Hz, and the drums), C. nn one of eight channels; plays until RUN/STOP | documented |
| T11 | Filters | opens and closes the two tom filters for 5 ms on each PLAY A | documented |
| T12 | CTC registers | writes and reads every value in each of the four channels; CTC n on a fault | documented |
| T13 | CTC interrupts | each channel in turn must interrupt; Good, or the unit halts showing the failing channel, needing a power cycle | documented |

The tests avoid RAM and the CTC where they can, so they run on a damaged board (documented).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | replace the program EPROM in 12K; there is no loader. E-mu made P2.00 kits for service centres | documented ([ECO 058](https://manuals.fdiskc.com/tree/EMU/EMU%20Drumulator%20Service%20Manual.pdf)) |
| U2 | other sounds: the sound ROM sockets take 27128 EPROMs; E-mu supplied no custom ROMs. Digidrums sold sound sets, and switcher boards held three kits; any kit needs a program matched to its sample layout | documented; reported ([HKA Design](https://hkadesign.org.uk/d8km.html); [Wikipedia](https://en.wikipedia.org/wiki/E-mu_Drumulator)) |
| U3 | recovery: refit the old EPROM (inferred) | inferred |

## Ghidra quick start

For your own session on your own copy of the OS 3.00 program image ([R1](https://wiki.jamtronix.com/drumulator/sources/index.md#R1)); we publish no image. The
labels are in [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/drumulator/ghidra-labels.csv), loaded by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py)
([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)); the names are our own. [Lemus's firmware notes](https://github.com/lemus-dev/lemus/blob/main/machines/drumulator/docs/firmware.md) name many more addresses
in OS 3.00 (reported); they are not in the labels file.

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | OS 3.00, one 2764 EPROM read as 8,192 bytes, SHA-256 in [R1](https://wiki.jamtronix.com/drumulator/sources/index.md#R1); loaded as it is, with no unpacking | code |
| J2 | Language | `z80:LE:16:default`, Ghidra's own, raw binary, base 0 | code |
| J3 | Memory blocks | ROM `0x0000`–`0x1FFF`. The program uses RAM from `0x6000` (vector table, stack top `0x6400`) and the sound controller through I/O port `0x1A` (reported: [Lemus](https://github.com/lemus-dev/lemus/blob/main/machines/drumulator/docs/firmware.md)); our read saw I/O ports `0x01` and `0x03` and did not identify them | code; reported |
| J4 | Entry points | reset `0x0000` (a jump to the boot at `0x006A`); `RST 08` `0x0008`; `RST 38` `0x0038`. Interrupts arrive in mode 2 through the CTC's vector table at `0x003A` (reported: [Lemus](https://github.com/lemus-dev/lemus/blob/main/machines/drumulator/docs/firmware.md)); mark its words as pointers to find the interrupt handlers | code; reported |
| J5 | Where to start | the boot `0x006A` and its second stage `0x0159`; the routine at `0x1023`, called from three places. By [Lemus's notes](https://github.com/lemus-dev/lemus/blob/main/machines/drumulator/docs/firmware.md), the MIDI mode starts at `0x1749`, the sound start routine is `0x181E`, the display font is at `0x190E` and the sound table at `0x1EBC` (reported) | code; reported |
| J6 | Traps | the copyright text at `0x0002` sits between the reset jump and the boot; most of the image is tables, not code (auto-analysis disassembles about a fifth); `RST 38` is a one-byte call, so a search for calls misses those 18 sites; a search for MIDI status bytes found no MIDI receive code (code), because, by [Lemus](https://github.com/lemus-dev/lemus/blob/main/machines/drumulator/docs/firmware.md), OS 3.00 reads MIDI bit by bit with no UART and compares the status byte with a stored, complemented copy (reported) | code; reported |

## Open questions

| ID | Question |
|---|---|
| Q1 | P3.00's other changes, and any version between P2.00 and P3.00; whether the 840917 of the image's name is E-mu's label date |
| Q2 | What the PADS mode does in P2.00 and P3.00 |
| Q3 | Whether a power-on key exists that the manual leaves out; the rest of the image (about four fifths) is still to be read |
