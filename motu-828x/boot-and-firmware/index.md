# MOTU 828x: boot and firmware

## Firmware images

| ID | Item | Value | Tag |
|---|---|---|---|
| B1 | Where it lives | the application in the microcontroller's flash, above a 16 KB boot loader (not in the file); the FPGA's configuration and the DSP's program in the serial flash | code; inferred (loader) |
| B2 | Image read | the v1.03 update, `828x.bin`, 1,231,644 bytes ([sources.md](https://wiki.jamtronix.com/motu-828x/sources/index.md)) | code |
| B3 | Later releases | whether a build after v1.03 exists was not checked | — |

## Boot sequence

Not traced. The ARM loads the FPGA configuration and boots the DSP from the serial flash with a TI boot script, as
on the mk3; the detail was not followed for the 828x [inferred].

## Firmware update

| ID | Item | Value | Tag |
|---|---|---|---|
| U1 | Method | MOTU's firmware updater application, run on a computer | documented ([MOTU tech note](https://motu.com/techsupport/technotes/firmware), [readme](https://cdn-data.motu.com/downloads/audio/MOTU_Audio_Interface_Firmware_README.html)) |
| U2 | File format | the mk3's MOTU container: a header (magic, size, a byte sum of all that follows, a version word `0x001038FF` = v1.03, a build word), then **three** sections each with its own header — ARM application (for flash from `0x4000`), one FPGA bitstream, and the DSP program (compressed, unpacking to a TI AIS boot image). The mk3 Hybrid had four sections, with **two** FPGA bitstreams | code (the checksums) |
| U3 | Checks | every byte sum in the file verifies; no signature was seen. Whether the boot loader, which is not in the file, checks more is not known | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the boot loader checks anything beyond the file's byte sums |
| Q2 | A recovery or boot-loader mode, and how it is entered |
| Q3 | The exact serial-flash density, and the Spartan-6 register map |
