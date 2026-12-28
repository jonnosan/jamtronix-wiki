# Behringer FBQ2496: boot and firmware

No firmware has been read and no unit examined. What follows is how this DSP family boots, from Analog Devices'
documents, and what is known of the sibling DEQ2496.

## Firmware images

| ID | Item | Value | Tag |
|---|---|---|---|
| F1 | Distribution | none known: Behringer publishes no FBQ2496 update file, and none was found in searches of the maker's site and owner archives (18 Dec 2026) | inferred |
| F2 | Where the application lives | in external, rewritable memory loaded at reset, not in the DSP's on-chip ROM, which is Analog Devices' own mask ROM | documented ([ADSP-21261 datasheet](https://www.analog.com/en/products/adsp-21261.html)); inferred (that Behringer's code is external) |
| F3 | Which chip | not seen: nothing that could hold the program is on the top side of the board, so it is presumably underneath; a small 8-pin SPI flash is the usual choice for this DSP | inferred |
| F4 | Image format | not known | — |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | At reset the ADSP-2126x reads its `BOOT_CFG1–0` pins and loads its program from one of: an SPI serial flash or EEPROM with the DSP as SPI master (FLAG0 as chip select), an 8-bit parallel EPROM, or an SPI host with the DSP as slave | documented ([ADSP-21261 datasheet](https://www.analog.com/en/products/adsp-21261.html), [ADI EE-231](https://www.analog.com/media/en/technical-documentation/application-notes/EE.231.Rev.2.08.07.pdf)) |
| B2 | Which mode this board uses is not known; the four `BOOT_CFG1–0` settings are 00 SPI slave (a host loads it), 01 SPI master (SPI flash or EEPROM), 10 an 8-bit EPROM on the parallel port, 11 the internal ROM (not on every model) | documented ([ADSP-2126x Hardware Reference, rev. 5.1](https://docs.ampnuts.ru/analog.com.datasheet/adsp-21261/related_data/ADSP-21262_hwr_rev5.1.pdf): the settings) |
| B3 | At power-on the display shows `run`, and the unit comes up in the mono or stereo mode it had at power-off | documented |
| B4 | Power-on keys: one owner's page gives a factory reset for the DSP1124P, FBQ1000 and FBQ2496 by holding FILTER SELECT and STORE at power-on ([seventrumpet.com](https://seventrumpet.com/resetting-behringer-feedback-destroyer-pro-dsp-1124p/)). The FBQ2496's panel, by its manual, has no buttons of those names, so how (or whether) this applies to it is not known | reported ([seventrumpet.com](https://seventrumpet.com/resetting-behringer-feedback-destroyer-pro-dsp-1124p/)); documented (the panel's buttons) |

The unpopulated 2 × 4 pads beside the DSP may be its JTAG emulator header ([hardware.md](https://wiki.jamtronix.com/fbq2496/hardware/index.md) C7), which
would give a debugger access to a board with no working firmware [inferred].

## Firmware update

| ID | Item | Value | Tag |
|---|---|---|---|
| U1 | Path | the manual credits the "open MIDI architecture" with allowing future software updates, but gives no procedure | documented |
| U2 | The DEQ2496's path | the [DEQ2496](https://wiki.jamtronix.com/deq2496/boot-and-firmware/index.md) updates over MIDI: SysEx `34` blocks, 7/8-coded and XOR'd, written by a boot loader that updates never touch. [Malvineous/behringerctl](https://github.com/Malvineous/behringerctl) uploads firmware this way | reported ([Malvineous/behringerctl](https://github.com/Malvineous/behringerctl)); code (our [DEQ2496](https://wiki.jamtronix.com/deq2496/boot-and-firmware/index.md) work) |
| U3 | The FBQ1000 | [Malvineous/behringerctl](https://github.com/Malvineous/behringerctl) handles the FBQ1000's firmware with the same keys as the DEQ2496, and gives it model byte `0x1F`; the FBQ2496 is not listed | reported ([Malvineous/behringerctl](https://github.com/Malvineous/behringerctl)) |
| U4 | Whether the FBQ2496 has a SysEx boot loader | not known. It is a different DSP generation from the DEQ2496 (ADSP-21261 against ADSP-21065L) with no host processor seen, so the protocol may well differ even if the idea carries over | inferred |
| U5 | Reading the stored image | not done; without an update file, the way to get one is to read the boot memory off the board | inferred |
| U6 | The siblings' update modes | the DEQ2496 enters its boot loader with UTILITY held at power-on and the REV2496 with SETUP held; both take SysEx `34` messages of 256 data bytes each (7/8-coded, XOR'd, with a block number and a checksum) and write flash 4 KB at a time after 16 of them; neither update file touches the boot loader | reported, code (the [DEQ2496](https://wiki.jamtronix.com/deq2496/boot-and-firmware/index.md) and [REV2496](https://wiki.jamtronix.com/rev2496/boot-and-firmware/index.md) pages) |
| U7 | The FBQ1000's update cipher | [Malvineous/behringerctl](https://github.com/Malvineous/behringerctl) decodes FBQ1000 update blocks with the DEQ2496's scheme: an XOR key `TZ'04` on each block, the application held in flash XOR'd with Behringer's 56-byte copyright text, 128 blocks of 4 KB, a block numbered `FF00` carrying display text | reported ([Malvineous/behringerctl](https://github.com/Malvineous/behringerctl)) |
| U8 | What this suggests for the FBQ2496 | if Behringer kept the scheme, a FBQ2496 update would be the same SysEx `34` stream under a model byte of its own; with a single SHARC and no host processor, the loader would have to run on the DSP and write its boot flash over SPI | inferred |

## Open questions

| ID | Question |
|---|---|
| Q1 | Does the FBQ2496 have a SysEx update path or boot loader, like the DEQ2496? It could be tried over MIDI without opening the unit |
| Q2 | Which chip holds the program, and in which of the four boot modes does the DSP start? |
| Q3 | Are the 2 × 4 pads by the DSP its JTAG header? |
| Q4 | Which keys, if any, does the FBQ2496 read at power-on? |
