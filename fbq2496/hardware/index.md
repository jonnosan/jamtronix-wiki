# Behringer FBQ2496: hardware

No unit was examined. The chips below were read off [a repair video](https://www.youtube.com/watch?v=ZhZ46HVf6Nw) by Gel TV that shows the top side of the main board with
the lid off; the underside is never shown. Part details come from the chip makers' documents.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | INPUT L, R (XLR) | in | 2 × XLR | mono balanced each | About 20 kΩ, max +20 dBu |
| IO2 | INPUT L, R (jack) | in | 2 × 1/4" TRS | mono balanced each | |
| IO3 | OUTPUT L, R (XLR) | out | 2 × XLR | mono balanced each | About 200 Ω, max +20 dBu |
| IO4 | OUTPUT L, R (jack) | out | 2 × 1/4" TRS | mono balanced each | |
| IO5 | MIDI IN | in | 5-pin DIN | MIDI | |
| IO6 | MIDI OUT | out | 5-pin DIN | MIDI | |
| IO7 | MIDI THRU | thru | 5-pin DIN | MIDI | |
| IO8 | Mains | in | IEC | mains power | 100–240 V |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | DSP | Analog Devices **ADSP-21261** SHARC, marked `ADSP-21261 SKSTZ150`: 150 MHz, 144-lead LQFP (20 × 20 mm), commercial temperature range, lead-free; third-generation SHARC, 32-bit floating point | reported ([Gel TV's repair video](https://www.youtube.com/watch?v=ZhZ46HVf6Nw), showing the board: the marking); documented ([ADSP-21261 datasheet](https://www.analog.com/en/products/adsp-21261.html): what the part number means) |
| H2 | Host processor | none seen on the top side: MIDI, panel and audio presumably all on the ADSP-21261 | inferred |
| H3 | On-chip memory | the ADSP-21261's own RAM, and 3 Mbit of mask ROM programmed by Analog Devices (boot kernel and libraries), not writable in the field | documented ([ADSP-21261 datasheet](https://www.analog.com/en/products/adsp-21261.html)) |
| H4 | Program memory | external, loaded at reset (see [boot-and-firmware.md](https://wiki.jamtronix.com/fbq2496/boot-and-firmware/index.md)); the chip was not seen | documented (the DSP's boot modes); inferred (that it is underneath the board) |
| H5 | Converters | 24-bit, 96 kHz; one stereo codec, reported to be a Cirrus Logic **CS4272** (24-bit ADC and DAC, up to 192 kHz, I²S audio, SPI or I²C control) | documented (24-bit / 96 kHz, user manual); reported ([gearspace](https://gearspace.com/threads/audio-interfaces-and-their-ad-da-chips-listed.542009/page-22): the CS4272) |
| H6 | Audio I/O | two balanced inputs and two balanced outputs, each a combined XLR and ¼" TRS jack; input level switch −10 dBV / +4 dBu | documented |
| H7 | Bypass | relay hard bypass, by BYPASS and when the power fails | documented |
| H8 | Display | a three-digit numeric LED display, unit LEDs (Hz, kHz, min, 1/60, dB, MIDI), a status display of filter LEDs, eight-LED level meters per channel | documented |
| H9 | Controls | 12 buttons, one endless wheel, POWER | documented |
| H10 | MIDI | DIN in, out and thru, opto-isolated input | documented |
| H11 | Power | internal mains supply, 100–240 V, about 10 W | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | IC1: ADSP-21261 | DSP; presumably the only processor | — | reported ([Gel TV's repair video](https://www.youtube.com/watch?v=ZhZ46HVf6Nw), showing the board); inferred (the only processor) |
| C2 | CS4272 | stereo codec (ADC and DAC) | — | reported ([gearspace](https://gearspace.com/threads/audio-interfaces-and-their-ad-da-chips-listed.542009/page-22)); not visible on the top side |
| C3 | boot memory | the program store; an SPI serial flash or EEPROM, or a parallel EPROM | — | inferred (from the DSP's boot modes); not visible on the top side |
| C4 | Q1, Q2: two crystal cans | clocks: presumably the DSP's and the audio master clock | — | reported ([Gel TV's repair video](https://www.youtube.com/watch?v=ZhZ46HVf6Nw), showing the board: two cans); inferred (which is which) |
| C5 | K1, K2: Bestar BT-5S | 5 V relays, one per channel: the hard bypass | — | reported ([Gel TV's repair video](https://www.youtube.com/watch?v=ZhZ46HVf6Nw), showing the board); inferred (one per channel) |
| C6 | IC2 | a small SOT-23 part; unidentified (a reference, regulator or amplifier, by its size) | — | reported (the package); inferred |
| C7 | "R1" footprint by IC1 | an unpopulated 2 × 4 pad array beside the DSP: possibly the SHARC's JTAG emulator header, left off | — | reported (the pads); inferred (JTAG) |

Also on the top side: the combined XLR / ¼" jacks X3–X6, switches SW1 and SW2, inter-board headers X10–X13 [reported
([Gel TV's repair video](https://www.youtube.com/watch?v=ZhZ46HVf6Nw), showing the board)].

The likely signal path: balanced input, input buffer, codec ADC, DSP, codec DAC, output buffer, balanced output,
with the relays able to join each input straight to its output [inferred].

Compared with the [DEQ2496](https://wiki.jamtronix.com/deq2496/hardware/index.md): that unit (V2) has a Blackfin host and two ADSP-21065L SHARCs,
and AKM converters; the [REV2496](https://wiki.jamtronix.com/rev2496/hardware/index.md) has an ARM controller, one ADSP-21161N and a CS4272. The
FBQ2496 shares the CS4272 (reported) with the REV2496 but uses a later SHARC than either.

## Memory map

Not known: no firmware has been read and no schematic found. The ADSP-21261's own internal memory and I/O map is in
its datasheet and hardware reference.

## Sources

[Gel TV's repair video](https://www.youtube.com/watch?v=ZhZ46HVf6Nw) (top side of the board), the [ADSP-21261 datasheet](https://www.analog.com/en/products/adsp-21261.html),
the [gearspace thread](https://gearspace.com/threads/audio-interfaces-and-their-ad-da-chips-listed.542009/page-22) for the
codec, and Behringer's user manual ([sources.md](https://wiki.jamtronix.com/fbq2496/sources/index.md)).
