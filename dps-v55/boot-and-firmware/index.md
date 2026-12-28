# Sony DPS-V55 and DPS-V77: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | EPROM, 128 KB (MX 27C1000DC-90) | IC704 on the DPS-V55 board; socketing not stated | 1.02, labelled DPS-V55/M, 759-499-74 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/sony/dpsv55.cpp)) |
| V2 | DPS-V77 program | not known | not known | — |

Sony published no image.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | power on recalls the last program and enters play mode | documented |
| B2 | "Battery Low!" at power-on means the memory cell is nearly flat; Sony asks for a dealer to change it, and the user programs may be reset when it is | documented |
| B3 | "RAM Error!" with the output cut: reset as in K1 | documented |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **SAVE + SYSTEM** | "All Initialize!!": user memory and system settings back to the factory state | yes: programs 201–400 and settings | documented (English and German text; the French text gives SAVE + ENTER, very probably a translation error) |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | no update, update file or loader was published; a repair resets the user programs | documented (the reset on repair); inferred (no loader) |
| U2 | a new build means a new 27C1000-size EPROM at IC704 | inferred |
| U3 | back up first with a bulk transfer of Sys and of #201–#400 | documented |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether IC704 is socketed |
| Q2 | Whether this MB90641A variant has on-chip ROM holding any code, or the unit runs from the EPROM alone |
| Q3 | The DPS-V77's CPU, DSP and program memory |
| Q4 | Whether a test mode exists |
