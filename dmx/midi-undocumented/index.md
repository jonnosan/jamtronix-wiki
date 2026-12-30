# DMX: undocumented MIDI

## Summary

None found. Early units have no MIDI at all (documented). Revision 4's MIDI is described by Oberheim only as
functions ([addendum](https://www.electrongate.com/dmxfiles/DMX_MIDI_addendum.pdf)): the SysEx used for its sequence, song and memory dumps has
no published layout, and no one is reported to have decoded it. The firmware that has been read (1.00, 2.21 and the
diagnostic EPROM) is all pre-MIDI: it has no serial-port code at all (code). The Revision 4 image, which would hold
the SysEx handler, has not been found.

**No remote panel** in the read builds: the display is written through `OUT` ports `00`–`0F` and can't be read back,
and with no MIDI there is no way to press a key from outside (code).

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | sequence, song and whole-memory dumps | SysEx; header, maker ID and packing not published | documented (that they exist); layout not found |
| U2 | Kenton retrofit set-up | the [Kenton DMX MIDI interface](https://www.manualsdir.com/manuals/697116/kenton-dmx-oberheim.html) has a red button for set-up (short press), note mapping (held about six seconds) and a factory reset (held at power-on); its manual says the button can also be pressed by a MIDI message, given on a page not seen here | reported ([Kenton manual, manualsdir.com](https://www.manualsdir.com/manuals/697116/kenton-dmx-oberheim.html)) |
| U3 | Kenton retrofit defaults | receive and transmit channel 10, omni off, clock and start/stop on both ways; clock modes 0–4 choose MIDI clock in and out and tape-sync reading; MIDI Continue can count as Start or be ignored | reported ([Kenton manual, manualsdir.com](https://www.manualsdir.com/manuals/697116/kenton-dmx-oberheim.html)) |
| U4 | Electrongate MIDI board | notes in and out, SysEx sequence dumps, clock, song select, start, stop; described as functionally the same as Oberheim's factory upgrade, so it presumably runs Revision 4 software (inferred) | reported ([Electrongate, DMX MIDI upgrade](https://www.electrongate.com/dmxfiles/dmxmidiupgrade.html)) |

## How it was found

From Oberheim's Revision 4 addendum and the retrofit makers' pages, and a read of the 1.00, 2.21 and diagnostic images in Ghidra (code; [boot-and-firmware.md](https://wiki.jamtronix.com/dmx/boot-and-firmware/index.md#what-has-been-read)). Nothing was sent to a unit.

## Open questions

| ID | Question |
|---|---|
| Q1 | The SysEx header and layout of the Revision 4 dumps; whether a dump request message exists |
| Q2 | Whether Revision 4 obeys received Omni On/Off messages, Song Position or Continue |
| Q3 | Whether Revision 4 answers anything to an unknown SysEx, and whether its MIDI handler has more than the addendum lists |
| Q4 | Which MIDI message presses the [Kenton interface](https://www.manualsdir.com/manuals/697116/kenton-dmx-oberheim.html)'s set-up button |
