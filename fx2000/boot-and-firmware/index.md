# Behringer Virtualizer 3D FX2000: boot and firmware

## Firmware images

| ID | Item | Value | Tag |
|---|---|---|---|
| F1 | Where it lives | not seen. The unit opened has no EPROM, no socket and no parallel flash, so the program is most likely in the STM32F10x controller's on-chip flash; the DSP's program would then be loaded by the controller, possibly from the unread 8-pin IC14 | measured 24 Dec 2026 (what is on the board); inferred (where the program is) |
| F2 | Distribution | **none**: Behringer has issued no FX2000 firmware, and no image is published anywhere | inferred (searched 16 Dec 2026) |
| F3 | Version | not read: the unit's version was not looked at, and the manual gives no way to show it | documented (the manual's silence) |
| F4 | Image format | not known | — not known |

No **Ghidra quick start** is given: no FX2000 image has been read, so there are no addresses to label. The Virtualizer
relatives that have been read, the [DSP1000P](https://wiki.jamtronix.com/dsp1000p/boot-and-firmware/index.md) and the
[DSP2024P](https://wiki.jamtronix.com/dsp2024p/boot-and-firmware/index.md), are 8051 programs on socketed EPROMs and are no guide to an ARM image.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| S1 | At power-on the display shows the name of the last effect used, and the last preset used is recalled | documented |
| S2 | SETUP values are kept over power-off; store enable (STOR) is the exception, OFF after every power-on | documented |

### Power-on key combinations

| ID | Keys held at power-on | What happens | Tag |
|---|---|---|---|
| B1 | STORE + PRESET | **factory restore**: shows `INIT`, then counts `R 1` to `R 100` as it rewrites the user presets; every change made to them is lost | documented |
| B2 | STORE + COMPARE | not documented for the FX2000 and not tried. On the DSP2024P it shows the firmware version | code, on the [DSP2024P](https://wiki.jamtronix.com/dsp2024p/boot-and-firmware/index.md#B2); inferred (that it may carry over) |

## Firmware update

| ID | Item | Value | Tag |
|---|---|---|---|
| U1 | In-field update | none documented and none issued | documented; inferred |
| U2 | Over MIDI | the documented SysEx carries presets and settings only; no update or boot command is documented | documented |
| U3 | The controller's own boot loader | every STM32F10x has ST's factory boot loader in system memory, run when BOOT0 (pin 60) is high at reset; it can read and write the flash over a serial port, unless read protection is set | documented (AN2606, PM0075); not tried |
| U4 | Read protection | `FLASH_OBR` (`0x4002201C`) bit 1 says whether the flash is read-protected, and reading it is harmless. **Taking protection off erases the whole flash**, so an unlock, an option-byte write or a mass erase destroys the unit's only copy of its program | documented (PM0075) |
| U5 | Debug port | the controller's SWD pins (SWDIO pin 46, SWCLK pin 49) are the way in for a read; whether the empty header X25 carries them is not settled ([hardware.md](https://wiki.jamtronix.com/fx2000/hardware/index.md#the-x25-header)) | documented (the pins); measured 24 Dec 2026 (X25's grounds) |
| U6 | Custom firmware | no route known: nothing has been read, and anything written to the controller would replace the stock program, which no one has a copy of | inferred |

## Open questions

- Is the program in the controller's flash, and is that flash read-protected?
- Is X25 the controller's SWD port, the DSP's debug port, or something else?
- What is IC14, and what is on the front-panel board?
- Do units made before 2016 have the same design, or the DSP2024P's?
- Does STORE + COMPARE at power-on show a version?
