# Oberheim DSX: documented MIDI implementation

The DSX has no MIDI port: it predates MIDI and talks to its synth over Oberheim's parallel computer interface. This
page restates what Oberheim documents about that interface and about the one route from the DSX to MIDI, through an
OB-8's MIDI option. Nothing was tried on a unit; the 3.04 code was read.

## Sources

| ID | Document | Used for |
|---|---|---|
| R1 | Oberheim, DSX service manual, February 1982: computer interface description and connector list ([Electrongate](https://www.electrongate.com/obfiles/DSX/DSXServiceManual.pdf#page=13)) | the bus protocol and the synth's RAM locations |
| R2 | Oberheim, DSX Revision 3.01 software operation guide, 1 Apr 1984 ([Electrongate](https://www.electrongate.com/obfiles/DSX/DSX_rev_301_sw_op_guide.pdf#page=5)) | CVs echoed to the OB-8's MIDI Out; clock options |

Details in [sources.md](https://wiki.jamtronix.com/dsx/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Link | 37-pin parallel cable carrying the synth's Z80 address and data buses and its strobes, interrupt and bus-request lines | documented (R1) |
| N2 | Who starts | the synth: at three points in its program it puts a 5-bit vector on D0–D4 and pulls HINT low; in the DSX this is a non-maskable interrupt | documented (R1) |
| N3 | Timing | the synth waits about 100 µs for the DSX to read the vector (HRV) and pull BUSRQ; it then stops until BUSRQ goes high again | documented (R1) |
| N4 | Reply | while it holds the bus, the DSX writes notes or a program number into the synth's RAM and sets the flag COMFLG non-zero; the synth reads COMFLG after the DSX lets go | documented (R1) |
| N5 | Vector bits | the top three bits of the vector byte are random and must be masked off | documented (R1) |
| N6 | Clock | 96 pulses a quarter note on the clock jacks, the Oberheim System clock shared with the [DMX](https://wiki.jamtronix.com/dmx/index.md) | documented (R2) |

## Messages

### Computer interface vectors

| ID | Vector (D0–D4) | Synth is | What the DSX may do | Source | Tag |
|---|---|---|---|---|---|
| V1 | `00` | just after scanning its keyboard | read the held keys (`4001`–`4009`); with COMFLG set, the rest of the keyboard routine is skipped and the DSX's notes in `4010`–`4017` play instead | R1 | documented |
| V2 | `06` | at the start of its programmer routine | write a program number to `402E`; with COMFLG set the synth takes it as a program change | R1 | documented |
| V3 | `0E` | at the start of its main scan, after reading the switches (OB-Xa only) | read the panel bits at `40E0`–`40EF`; COMFLG has no effect here | R1 | documented |

The service manual gives each vector as five bits; the hex values here read D0 as the lowest bit (inferred).
The synth's RAM locations are in [hardware.md](https://wiki.jamtronix.com/dsx/hardware/index.md#memory-map).

### To MIDI through an OB-8

| ID | Function | What it does | Source | Tag |
|---|---|---|---|---|
| O1 | CVS TO OB-8 MIDI (3.01 on) | EDIT MODE on the SELECT OPTIONS page; buttons 1–8 choose CVs whose notes go out of the OB-8's MIDI Out instead of the OB-8's own notes. Needs the OB-8 MIDI option and OB-8 software B4 or later | R2 | documented |
| O2 | Channels | with the OB-8 in omni, on its MIDI channel; otherwise CVs above the OB-8's split point on its channel, those below on the channel plus one | R2 | documented |
| O3 | Nothing chosen | the MIDI Out echoes the voices the OB-8 plays | R2 | documented |

## Where the unit differs from the documents

Nothing was tried on a unit. The 3.04 code agrees with the protocol above and shows no difference: its NMI entry at `0x0066` answers the synth's interrupt, and it addresses `4010`–`4017`, `402E`, `40AA` and `40E0`–`40EF` as the service manual gives them (code; [F9](https://wiki.jamtronix.com/dsx/index.md#F9)). How it reads the vector and which of the eight voices it fills on each call were not traced. [Encore Electronics](https://encoreelectronics.com/cont_ob8mk.html) reports a note-locking fault in Oberheim's own OB-8 MIDI interface, fixed in its OB8-MK kit, which also passes DSX notes to MIDI (reported).
