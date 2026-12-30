# Roland JV-880 and JV-1080: undocumented MIDI

Everything the firmware accepts or sends that no Roland document read here describes. The JV-1080's 1.02 program ROM
was read for this folder; the JV-880's 1.01 is read in [its own folder](https://wiki.jamtronix.com/jv-880/midi-undocumented/index.md). Nothing was
tried on a unit.

## Summary

None found in the JV-1080's 1.02 code. The documented frame is `F0 41 dev 6A`, RQ1 `11` or DT1 `12`, address, data,
checksum, `F7` (documented); the SysEx receiver (`0x0A0155E8`) sums the body and checks the 7-bit total at `F7`, as the
documented checksum works (code). Its header and model checks were not traced byte by byte. The channel messages go through a
control-change router (`0x0A011498`) that handles Hold, Portamento, Sostenuto, Soft and Hold 2 (code). No message
reads the screen or presses a key: the LCD is only written and the panel is scanned by the CPU, and nothing in the
receive path reaches either (code). The documented RQ1/DT1 map is the remote editor. The image also names other
Roland models in its text (JV-990, JV-80, JD-800, JD-990); whether the receiver takes their model bytes was not
traced.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | none found | | — |

## How it was found

By reading the 1.02 program ROM in Ghidra at `0x0A000000` ([J1](https://wiki.jamtronix.com/jv-1080/boot-and-firmware/index.md#J1)): the main loop
(`0x0A021264`), the SysEx receiver (`0x0A0155E8`) and the control-change router (`0x0A011498`), and the screen texts of
bulk transfer (receiving, transmitting, checksum and data errors, write protect, buffer full), checked against Roland's
MIDI implementation before anything was called undocumented. The dispatch was examined, not proven byte by byte, and
the CPU's internal ROM, which may hold part of the MIDI code, was not in the dump.

## Open questions

| ID | Question |
|---|---|
| Q1 | What the DT1 handler does with addresses outside the published map: ignored, or written through to RAM |
| Q2 | Whether the JV-880's test mode (EDIT + COMPARE) or the JV-1080's answers anything over MIDI in its MIDI test |
| Q3 | Whether either sends an identity reply to the universal inquiry (`F0 7E 7F 06 01 F7`); the documents list none |
| Q4 | Whether the JV-1080's GM mode accepts the GS reset or other GS messages beyond scale tune |
| Q5 | Whether the JV-1080's receiver takes the model bytes of the other models its text names (JV-990, JV-80, JD-800, JD-990) |
