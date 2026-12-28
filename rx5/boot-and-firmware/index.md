# Yamaha RX5: boot and firmware

## Firmware images

The program is on two EPROMs, labelled 512AV100 (IC21) and 512BV100 (IC77), each mapped as 32 KB into the top half
of the 6809's space and switched by a ROMS line; ROM #1 is selected at reset (documented:
[circuit diagram](https://www.polynominal.com/site/studio/gear/drum/yamaha_rx5/yamaha-rx5-service-manual.pdf)). A
third-party dump of both EPROMs is listed in an archive of EPROM images, as an IC21 set (marked XB722) and an IC77
27C256 (XB723) (reported); it was not read, and no version number or update is known.

| ID | Version | Date | Source | Tag |
|---|---|---|---|---|
| V1 | not found | the MIDI chart in the owner's manual is version 1.0, dated 1986 | [owner's manual](https://usa.yamaha.com/files/download/other_assets/3/317313/RX5E.pdf) | documented |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | a reset IC (PST518B-2) resets the CPU; ROM #1 is in the top half of memory | documented |
| B2 | a brief pulse appears at the outputs at switch-on | documented |
| B3 | if a different Waveform Data Cartridge from last time is in the slot, the unit offers to take its voices into the voice edit memory (+1/YES twice) or keep the old ones (-1/NO); a faulty cartridge gives "checksum error!" | documented |
| B4 | otherwise the unit starts in Pattern mode | documented |
| B5 | without a cartridge, keys assigned to cartridge voices are silent | documented |

### Power-on keys

| ID | Keys held at power-on | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **ACCENT 1** | reloads the preset patterns 00–54 and preset songs 00–02 from ROM into their locations | those patterns and songs | documented ([owner's manual](https://usa.yamaha.com/files/download/other_assets/3/317313/RX5E.pdf)) |
| K2 | **-1/NO + +1/YES + START** | initialises everything; the LCD reports it | everything | reported ([Polynominal](https://www.polynominal.com/site/studio/gear/drum/yamaha_rx5/yamaha_rx5.html)) |

No test mode was found in the documents read.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | there is no loader; the program changes only by replacing the EPROMs | inferred (no update route in the manual) |
| U2 | sounds change with the wave cartridge, which can be a programmable one ([gligli/rx5usb](https://github.com/gligli/rx5usb)) | reported |

## Open questions

| ID | Question |
|---|---|
| Q1 | Program versions in the field, and whether the unit shows its version |
| Q2 | Whether a service or test mode exists (no RX5 service manual text was found beyond the circuit diagram) |
| Q3 | What K2 leaves behind, and whether ACCENT 1 restores the internal voices' edits |
