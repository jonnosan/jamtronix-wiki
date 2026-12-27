# Akai Z4 and Z8: boot and firmware

## Firmware images

No image was read for this page. The OS lives in flash ROM and can be replaced (documented: user guide).

| ID | Version | Date | What is known | Tag |
|---|---|---|---|---|
| V1 | 1.0 | 2001–2002 | the version the user guide describes | documented |
| V2 | 1.10 | 2002 | the version reviewed; 1.11 was due with small fixes | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-z8)) |
| V3 | 1.20 | not found | new features; projects saved with it don't load on 1.15 or earlier | documented (Akai's V1.20 addendum, copy at [manualmachine.com](https://manualmachine.com/akai/z4/27595352-120-addendum/), seen in an excerpt) |
| V4 | 1.45 | not found | reads Roland and E-mu EIV CD-ROMs; the newest version found | documented (Akai's V1.45 notes, copy at [manualmachine.com](https://manualmachine.com/akaï/z48/14938686-information-manual), seen in an excerpt) |

No third-party OS or patch for the Z4 or Z8 was found.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | at power-on the Startup page shows for a few seconds, then the unit is ready | documented |
| B2 | a Utilities setting decides whether default items are created at start-up | reported ([watzo/aksy](https://github.com/watzo/aksy), `07 07`) |

No key held at power-on, test mode or service mode was found in the user guide or any other source read. The user-facing memory test is on the Utilities MEMORY page ([menu map](https://wiki.jamtronix.com/z4/menu-map/index.md#tasks)).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | the OS is in flash and can be updated | documented |
| U2 | Akai's ak.Sys, over the rear USB port, works as an OS updater for the Z series and the S5000/S6000 | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-z8)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | The update file's format, and whether the OS can be loaded from a USB or SCSI disk at power-on |
| Q2 | Whether a boot loader survives a failed update |
| Q3 | The versions between 1.20 and 1.45, and their dates |
| Q4 | The exact StrongARM part |
