# Access Virus TI: undocumented MIDI

## Summary

The OS 5.1.7.00 update package was read. It holds the DSP programs but no code for the control microcontroller, which
is where MIDI and SysEx are handled, so the command surface below is from [Gearmulator](https://github.com/dsp56300/gearmulator)'s
reimplementation of that MCU and from [redconfetti/access-virus-ti-sysex](https://github.com/redconfetti/access-virus-ti-sysex),
not from Access's MCU code. The TI adds two parameter pages, live-edit bytes, unnamed control parameters, a block of
TI-only globals and messages from the DSP to the host; its stock protocol has no remote panel.

## Messages

All in the frame `F0 00 20 33 01 dd … F7` ([N1](https://wiki.jamtronix.com/virus-ti/midi-documented/index.md#N1)).

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | `6E`, `6F` | two extended parameter pages beside the documented ones, in the same form: page, part, parameter, value ([W3](https://wiki.jamtronix.com/virus-ti/midi-documented/index.md#W3)); the classic models' code does not take them ([virus X6](https://wiki.jamtronix.com/virus/midi-undocumented/index.md#X6)) | reported ([Gearmulator](https://github.com/dsp56300/gearmulator)) |
| X2 | `74`, `75`, `79`, `61` | live-edit message bytes | reported ([redconfetti/access-virus-ti-sysex](https://github.com/redconfetti/access-virus-ti-sysex)) |
| X3 | control parameters 26–29, 53, 54 | present but unnamed | reported ([Gearmulator](https://github.com/dsp56300/gearmulator)) |
| X4 | TI-only globals | a block of globals the classic models lack: DSP clock, Logo Groove, the random-patch generator, LED ratios | reported ([Gearmulator](https://github.com/dsp56300/gearmulator)) |
| X5 | DSP to host | USB-MIDI packets, with the markers `F40000` and `7F0000` at boot and `F50000` for status | reported ([Gearmulator](https://github.com/dsp56300/gearmulator)) |
| X6 | `F400F4` | the DSP's back-channel asking for a preset to be upgraded to the current format | reported ([Gearmulator](https://github.com/dsp56300/gearmulator)) |

### Standing hunts

| ID | Prize | Result | Tag |
|---|---|---|---|
| H1 | Factory, test or service mode | not determinable from this image: it would be in the control MCU's OS, which the package doesn't carry. Nothing in the image points to one; the factory sounds named TESTPAGE, Secret and DubTest are patch names, not a mode. [redconfetti/access-virus-ti-sysex](https://github.com/redconfetti/access-virus-ti-sysex)'s work on the MCU shows none | code (the image); reported ([redconfetti/access-virus-ti-sysex](https://github.com/redconfetti/access-virus-ti-sysex)) |
| H2 | Remote panel | absent from the stock protocol, both halves, as far as the DSP image and the reimplemented control MCU show; a hidden message in Access's own MCU code, which was not read, can't be ruled out. No message returns the display: the package's 43 display images are write-only splash screens for the updater, 128 × 40 at one bit a pixel, and the synth-state dump `09` is [Gearmulator](https://github.com/dsp56300/gearmulator)'s own extension, not the unit's; the panel LEDs look to be dimmed by DSP timers (inferred from the timer set-up and the LED brightness parameters; no LED routine was pinned down). No message presses a key: the editor drives the synth by parameter messages | code (the display images); reported ([Gearmulator](https://github.com/dsp56300/gearmulator): the `09` dump, the editor's messages); the LEDs inferred |
| H3 | Other undocumented functions | present: [X1](#X1)–[X6](#X6) | reported ([Gearmulator](https://github.com/dsp56300/gearmulator), [redconfetti/access-virus-ti-sysex](https://github.com/redconfetti/access-virus-ti-sysex)) |

## How it was found

The update package was unpacked and its DSP programs disassembled ([boot-and-firmware.md](https://wiki.jamtronix.com/virus-ti/boot-and-firmware/index.md#T1)).
The MIDI surface was taken from [Gearmulator](https://github.com/dsp56300/gearmulator)'s OsTIrus and
[redconfetti/access-virus-ti-sysex](https://github.com/redconfetti/access-virus-ti-sysex), since the code that handles it
is not in the package. No unit was tried.

## Open questions

| ID | Question |
|---|---|
| Q1 | What the extended pages `6E` and `6F` and the unnamed control parameters ([X3](#X3)) do, read from the control MCU's own code |
| Q2 | Whether the control MCU has a factory or test mode ([H1](#H1)), or a message beyond the reimplemented set that reads the display or presses a key; its flash is not in the update package. The classic models' 8051 OS has power-on knob and key tests ([virus K3](https://wiki.jamtronix.com/virus/boot-and-firmware/index.md#K3)), a lead for the TI's control MCU (inferred) |
| Q3 | Whether the TI answers a Universal Identity Request |
