# TC-Helicon VoicePrism Plus: boot and firmware

From TC's [VoicePrism upgrade guide](https://web.archive.org/web/2024/https://service-tcgroup.tcelectronic.com/files/Tech_Service/VoicePrism/Guides/How-To-Upgrade.pdf),
from TC's service site, and the [VoicePrism Plus manual supplement](https://web.archive.org/web/20110617100829/http://www.tc-helicon.com:80/download/manuals/voiceprismplus/VoicePrismPlus_11.pdf).
Nothing was tried on a unit.

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Host program | the main unit's flash, which the clear-flash file erases | file `VPxxx`, named for the version; no version numbers found in the public sources | documented |
| V2 | VoiceCraft card software | on the card; where not stated | shown on the Version page beside the host's | documented (manual supplement) |
| V3 | ADSP-2181 program | not stated | not stated; not updated in TC's procedure | not known |
| V4 | Demo audio | very probably the audio ROM the self test checks | — | inferred |

The update files are SysEx files named for the version; TC did not publish their format, and none was read here.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | The unit comes up with the last settings and preset | documented |
| B2 | After an interrupted update with the old program still in the flash, it comes up as usual; with the flash erased, nothing happens at power-on until a program is sent | documented (upgrade guide) |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **Left arrow + Preview + Store**, held within three seconds of power-on until the screen fills | built-in self test: LCD patterns, then pass or fail for the FPGA, address bus, flash, audio ROM, bit bus, RAM, EEPROM and 2181 DSP; then a manual stage for the LEDs, soft knobs, wheel and level knobs. Will not start with a cable in any MIDI jack. Leave by switching off | not stated | documented |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | **Owner**: Utility, Version page (note the version), then the Upgrade page to its right; enter the three-letter code; soft knob 1, EXECUTE; confirm twice. The screen shows that the upload may start | documented |
| U2 | **Technician**: send the internal `Upload` SysEx file instead; every unit chained by MIDI Thru goes to the upload screen, with no code | documented |
| U3 | Send the `ClearFlash` file and wait at least 10 seconds: it erases the program flash, the user presets and the preferences | documented |
| U4 | Send the version file, with a pause of about 60 ms after each F7 (MIDI-OX's SysEx setting); the unit restarts when it ends; check the Version page | documented |
| U5 | **Recovery**: after a power cut or an error, switch off and on; if the old program is still there, start again; if nothing comes up, send `ClearFlash` again and carry on from U3. The loader therefore survives an erase | documented; the survival inferred |
| U6 | The owner's code is a fixed three-letter code, printed in TC's guide; it is the same for every unit there | documented |
| U7 | The VoiceCraft card's software has its own version; how it is updated is not in the public sources | documented (the version); not known (the route) |

## Open questions

| ID | Question |
|---|---|
| Q1 | The update file format, and whether it carries a checksum or a signature |
| Q2 | Where the MIDI loader lives, and whether it can itself be rewritten |
| Q3 | The host processor, its clock, and the flash parts and sizes |
| Q4 | Whether the ADSP-2181's program can be changed by any update |
| Q5 | The released versions, and what changed in each |
| Q6 | How the VoiceCraft card's software is updated, and which DSP it runs on |
