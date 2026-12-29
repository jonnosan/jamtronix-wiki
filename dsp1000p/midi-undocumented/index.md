# Behringer DSP1000P: undocumented MIDI

Everything the firmware accepts or sends that the manual's chart does not describe (it marks SysEx ✕ both ways).
Read from the code; the four SysEx replies were then **confirmed on a unit** (19 Dec 2026). The dump's load-back
has not been tried.

## Summary

- An undocumented **SysEx command set** — `F0 00 20 32 dd 07 cc F7`, eight bytes from `F0` to `F7`, no arguments
  — with four commands: `40` identify, `44` read the two level meters, `45` read the state, `4F` dump the whole
  unit [code].
- `4F` is a **whole-unit backup on request**, needing no panel action [code].
- `44` reads the **two level meters live** (the values behind the front-panel L/R ladders). Every DSP program meters its **inputs**, not its outputs ([hardware.md](https://wiki.jamtronix.com/dsp1000p/hardware/index.md#what-the-dsp-programs-do)) [code].
- Every SysEx **command** is a query the unit answers; none writes a setting, presses a key or reads the panel
  [code]. Our [firmware 2.0](https://wiki.jamtronix.com/dsp1000p/firmware-2.0/index.md) adds a command `48`, a monitor that does all three, and our [VP303 3.03](https://wiki.jamtronix.com/dsp1000p/vp303-3.03/index.md), which replaces the program, has one under the same command. But a `4F` dump **can be loaded back**: the panel's dump-receive mode (MIDI page `d` = 1, then STORE)
  takes exactly that stream, from any unit once its device byte is `7F` ([below](#loading-a-dump-back)). Presets can also be restored one at a
  time as CCs ([midi-documented.md](https://wiki.jamtronix.com/dsp1000p/midi-documented/index.md#backing-up-and-restoring-presets-as-ccs)).

## Messages

Frame: `F0 00 20 32 dd 07 cc F7`. `00 20 32` is Behringer; **`07` is the DSP1000P's model byte** (the DSP2024P's
is `10`). `dd` is the device byte: low nibble = MIDI channel − 1, **bit 5 set = any channel**, **bit 6 set = any
model**, so `7F` reaches any unit. Replies carry the unit's own channel − 1 as `dd` and the same model byte `07`
[code]. The reply's multi-byte payloads are packed 7 data bytes into 8 (a continuous MSB-first bitstream) [code].

| ID | Send | Reply | Function | Tag |
|---|---|---|---|---|
| X1 | `F0 00 20 32 7F 07 40 F7` | `F0 00 20 32 dd 07 00 01 01 F7` | **identify**: subcommand `00`, then `01 01` — likely a version/revision (the power-on display shows "1.0", the label says REV 1.0a) | code; measured 19 Dec 2026 (reply `00 01 01`); the meaning inferred |
| X2 | `F0 00 20 32 7F 07 45 F7` | `F0 00 20 32 dd 07 05 aa bb F7` | **read the state** (fields below) | code; measured 19 Dec 2026 |
| X3 | `F0 00 20 32 7F 07 44 F7` | `F0 00 20 32 dd 07 04` + 8 bytes `F7` | **read the two level meters** (input level, see above): the DSP words at 0xFA and 0xFB, packed, then three zero pad bytes. These are the same two values that drive the front-panel L/R LED ladders (the panel meter update reads the same two addresses) | code; measured 19 Dec 2026 |
| X4 | `F0 00 20 32 7F 07 4F F7` | `F0 00 20 32 dd 07 0F` + 1,176 bytes `F7` (1,184 in all) | **dump the whole unit**: the 1 KB serial EEPROM (all 100 presets and the settings) as **147 blocks of 7 bytes packed into 8**, the last block ending with the ASCII marker `AllOK`. The panel's MIDI page `d` = 2 sends the same thing, and page `d` = 1 loads it back | code; measured 19 Dec 2026 (1,184 bytes, unpacking to 1,029 bytes ending `AllOK`) |

### The `45` state reply fields

`aa` and `bb` are two bytes read from the firmware's flags [code]:

| ID | Field | Meaning | Tag |
|---|---|---|---|
| F1 | `aa` bit 0 | IN/OUT (bypass) active (the flag inverted) | code |
| F2 | `aa` bit 1 | Mix mode (the flag inverted) | code |
| F3 | `bb` bit 5 | store enable (MIDI page `S`: CC 28 may store; off at power-on) | code |
| F4 | `bb` bit 4 | Omni on | code |
| F5 | `bb` bits 3–2 | program-change mode (0 off, 1 rx, 2 tx, 3 both) | code |
| F6 | `bb` bits 1–0 | controller mode (0 off, 1 rx, 2 tx, 3 both) | code |

## Loading a dump back

The receive half is not a SysEx command: it is started on the panel, MIDI page `d` = 1 then STORE (the manual's
"receive" mode). Read from the code, untested on a unit:

| ID | Step | What the firmware does | Tag |
|---|---|---|---|
| R1 | arm | mutes the audio, lights both level ladders and animates the display while it waits; a key press now restarts the unit and writes nothing | code |
| R2 | header | waits for `F0 00 20 32 dd 07 0F` — the `4F` reply's header. A dump whose `dd` names another MIDI channel is ignored, unless Omni is on or `dd` has bit 5 set. **So change `dd` to `7F` and a dump from any DSP1000P loads** | code; run in an emulator, 23 Dec 2026 |
| R3 | data | takes the 147 packed blocks, unpacks each 8 bytes back into 7 and parks the data in the DSP's memory (the CPU has only 256 bytes of RAM; the DSP is given a small buffer program for the purpose) | code |
| R4 | errors | a status byte inside a block: `F0` starts the receive again, anything else shows an error and waits for a new dump | code |
| R5 | end | on `F7`, writes all 1 KB to the EEPROM and restarts the unit. **No checksum** is checked, and the `AllOK` marker is not looked at | code |

So the pair is: `4F` (or page `d` = 2) to back up, page `d` = 1 + STORE then play the dump back to restore.

## How it was found

The 32 KB program EPROM was dumped and the **data lines D3 and D4 un-crossed** (the board swaps those two bits
between the EPROM and the CPU; swapping them back gives plain 8051 code — see [hardware.md](https://wiki.jamtronix.com/dsp1000p/hardware/index.md)), then
decompiled in Ghidra with its 8051 processor. The MIDI input runs through a UART interrupt into a 16-byte ring;
the main loop dispatches by status nibble, and the `Fn` branch is the SysEx parser. That parser compares the
command byte against exactly `40`, `45`, `44` and `4F` and builds each reply; `44`'s DSP reads and `4F`'s EEPROM
read and packing were followed, and the device-byte wildcard bits read off the receive state machine. The dump
receive is not reached from the SysEx parser at all: it is the panel handler for page `d` (found through the
panel's state × key table), and its unpacker is reached by a jump rather than a call, so a search for callers of
a 7→8 unpacker finds nothing — a pitfall worth knowing on this firmware.

The four requests were then sent to a unit (19 Dec 2026): each reply came back as the code says. The unit runs
our [firmware 2.0](https://wiki.jamtronix.com/dsp1000p/firmware-2.0/index.md), whose parser hook passes these five-byte frames to the stock code unchanged.

**Practical**: the unit answers SysEx only while its MIDI channel (menu page `c`) is a number. With channel `-`
(MIDI off) it answers nothing, not even `7F` [measured 19 Dec 2026].

## Open questions

- The scaling of the `44` meter words (not measured).
- The exact meaning of the `01 01` in the identify reply.
