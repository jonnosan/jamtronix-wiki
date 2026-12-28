# Yamaha TG77: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Program | 27C010 EPROMs in sockets on the DM board; the service manual lists five, and units with three fitted are reported, with a gate (IC140) and jumpers J105–J110 choosing between EPROMs and a 2 Mbit mask ROM, which the schematic offers as an option | not found | reported ([Yamaha Musicians thread](https://yamahamusicians.com/forum/threads/how-to-fix-a-not-totally-dead-tg77.16042/)) |
| V2 | Wave ROM | 4 MB of AWM2 waves, eight 4 Mbit ROMs on the SY77 | one | reported ([Sound On Sound, Feb 1990](https://www.muzines.co.uk/articles/sy77-the-power-behind-the-buttons/5757)) |

Yamaha published no version list and no image for the TG77. A prototype SY77 reviewed in 1990 carried OS 1.00 and
1.03 EPROMs (reported: [Sound On Sound, Feb 1990](https://www.muzines.co.uk/articles/sy77-the-power-behind-the-buttons/5757)).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | a greeting for about two seconds, then the mode and voice of the last session | documented |
| B2 | with a low battery, "Change int Battery!" at power-on | documented |
| B3 | a unit with its program chips missing or a bad buffer lights only the backlight | reported ([Yamaha Musicians thread](https://yamahamusicians.com/forum/threads/how-to-fix-a-not-totally-dead-tg77.16042/)) |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | on the SY77: VOICE, BANK D and 8, after power-on | a test-program menu, one owner reports, working only some of the time; TG77 keys not confirmed | not stated | reported ([Yamaha Musicians thread](https://yamahamusicians.com/forum/threads/sy77-reset-question.8001/)) |

No TG77 test mode is documented in the owner's manual.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | The program is in EPROMs and Yamaha documents no loader, so an update is a set of new chips | inferred |
| U2 | Back up voices, multis and the system setup to an MCD64 card or by bulk dump first: a battery change, and very probably a new program, loses internal memory | documented (battery); program inferred |
| U3 | The replacement part is a 27C010 (M5M27C101K-12 or D27C010-120) | reported ([Yamaha Musicians thread](https://yamahamusicians.com/forum/threads/how-to-fix-a-not-totally-dead-tg77.16042/)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | The TG77's program versions, how to show the version, and the last one issued |
| Q2 | The TG77's test-mode keys and what its tests erase |
| Q3 | Whether the TG77 has a sub-processor like the SY77's HD63701 |
| Q4 | How the program is split across the EPROMs, and which board uses the mask ROM |
