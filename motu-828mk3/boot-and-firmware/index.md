# MOTU 828mk3: boot and firmware

## Firmware images

| ID | Item | Value | Tag |
|---|---|---|---|
| B1 | Where it lives | the application in the microcontroller's flash, above a 16 KB boot loader; the FPGA's two configurations and the DSP's program in the 2 MB serial flash | code; reported ([teardown](https://khronscave.blogspot.com/2021/07/72-motu-828-mk3-teardown.html), the chips) |
| B2 | Latest release | v1.01 (29 Nov 2012) is the Hybrid's, per owners' posts; the FireWire 828mk3's last release is v1.06, offered by MOTU | reported ([MOTUnation forum](https://www.motunation.com/forum/viewtopic.php?p=342514)); documented ([MOTU download](https://motu.com/en-us/download-center/download/149)) |
| B3 | Image read | the Hybrid's v1.01 ("PC v1.01"), `828mk3Hybrid.bin`, 998,296 bytes ([sources.md](https://wiki.jamtronix.com/motu-828mk3/sources/index.md)) | code |

## Boot sequence

Not known.

## Firmware update

| ID | Item | Value | Tag |
|---|---|---|---|
| U1 | Method | MOTU's firmware updater application, run on a computer connected by FireWire | documented ([MOTU tech note](https://motu.com/techsupport/technotes/firmware), [readme](https://cdn-data.motu.com/downloads/audio/MOTU_Audio_Interface_Firmware_README.html)) |
| U2 | File format | a header (size, byte sum of all that follows, version), then four sections each with its own header: ARM application (for flash from `0x4000`), FPGA bitstream (FireWire), FPGA bitstream (USB), and the DSP program, Huffman-compressed, which unpacks to a TI boot image (AIS) | code |
| U3 | Signing | only byte sums in the file; no signature seen. Whether the boot loader, which is not in the file, checks more is not known | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the boot loader checks anything beyond the file's byte sums |
| Q2 | A recovery or boot-loader mode, and how it is entered |
| Q3 | Whether the board's USB header gives access to the microcontroller (a boot or debug port) |
