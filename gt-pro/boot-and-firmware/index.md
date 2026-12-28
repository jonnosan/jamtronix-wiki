# Boss GT-Pro: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | System program | not known | none published; the identity reply's software revision is `00 00 00 00` in Boss's document | documented (the reply); not known (the rest) |

Boss's support page for the GT-PRO carries the GT-PRO Editor for Windows and Mac, USB drivers from Windows 98 to
Windows 8.1 and Mac OS 9 to 10.9, and a USB driver clean-up tool, but no system program (documented,
[boss.info](https://www.boss.info/us/support/by_product/gt-pro/)).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | The unit comes up on the Play screen with the last patch | documented |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **PREAMP/SPEAKER On/Off + TYPE VARIATION** held at power-on | Factory Reset: a screen to choose the range (system settings, Quick settings, user patches 1-1 to 20-10), then a confirmation; EXIT cancels | the chosen range | documented |

No test mode is documented.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | No update was published and no update procedure is documented. Later Boss GT units take system programs as SysEx or over USB (the [GT-10's](https://tr.boss.info/support/by_product/gt-10/updates_drivers/506840) is a SysEx file); whether the GT-PRO has such a loader is not known | documented (none for the GT-PRO); not known (a loader) |
| U2 | Back up with System, MIDI Bulk Dump, or the editor, before trying anything | documented |

## Open questions

| ID | Question |
|---|---|
| Q1 | The CPU, DSPs and program memory (flash or mask ROM), and whether the program is in a socket |
| Q2 | Whether a hidden update or test mode exists at power-on |
| Q3 | How close the GT-PRO's program is to the GT-8's |
