# MidiSizer MidiGAL: boot and firmware

## Firmware images

| ID | Point | Tag |
|---|---|---|
| B1 | Firmware ships as SysEx update files (zips) on midisizer.com: for example [midiarp_114](https://midisizer.com/wp-content/uploads/2026/04/midiarp_114.zip), [midiseq_116](https://midisizer.com/wp-content/uploads/2025/12/midiseq_116.zip), [midiclock_121](https://midisizer.com/wp-content/uploads/2025/11/midiclock_121.zip); the [MidiGAL page](https://midisizer.com/midigal/) also lists mididsp_120, midisync_124, midiscale_110, midigrids_101, midilfo_101 and midigal_112 (a test firmware) | documented |
| B2 | Each MidiSizer firmware also comes as a `_pal` file for units whose boot loader is the MIDIpal one | documented |
| B3 | Source published: the test firmware (`midigal_src.zip`, offered as a base for new firmware) and [kvitekp/midigrids](https://github.com/kvitekp/midigrids). The other MidiSizer apps are closed. No licence is stated | documented |
| B4 | The stock MIDIpal firmware and its source: [pichenettes/midipal](https://github.com/pichenettes/midipal) (built on [pichenettes/avril](https://github.com/pichenettes/avril)); custom builds are turned into update files with that repository's `tools/hex2sysex/hex2sysex.py` | documented; reported (use for the MidiGAL) |

## Boot sequence

| ID | Held at power-on | What happens | Tag |
|---|---|---|---|
| K1 | nothing | the last firmware runs its last app | documented |
| K2 | the encoder | **boot loader**: the LEDs blink in turn, then MIDI IN waits for an update | documented |
| K3 | the switch | MidiSizer firmware: settings back to their defaults | documented (MidiSizer's update notes) |

On the MIDIpal firmware the version is shown at the end of the app list, and `!reset!` there restores factory
settings (documented, MIDIpal manual).

## Firmware update

| ID | Point | Tag |
|---|---|---|
| U1 | Enter K2, then send the SysEx update to MIDI IN (MIDIpal updates are up to 256 packets, about a minute; a broken transfer can be restarted; the unit boots the new firmware after the last packet) | documented (MIDIpal manual) |
| U2 | Leave 150–250 ms between packets | documented (MIDIpal manual: 250 ms or more); reported (MidiGAL owners) |
| U3 | A [Web MIDI updater](https://www.kvitek.com/midisizer/midigal) (Chrome, Edge, Firefox) sends the files | documented |
| U4 | **Two boot loaders** with different manufacturer IDs; some units refuse stock MIDIpal files, and need the `_pal` or MidiGAL-patched images | documented |
| U5 | The boot loader sits in the AVR boot section and is not rewritten by an update, so a failed transfer is recovered by entering K2 again; an ISP header recovers anything else | inferred (AVR boot-section design; the ISP header is documented) |

## Open questions

| ID | Question |
|---|---|
| Q1 | The MidiSizer boot loader's manufacturer ID, packet format and size |
| Q2 | Whether that boot loader can be replaced over MIDI, or only by ISP |
| Q3 | How MidiSizer's applications and boot loader divide the flash |
