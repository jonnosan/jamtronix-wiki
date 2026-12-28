# Alesis MidiVerb 4: file and filesystem formats

What user data the MidiVerb 4 stores and how. The SysEx messages are in [midi-documented.md](https://wiki.jamtronix.com/midiverb-4/midi-documented/index.md).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Battery-backed RAM | 128 user programs, the program change table, the Utility settings | the panel; SysEx | documented (what is kept); battery inferred |
| M2 | Program ROM | 128 preset programs (Preset 00 is a bypass program) | the panel; program change | documented |
| M3 | SysEx | system info, table, edit buffer, all user programs, one program | Utility page 6; requests | documented |

## Formats

### Program data block (42 bytes on the wire)

| ID | Bytes | Field | Values | Tag |
|---|---|---|---|---|
| P1 | 1 | reserved | always 0 | documented |
| P2 | 1 | configuration | 0–31 | documented |
| P3 | 8 | name | 8 characters | documented |
| P4 | 32 | 16 parameters | each 8 bits, sent as two nibbles, high first | documented |

The block sizes add up with the message sizes Alesis gives (edit buffer 50 bytes, one program 51, all 128 programs
5384), so the reserved, configuration and name bytes are sent unpacked (inferred). What each parameter means per
configuration is not published ([midi-undocumented.md](https://wiki.jamtronix.com/midiverb-4/midi-undocumented/index.md#X1)).

### System info (14 data bytes)

| ID | Field | Values | Tag |
|---|---|---|---|
| Y1 | input volume stereo, ch 1, ch 2 | 0–100 each | documented |
| Y2 | output volume stereo, ch 1, ch 2 | 0–100 each | documented |
| Y3 | modulator X: source, amplitude high and low nibble | source 0–123; amplitude offset binary 0–198 | documented |
| Y4 | modulator Y: the same | | documented |
| Y5 | footswitch mode | advance, bypass, control | documented |
| Y6 | system status | bit 0 thru, 1 omni, 2 bypassed, 3 cascade, 4 comparing, 5 not to be altered, 6 edited | documented |

### Program change table

128 entries, one byte each, nibble-packed into 256: 0–127 a preset program, 128–255 a user program (documented).
