# MOTU 828mk3: boot and firmware

## Firmware images

| ID | Item | Value | Tag |
|---|---|---|---|
| B1 | Where it lives | the application in the microcontroller's flash, above a 16 KB boot loader; the FPGA's two configurations and the DSP's program in the 2 MB serial flash | code; reported ([teardown](https://khronscave.blogspot.com/2021/07/72-motu-828-mk3-teardown.html), the chips) |
| B2 | Latest release | v1.01 (29 Nov 2012) is the Hybrid's, per owners' posts; the FireWire 828mk3's last release is v1.06, offered by MOTU | reported ([MOTUnation forum](https://www.motunation.com/forum/viewtopic.php?p=342514)); documented ([MOTU download](https://motu.com/en-us/download-center/download/149)) |
| B3 | Image read | the Hybrid's v1.01 ("PC v1.01"), `828mk3Hybrid.bin`, 998,296 bytes ([sources.md](https://wiki.jamtronix.com/motu-828mk3/sources/index.md)) | code |

## Boot sequence

| ID | Item | Value | Tag |
|---|---|---|---|
| S1 | FPGA image at power-on | the control processor loads whichever transport mode was last selected — **FireWire by default** — from a block it saves to flash when the choice changes and restores at boot, before loading the FPGA. Two sense pins (`PA21` FireWire, `PA19` USB) override the saved choice only when exactly one reads high; the front panel can also switch it, refusing while the other port's cable is sensed | code |
| S2 | FPGA load failure | if the FPGA will not configure, the processor shows "Bad Spartan File / Please Update Firmware" | code |

This is read from the Hybrid firmware. The **FireWire-only 828mk3** (model ID `0x000015`) has no USB port, so it
always loads the FireWire image. Not proven from the code: that both sense pins read low with no cable (which would
let a panel choice alone fix the Hybrid's standalone mode). `PA19`'s internal pull-up is switched off, but `PA21`'s
is apparently left on. The boot loader itself is not in the update file. [code; inferred]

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
