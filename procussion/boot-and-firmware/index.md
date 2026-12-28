# E-mu Procussion: boot and firmware

## Firmware images

| ID | Version | Where it lives | Tag |
|---|---|---|---|
| V1 | 1.01 | two 64 KB EPROMs (MAME's labels ip516a and ip517a, both carrying 9115, read here as a date code, inferred), even and odd bytes | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp)) |

E-mu published no image. As on the [Proteus](https://wiki.jamtronix.com/proteus/boot-and-firmware/index.md), the program EPROMs also hold the
instrument data of the sound set, so they must match the sound ROMs (documented: a sound set is samples plus
instrument data in the program ROMs).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the internal supply comes up on 110 or 220 V by itself; the display lights | documented |
| B2 | the unit starts on the MIDI channel/kit screen | documented |
| B3 | on the shared XR machine, the firmware reads the MFP's input port at reset and a held button pattern sends it to a diagnostics routine; whether the Procussion's 1.01 does the same is not known | reported for the Proteus/1 XR ([gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/blob/main/cores/proteus/docs/hardware-notes.md)); inferred here |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | MASTER + EDIT held at power-on, as on the Proteus | a diagnostics menu with sound ROM tests and Initialize, if the Procussion keeps the family's code | Initialize would restore the user kits | inferred from the Proteus (reported for the Proteus by [Sweetwater](https://www.sweetwater.com/sweetcare/articles/reinitialize-old-proteus/) and [Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/proteus), which enters the XR 2.30 diagnostics this way); untried |

## Firmware update

| ID | Route | Tag |
|---|---|---|
| U1 | replace both program EPROMs with a new matched pair; nothing is written in the unit; no loader or update SysEx is documented | inferred |
| U2 | a custom build would go the same way; [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp) has a procuss set, but it is marked not working (no sound, panel keys not hooked up), so it is no test bed yet | inferred; MAME reported |
| U3 | back up first: Send MIDI Data in the Master menu (master settings, program map, zone maps, user kits) | documented |

## Open questions

| ID | Question |
|---|---|
| Q1 | Versions after 1.01, and whether E-mu issued any |
| Q2 | Whether MASTER + EDIT at power-on opens diagnostics on the Procussion, and what the menu holds |
| Q3 | Whether the EPROMs are socketed, and their part type |
