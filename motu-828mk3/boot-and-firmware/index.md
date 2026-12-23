# MOTU 828mk3: boot and firmware

## Firmware images

| ID | Item | Value | Tag |
|---|---|---|---|
| B1 | Where it lives | mostly in the 2 MB serial flash beside the microcontroller; the FPGA's configuration and the DSP's code are presumably loaded from there at power-up | reported ([teardown](https://khronscave.blogspot.com/2021/07/72-motu-828-mk3-teardown.html)); inferred |
| B2 | Latest release | v1.01, 29 Nov 2012, which owners' posts tie to the Hybrid; the last version for the first 828mk3 is not confirmed | reported ([MOTUnation forum](https://www.motunation.com/forum/viewtopic.php?p=342514)) |
| B3 | Image read | none | — |

## Boot sequence

Not known.

## Firmware update

| ID | Item | Value | Tag |
|---|---|---|---|
| U1 | Method | MOTU's firmware updater application, run on a computer connected by FireWire | documented ([MOTU tech note](https://motu.com/techsupport/technotes/firmware), [readme](https://cdn-data.motu.com/downloads/audio/MOTU_Audio_Interface_Firmware_README.html)) |
| U2 | File format, signing | not known | — |

## Open questions

| ID | Question |
|---|---|
| Q1 | The update file's format, and whether it is signed or checked |
| Q2 | A recovery or boot-loader mode, and how it is entered |
| Q3 | Whether the board's USB header gives access to the microcontroller (a boot or debug port) |
