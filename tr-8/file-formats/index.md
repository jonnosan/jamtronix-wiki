# Roland TR-8: file and filesystem formats

The firmware image format is in [boot-and-firmware.md](https://wiki.jamtronix.com/tr-8/boot-and-firmware/index.md); the SysEx surface is in the midi-*
files. This file is about the user data the TR-8 stores.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| S1 | on-chip SPI NOR flash (4 MB) | the 16 kits and 16 patterns (with variations), and the system settings | the panel; and the backup/restore drive below | reported |

The TR-8 has **no removable card**. User data lives in the program flash alongside the firmware.

## Formats

### Kit and pattern backup (USB mass storage)

From firmware v1.10 the TR-8 can mount as a USB drive for backup and restore (power on holding **[STEP2]**). It then
exposes the kit and pattern data as files [documented]:

| ID | Files | Content | Tag |
|---|---|---|---|
| B1 | `TR8_KIT1.PRM` … `TR8_KIT16.PRM` | the 16 kits | documented |
| B2 | `TR8_PTN1.PRM` … `TR8_PTN16.PRM` | the 16 patterns | documented |

Copy them out of the device's `BACKUP` folder to back up, or into its `RESTORE` folder to restore.

### Byte layout

The internal byte layout of the kit and pattern records (per-instrument parameters, the step data, per-pattern
storage) is **not decoded here**. [yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re) maps the in-flash pattern/kit structures as part of its
feature patches.
