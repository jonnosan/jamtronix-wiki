# Drumulator: documented MIDI implementation

**None: the Drumulator was built without MIDI** (documented: [E-mu, Drumulator service manual](https://manuals.fdiskc.com/tree/EMU/EMU%20Drumulator%20Service%20Manual.pdf)).
E-mu did document a serial control mode for computers, which every unit has; it is restated here with the other control sockets.

## Sources

E-mu, Drumulator service manual, version 1.0, 11 April 1983, with the "External Computer Interface Specifications",
revision 0 of 19 May 1983 ([manuals.fdiskc.com](https://manuals.fdiskc.com/tree/EMU/EMU%20Drumulator%20Service%20Manual.pdf);
[Internet Archive](https://archive.org/details/emu-drumulator-service-manual)). Details in [sources.md](https://wiki.jamtronix.com/drumulator/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Entering | hold EXT CLOCK (the display shows EC and a number) and press RUN/STOP; every light goes out | documented |
| N2 | Leaving | ENTER | documented |
| N3 | Wiring | the computer's serial output (RS-232 pin 2) to the CLK/CASS IN jack, ground to its shield; nothing goes back | documented |
| N4 | Format | 9,600 baud, 8 data bits, then two stop bits (or parity and one stop bit), because the CPU plays the sound in that gap | documented |
| N5 | First byte | may give a wrong sound; send a test byte first | documented |
| N6 | Byte | high four bits: level 0–15; low four bits: the sound | documented |

## Messages

### Serial control bytes

| ID | Low four bits | Sound | Tag |
|---|---|---|---|
| R0 | `0` | clave | documented |
| R1 | `1` | cowbell | documented |
| R2 | `2` | claps | documented |
| R3 | `3` | open hi-hat | documented |
| R4 | `4` | closed hi-hat | documented |
| R5 | `5` | ride cymbal | documented |
| R6 | `6` | bass drum | documented |
| R7 | `7` | snare drum | documented |
| R8 | `8` | rim shot | documented |
| R9 | `9` | high tom | documented |
| R10 | `A` | mid tom | documented |
| R11 | `B` | low tom | documented |
| R12 | `C` | metronome click (level ignored; about 2 ms, not retriggerable meanwhile) | documented |
| R13 | `D`–`F` | ignored | documented |

E-mu's example: `37` plays the snare at level 3, `AB` the low tom at level 10, `0C` a click (documented). The codes
match the order in the manual's table, which prints the sounds without their hex digits; the example bytes confirm three of them (inferred).

### Other sockets

| ID | Socket | Signal | Tag |
|---|---|---|---|
| S1 | CLK/CASS IN | cassette data in cassette mode; with EXTERNAL CLOCK on, a clock at 24 a quarter note or a multiple, divided by the number set while EXTERNAL CLOCK is held (2 for 48, 4 for 96, larger for audio-rate clocks) | documented |
| S2 | CLK/CASS OUT | cassette data, or 24 a quarter note while running (its own sync track for tape) | documented |
| S3 | MET/TRIG out | the metronome in segment mode; in song mode, trigger pulse trains programmed into the song (eighths, sixteenths, thirty-seconds or triplets) | documented |
| S4 | GATE A–D | +5 V pulses play the sounds assigned to play buttons A–D; threshold 1.5 V. E-mu's Pad Programmer, four piezo pads with sensitivity trimmers and 5 V gate outputs, plugs in here | documented |
| S5 | RUN/STOP, REPEAT footswitches | start and stop; leave a repeat loop, or step to the next song when stopped | documented |

## Where the unit differs from the documents

Nothing was tried on a unit. In OS 3.00 the EXT CLOCK + RUN/STOP mode (entered at `0x1749`) reads MIDI, not E-mu's 9,600-baud
bytes: the program samples the input line every 32 µs, one MIDI bit, and takes note-on messages on the chosen channel
(reported: [Lemus firmware notes](https://github.com/lemus-dev/lemus/blob/main/machines/drumulator/docs/firmware.md)). The same entry keys and the same ENTER to leave make it the documented mode
re-timed (inferred); whether P3.00 still accepts the 9,600-baud bytes as well is not known. Our read of OS 3.00 covered
its reset and boot, not this mode (code). An [Electronic Soundmaker survey of May 1984](https://www.muzines.co.uk/articles/d-is-for-drum/3314) describes the clock out
as six pulses a quarter note (reported); E-mu's specification says 24 (documented). The [DMX's Revision 4 addendum](https://www.electrongate.com/dmxfiles/DMX_MIDI_addendum.pdf)
lists the Drumulator as following MIDI clock, which only a retrofitted unit could (documented there; inferred).
