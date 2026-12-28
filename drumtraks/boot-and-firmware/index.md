# Drumtraks: boot and firmware

## Firmware images

The program is one 2764 EPROM, U206, read from address 0 at reset (documented: [Sequential, Drumtraks service data, Dec 1983](https://polynominal.com/site/studio/gear/drum/sci_drumtraks/sequential-drumtraks-service-manual.pdf)).

| ID | Version | Date | What changed | Tag |
|---|---|---|---|---|
| V1 | the version the manual describes | November–December 1983 | the functions of the operation manual and the MIDI implementation of 17 Dec 1983 | documented ([operation manual](https://polynominal.com/site/studio/gear/drum/sci_drumtraks/sequential-drumtraks-manual.pdf)) |
| V2 | 0.4 | not found | omni and poly on 16 channels, pad-out MIDI, MIDI velocity | unverified: a seller of copied EPROMs claims it; no Sequential document found |
| V3 | 0.5 | not found | the last Sequential issued | unverified: a seller of copied EPROMs claims it; no Sequential document found |

The functions credited to 0.4 are all in the December 1983 manual, so that manual may describe 0.4 or later
(inferred). No image is reproduced or linked here.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the power-detect circuit holds reset for about a second after the supply rises, and only then lets the CPU write the battery RAM | documented |
| B2 | the unit starts in pattern mode with PATTERN # lit, pattern 00 in the right display, the left blank | documented |
| B3 | tempo 100 beats a minute; MIDI omni on; key events off; internal clock | documented |

### Hidden functions

The operation manual gathers these under "Hidden functions" (documented: [operation manual](https://polynominal.com/site/studio/gear/drum/sci_drumtraks/sequential-drumtraks-manual.pdf)).

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | INC + DEC held | memory remaining, per cent, in the left display | no | documented |
| K2 | **7 + 8 + 9 + INC + DEC** held together | clears all memory | everything | documented |
| K3 | both TEMPO keys held, ENTER, then INC/DEC | clock source: internal, 24, 48, 96, MIDI, shown by decimal points | no | documented |
| K4 | ENTER + 1, ENTER + 2 | clock out 24 (square) or 48 (pulse) | no | documented |
| K5 | ENTER + 3 | sends a MIDI program dump request | the receiving end's memory, if a dump comes back | documented |
| K6 | ENTER + 0, INC/DEC | MIDI channel | no | documented |
| K7 | ENTER + 4, ENTER + 5 | key events out on, off | no | documented |
| K8 | **ENTER + 8** | service: connects Clock In to Clock Out and halts if it fails | not stated | documented |
| K9 | **ENTER + 7** | service: connects MIDI In to MIDI Out and halts if it fails | not stated | documented |

No key held at power-on is documented.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | replace the one EPROM: switch off and unplug, open the top panel, lift the old chip out evenly, fit the new one with its notch the same way, then test | documented ([service data](https://polynominal.com/site/studio/gear/drum/sci_drumtraks/sequential-drumtraks-service-manual.pdf)) |
| U2 | whether an update is under warranty depends on the version; old EPROMs went back to Sequential with an RMA form, and a damaged one was charged for | documented |
| U3 | sound ROMs are swapped the same way; LinnDrum chips fit | reported ([Electronics & Music Maker, March 1984](https://www.muzines.co.uk/articles/sequential-circuits-drumtraks/1581)) |
| U4 | recovery: refit the old EPROM (inferred) | inferred |

## Open questions

| ID | Question |
|---|---|
| Q1 | Version numbers and dates from a Sequential document, and how a unit shows its version |
| Q2 | What "halts" means for K8 and K9: does a pass return to normal play |
| Q3 | Whether the memory clear also resets the MIDI channel |
