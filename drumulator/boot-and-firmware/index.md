# Drumulator: boot and firmware

## Firmware images

One 2764 EPROM in socket 12K holds the program; its label carries a release date such as 830405 (documented:
[E-mu, Drumulator service manual](https://manuals.fdiskc.com/tree/EMU/EMU%20Drumulator%20Service%20Manual.pdf)). E-mu asked owners to get written permission before copying it for service.

| ID | Version | Label date | What changed | Tag |
|---|---|---|---|---|
| V1 | P1.05 | 830405 (5 Apr 1983) | the release the service manual describes | documented ([service manual, ECO 058](https://manuals.fdiskc.com/tree/EMU/EMU%20Drumulator%20Service%20Manual.pdf)) |
| V2 | P2.00 | 831006 (6 Oct 1983) | 64 songs and a song edit mode, with memory-saving changes; software release notice 48, ECO 058; update kits for service centres. A known fault listed with it: a song caught in an endless loop could only be stopped by switching off (handwritten, partly illegible) | documented ([service manual](https://manuals.fdiskc.com/tree/EMU/EMU%20Drumulator%20Service%20Manual.pdf)) |
| V3 | P3.00 | not found | the final version; it takes MIDI notes in the computer-control mode | reported ([HKA Design](https://hkadesign.org.uk/d8km.html); [D8KM manual](https://www.hkadesign.org.uk/d8km/d8km_manual.pdf)) |
| V4 | Debug program PROM, debug sound PROM A | — | service set for 12K and 1E (below) | documented |

An [Electronic Soundmaker survey of May 1984](https://www.muzines.co.uk/articles/d-is-for-drum/3314) mentions a chip update that increased memory (reported), which fits P2.00's memory savings (inferred).
No image is reproduced or linked here.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | a power-good detector holds the Z80 in reset and blocks writes to the battery RAM until the supply is up; a low mains voltage can cause repeated resets | documented |
| B2 | every LED and display segment lights for about four seconds (four 8s and their points) | documented |
| B3 | the display then shows 01 and the segment in song 01's first step | documented |
| B4 | if the battery RAM changed while the power was off, the display shows bAd and the memory must be cleared (POOF, K3) | documented |

### Hidden keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **MEM held, then CASSETTE held** | the software revision number | no | documented |
| K2 | **EXTERNAL CLOCK held, then RUN/STOP** | External Computer Control: the panel goes dark and serial bytes on CLK/CASS IN play sounds ([midi-documented.md](https://wiki.jamtronix.com/drumulator/midi-documented/index.md#serial-control-bytes)); ENTER returns | no | documented |
| K3 | segment mode, **ERASE held, then CASSETTE** (POOF flashes), still holding ERASE, ENTER | clears all data; a beep confirms | everything | documented |
| K4 | **EXTERNAL CLOCK held, then RECORD held** | PADS, described as not implemented; EXTERNAL CLOCK or CASSETTE leaves it | not stated | documented |
| K5 | EXTERNAL CLOCK held | EC and the clock divider; < and > change it | no | documented |

No key held at power-on is documented.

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

## Open questions

| ID | Question |
|---|---|
| Q1 | P3.00's date and its other changes, and any version between P2.00 and P3.00 |
| Q2 | What the PADS mode does in P2.00 and P3.00 |
| Q3 | Whether a power-on key exists that the manual leaves out |
