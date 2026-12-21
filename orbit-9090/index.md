# E-mu Orbit 9090 ("The Dance Planet", V1 and V2)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | E-mu Systems (1996) |
| I2 | Model(s) covered | the Orbit 9090 (V1 firmware, 1996) and Orbit V2 (the 9095 EPROM upgrade, OS 2.00, 1997, same hardware and samples). The Planet Phatt and Carnaval are reported to be the same hardware with other OS and sample ROMs [reported], so the hardware notes should apply to them |
| I3 | Firmware studied | **OS V2.00** ("1997 E-mu v2.00"). All firmware addresses in this folder are for that build |
| I4 | Units examined | one Orbit running V2.00 (version reply read over MIDI). Its documented SysEx was used on 5 Dec 2026 and later; the undocumented remote panel was tried on 10 Dec 2026 |
| I5 | Findings as of | 15 Dec 2026 |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete: E-mu's own MIDI specification in the V2 manual, plus every documented message's handler read in the code | [midi-documented.md](midi-documented.md) |
| S2 | Undocumented MIDI | the whole image read: three undocumented commands (the screen dump and switch press tried on a unit); no hidden parameter, RPN or NRPN | [midi-undocumented.md](midi-undocumented.md) |
| S3 | Hardware and memory map | I/O, both sound chips and the RAM layout from the code; chips from a board photo; no schematic or service manual found | [hardware.md](hardware.md) |
| S4 | Boot and firmware update | the boot (RAM probe, settings check), the factory values, the ROM checksum and the hidden diagnostics menu, from the code (untried); updates are EPROM swaps | [boot-and-firmware.md](boot-and-firmware.md) |
| S5 | File and filesystem formats | the stored records; dumped over SysEx, no filesystem | [file-formats.md](file-formats.md) |
| S6 | Menu map | complete for the main screen, both menus and Beats (80 screens), from the code, and all but Beats walked on a unit; **a script can navigate the main screen and both menus** | [menu-map.md](menu-map.md) |

## Main findings

1. **A remote front panel in stock OS 2.00**: `F0 18 0A dd 17 F7` returns the 2 × 16 LCD's 32 characters, the cursor
   position and the LED state; `F0 18 0A dd 19 0s F7` presses Master, Edit, Enter, the Cursor button or turns the data
   wheel one step. The whole Master and Edit menus can be driven from a computer [measured 10 Dec 2026: screen dump and
   Cursor presses]. It is the protocol E-mu [documented for the screenless Proteus SoundEngine Music Module](https://dosdays.co.uk/media/e-mu/Proteus%20technical.txt) (product
   `04`), which the Orbit inherited without it appearing in its own manual [documented for the SoundEngine; code].
2. **Master volume over SysEx**: `F0 18 0A dd 14 vv F7` sets it (one raw byte), `F0 18 0A dd 16 F7` asks for it [code].
3. **Nothing else hidden**: the command table's other 31 slots are ignored, every parameter number the OS accepts is
   in the manual, there is no RPN or NRPN handling, and the only universal message is the documented MIDI Tuning
   Standard dump [code].
4. **Documented messages, more exactly than the manual**: `03` takes any number of parameter/value groups in one
   message; the preset-dump checksum is not checked; out-of-range values are clamped; with Global Tempo at a BPM,
   incoming MIDI clock is dropped; Continue and Song Position are ignored [code]. Details in
   [midi-documented.md](midi-documented.md).
5. **Beats MIDI Out sends everything on channel 16, and sends pan as CC 16, not CC 10**; the Orbit never sends
   clock, Start or Stop [code].
6. **Beats data**: the beat patterns are ROM only; RAM holds each beat's tempo, X-Factor and preset, and 28 Songs
   whose layout and event codes are decoded. **The OS holds 28 factory Songs** and restores them on a settings
   reset [code].
7. **The Beats screen can't be reached remotely**: only the physical Master + Edit chord opens it, so MIDI Start/Stop
   and Song Select for Beats need a hand on the panel first [code].
8. **A hidden diagnostics menu**, entered by holding two panel buttons at power-on, very probably both cursor buttons.
   Some of its tests wipe user memory [code; untried].
9. **Both sound chips located**: a sample-address chip at 0x800000 and a per-voice chip at 0xA00000 in two halves of
   16 voices [code; roles inferred].

## Sources

[sources.md](sources.md). Provenance tags are explained in the [top-level README](../README.md#provenance).


# Orbit 9090: documented MIDI implementation

What E-mu document in the Orbit V2 manual's MIDI chapter, restated in our own words. The last section lists where
the unit behaves differently from, or more specifically than, the manual.

## Sources

| ID | Document | Covers |
|---|---|---|
| A1 | E-mu, *Orbit V2 Operation Manual* (FI560 Rev. A, 1997), Chapter 7 "MIDI Specifications" (printed pp. 109–124) | the MIDI chart, channel messages, every SysEx command, the preset data format, the preset and global parameter lists |
| A2 | E-mu, *Orbit Operation Manual* (FI517 Rev. A, 1996) | the V1 firmware: banks 0–3, 55 beats, note 126/127 start/stop |
| A3 | MMA, MIDI Tuning Standard | the bulk tuning dump the Orbit accepts |

Full details and links in [sources.md](sources.md).

## Conventions

| ID | Item | Value |
|---|---|---|
| V1 | Header | `F0 18 0A dd cc … F7`: `18` = E-mu, `0A` = Orbit, `dd` = device ID 0–15 (Master menu, MIDI Mode page), `cc` = command |
| V2 | Proteus ID | the Orbit also answers product `04` (Proteus): it takes Proteus presets, filling the extra parameters with defaults and setting instruments to "None" |
| V3 | Numbers | parameter numbers and values are 14-bit two's complement, **low 7 bits first** |
| V4 | Edit buffer | one, for the current preset (the one on the main screen); changing preset discards edits |
| V5 | Running status | supported |

## Messages

### Channel messages (received; nothing is transmitted on channels except V2's Beats MIDI Out)

| ID | Message | Function |
|---|---|---|
| C1 | `8n` / `9n` | note off (release velocity ignored) / on (velocity 0 = off) |
| C2 | `An`, `Dn`, `En` | poly aftertouch, channel aftertouch, pitch bend |
| C3 | `Cn` | program change 0–127; through the per-channel Program → Preset map when the channel is on bank 0 |
| C4 | `Bn 00 00 20 bb` | bank select: V1 banks 0–3 (512 presets), V2 banks 0–4 (640: 0–1 user RAM, 2–4 ROM) |
| C5 | `Bn` 0–31 | four realtime controllers A–D, each assigned one CC number in the Master menu |
| C6 | `Bn` 64–79 | three footswitches, each assigned one CC number; ≥ 64 = on |
| C7 | `Bn 07`, `Bn 0A` | channel volume, pan (0 left, 64 centre, 127 right) |
| C8 | `Bn 78` / `79` / `7B` | All Sound Off / Reset All Controllers / All Notes Off (the last two ignored in Omni) |
| C9 | `Bn 7C`–`7F` | Omni/Mono/Poly mode messages, obeyed only if Mode Change is enabled; each forces all notes and controls off |
| C10 | V2: X-Factor and tempo up/down | each driven by a CC 0–31, channel pressure or the pitch wheel, on channel 16 only (any channel in Omni) |

### System messages

| ID | Message | Function |
|---|---|---|
| Y1 | F8 clock | received, for Beats (Global Tempo = Ext); see D5 |
| Y2 | FA / FC | start / stop Beats (and V2 Songs), only while the Beats screen is showing and Song Start/Stop is enabled |
| Y3 | F3 Song Select | while the Beats screen is showing: 0–99 = beat, 100–127 = Song (V2) |
| Y4 | Notes on channel 16 | V1: note 126 starts and 127 stops Beats. V2: assignable Start, Stop and Mute keys |
| Y5 | F2, F6, FE, FF; Local | not received |

### SysEx received (`F0 18 0A dd cc …`)

| ID | `cc` | Message | Function |
|---|---|---|---|
| S1 | `00` | `00 ll mm` | **preset data request**: one preset (0–639), or a rank of 64 (codes 1024–1033 = ranks 0–9), or a group (−1 bank 0 #64–127, −2 #0–63, −3 presets 0–255, −4 256–639) |
| S2 | `01` | `01 ll mm <136 words> cs` | **preset data**: 281 bytes; preset number, then each parameter from 0 upward as a 14-bit word; checksum = sum of the parameter bytes mod 128 |
| S3 | `02` | `02 pl pm` | parameter value request (reply T1) |
| S4 | `03` | `03 pl pm vl vm` | parameter value: sets a preset parameter of the current preset, or a global parameter |
| S5 | `04` / `05` | | user tuning table request / data (128 words in 1/64 semitones from key 0) |
| S6 | `06` / `07` | | program map request / data |
| S7 | `08` | | master settings request |
| S8 | `0A` | | **version request** (reply T2) |
| S9 | `0C` | | configuration request (reply T3) |
| S10 | `0E` / `12` | | instrument list / preset list request (replies T4, T5) |
| S11 | `30` / `31` | `30 ll mm` / `31 <beat, tempo, X, preset as 14-bit pairs>` | V2: user Beat data request / set |
| S12 | `32` / `33` | `32 ll mm` / `33 ll mm <80 bytes>` | V2: Song data request / set (Songs 0–27) |
| S13 | universal | `F0 7E dd 08 01 tt <name> <128 × 3 bytes> F7` | MIDI Tuning Standard bulk dump (program number and name ignored) |

### SysEx sent

| ID | Message | Form |
|---|---|---|
| T1 | parameter value | `F0 18 0A dd 03 pl pm vl vm F7` |
| T2 | version | `F0 18 0A dd 0B 02 r1 r2 r3 F7`: the revision as three ASCII digits (a decimal point after the first) |
| T3 | configuration | `F0 18 0A dd 0D pl pm s1 l1 m1 s2 l2 m2 F7`: number of presets, then each sound set's ID (`0B`, `0C`) and instrument count |
| T4 | instrument list | `F0 18 0A dd 0F` + 14 bytes per instrument (its number in lsb/msb, 11 ASCII characters, 0), in panel order |
| T5 | preset list | `F0 18 0A dd 13` + 13 bytes per preset (12 ASCII characters, 0), from preset 0 |
| T6 | preset data, tuning table, program map | as received. From the front panel: Master → Send MIDI Data |

### Parameter numbers

| ID | Numbers | What |
|---|---|---|
| P1 | 0–135 | the preset: name (0–11), links 1–3 and their key ranges (12–22), primary and secondary layers (instrument, sound start, tuning, volume, pan, delay, key range, envelopes…), filters (130–135: type 0–17, Fc 0–255, Q 0–15 for each layer). The order of a preset dump (S2) |
| P2 | 256 / 257 / 258 / 259 | MIDI basic channel / volume / pan (−8 = "P") / current preset 0–639. Volume, pan and preset act on **the basic channel** |
| P3 | 260–274 | master tune, transpose, bend range, velocity curve, MIDI mode (0–3), overflow, controllers A–D numbers, footswitch numbers, mode change enable, device ID |
| P4 | 336–352 | V2 Beats: Global Tempo (0 = external clock), Song Start/Stop, Beat/Song number, X-Factor, Beats mode, X-Factor and tempo controls, Beats MIDI Out, mute/start/stop keys, retrigger channel and rate, pitch-wheel scratch channel and amount |
| P5 | 384–399 / 400–415 / 416–431 | per channel: MIDI enable / program change enable / mix output (0–3: Main, Sub 1, Sub 2, P) |
| P6 | 367–382 | per channel: MIDI bank 0–4 |
| P7 | 512–639 | the program map: MIDI program 0–127 → preset |

Instruments in presets are stored as sound-set codes (instrument number plus a per-set offset; the manual's note 9
gives the arithmetic).

## Where the unit differs from the documents

| ID | Topic | What OS 2.00 actually does | Tag |
|---|---|---|---|
| D1 | Version reply | `F0 18 0A 00 0B 02 "200" F7` from a V2 unit at device ID 0 | measured 5 Dec 2026 |
| D2 | Other channels' volume, pan and preset | there is no parameter for them: set the basic channel (256) to the channel, read or write 257–259, then set it back. Works; the basic channel moves while you do it | measured 13 Dec 2026 |
| D3 | Settings persistence | Master settings written over SysEx survive a power cycle | measured 5 Dec 2026 |
| D4 | Playback of dumps | leave about 100 ms between presets when sending dumps back in | documented |
| D5 | Clock | with Global Tempo at a BPM, **incoming F8 is dropped in the receive interrupt**, and a timer puts the Orbit's own F8s into the receive queue at the set tempo (plus the tempo-controller offset, kept within 1–255); so internal tempo and MIDI clock never mix. With Global Tempo at Ext, the interrupt measures the spacing and queues the F8. Beats and Retrigger count that clock. Whether synced LFOs follow it with Beats off (the chart and the LFO pages disagree) is not settled | code; documented (both); LFOs untested |
| D6 | Start/Stop and Song Select | ignored unless the Beats screen is showing, and that screen can only be opened from the panel (see [midi-undocumented.md](midi-undocumented.md)) | documented; code |
| D7 | Song Position, Continue | both ignored: Beats always start from the top, on Start | documented (SPP); code (both) |
| D8 | SysEx command table | commands `00`–`33`; besides the documented ones, only `14`, `16`, `17` and `19` do anything ([midi-undocumented.md](midi-undocumented.md)); the other 31 slots are ignored | code (table at 0x7A42) |
| D9 | SysEx framing | bytes are taken one at a time as they arrive, with no buffer, so a message has no length limit. Real-time bytes are handled in passing; any other status byte ends the message. The device ID must match exactly (`7F` is not accepted for E-mu messages; the Tuning Standard dump takes `7F`). Replies go out as soon as the request's bytes are read, without waiting for `F7`, and with the product byte the request used (`0A` or `04`) | code |
| D10 | `03` parameter value | **takes any number of `pl pm vl vm` groups in one message**, applied in order until the next status byte. The Orbit's own master-settings reply (D13) uses this | code |
| D11 | Value ranges | a value out of range is **clamped** to the parameter's range, never refused | code |
| D12 | `01` preset data | each parameter is written as it arrives, so a cut-off dump leaves a partly written preset (inferred). **The checksum byte is read but not checked.** Product `0A` carries 136 parameters, product `04` 128 (the rest are filled from defaults) | code; inferred (cut-off) |
| D13 | `08` master settings | the reply is five `03` messages, each carrying many parameters, with a pause between them: (1) for each channel 0–15, parameter 256 set to that channel then 257–259, and finally 256 set back to the real basic channel, so on receipt each channel's volume, pan and preset land by moving the basic channel (the method of D2); (2) 260–273; (3) 384–431; (4) 336–352; (5) 367–382. Device ID (274) and the program map are not included | code |
| D14 | `05` tuning table | a word of 0x2000 or more is skipped, so that key keeps its old value | code |
| D15 | `07` program map | a preset number past the last preset becomes the last preset | code |
| D16 | `0A` version | the byte the manual gives as `02` is a model byte set at boot by a RAM probe (hardware.md): 2 with the full RAM, 0 without. r1–r3 are copied from the image | code; inferred (meaning) |
| D17 | Parameter numbers | the numbers accepted are exactly the manual's, with three differences: global velocity curve (263) takes **0–8** (the manual says 0–4); the channel bank list ends at **382** (16 channels; 383 is refused); and **432–511 are accepted**, landing on one channel's enable, program-change enable or mix output (the decoder reads only bits 4 and 5). Unlisted numbers are refused: a write is ignored, a request is answered with 0 | code |
| D18 | Controllers | **no RPN or NRPN handling, and no CC other than those listed does anything**. CC 32 sets the bank to CC 0 × 128 + CC 32, capped at 4. CC 10 maps 0–127 to −7…+8 with 64 exactly centre | code |
| D19 | Pitch bend | MSB `3E`–`42` (any LSB) reads as centre: a dead band of about ±3 % | code |
| D20 | Program change | ignored on channels with Preset Change off, and in one panel mode (not identified) | code |
| D21 | Beats MIDI Out | **everything goes out on channel 16**: notes (the pattern's note plus the X-Factor), pitch bend, channel pressure, controller A–D and footswitch CCs, CC 7 for volume and **CC 16 for pan** (not CC 10). Bank and preset changes inside a beat are not sent. When Beats stops or the X-Factor changes, `BF 7B 00` (All Notes Off) follows | code |
| D22 | Everything transmitted | SysEx replies, Beats MIDI Out (D21), the MIDI Overflow echo (every received channel message, note-ons only when voices run out) and the diagnostics' loop test. **Never clock, Start, Stop, Continue, Song Position or Active Sensing** | code |
| D23 | `31` user beat data | beat 0–99, tempo (capped at 255), X-Factor (clamped ±36), preset (capped at the last). `30`, `31`, `33` are ignored while Beats is playing | code |
| D24 | `33` Song data | Song 0–27, then 10 events of four 14-bit values: **tempo, X-Factor, event, repeats**. Event: **0–99** play that beat; **100–127** go to Song (value − 100); **0x80** stop; **0x81 + k** go back to event k (an earlier one). Repeats 1–64, **65 = forever**; only play and go-back events repeat. The OS forces event 0 to be a beat and turns a go-back to a later event into Stop. The factory Songs (boot-and-firmware.md) follow this exactly | code |
| D25 | Beats keys and controls | Start/Stop keys are note-ons with velocity above 0; the Mute key mutes while held (its note-off unmutes). Tempo and X-Factor controllers: a CC's value ÷ 2 is the offset; for the pitch wheel, below centre counts for "down", above for "up" | code |


# Orbit 9090: undocumented MIDI

Everything OS V2.00 accepts over MIDI that the Orbit's own manuals don't describe. Firmware addresses are for V2.00.

## Summary

| ID | Find | What it gives you | Tag |
|---|---|---|---|
| X1 | **Screen dump** `F0 18 0A dd 17 F7` | the LCD's 32 characters, the cursor position and the LEDs | measured 10 Dec 2026 |
| X2 | **Switch press** `F0 18 0A dd 19 0s F7` | Master, Edit, Enter, Cursor, data wheel down/up, as real presses | measured 10 Dec 2026 (Cursor); code (the rest) |
| X3 | **Master volume** `14` / `16` | set and read the front-panel master volume | code |

X1 and X2 together are a complete remote panel for the Master and Edit menus: a computer can mirror the real screen
and drive the Orbit's own pages, which can't drift out of step with the unit. These are the commands E-mu [documented
for the **Proteus SoundEngine Music Module**](https://dosdays.co.uk/media/e-mu/Proteus%20technical.txt) (product `04`, a module with no screen), and the Orbit accepts product
`04` as well as `0A` [documented for the SoundEngine; code].

## Messages

All take the Orbit header `F0 18 0A dd` (or `F0 18 04 dd`), with `dd` the unit's device ID exactly (`7F` is not
accepted); the handler (0x79EE) checks it, then jumps through the command table at 0x7A42. A reply goes out as
soon as the request's bytes are read and carries the product byte the request used [code].

| ID | Message | Reply / effect | Tag |
|---|---|---|---|
| R1 | `F0 18 0A dd 17 F7` | **screen dump**: `F0 18 0A dd 18 <32 characters> <cursor> <LEDs> F7`. Characters run from top left to bottom right (characters 0–7 are the LCD's custom glyphs). Cursor = position 00–1F; any larger value means no cursor. LED byte: bit 0 Master, bit 1 Edit, bits 2–3 Enter (off / on / flashing). Round trip about 16 ms. No answer while the demo plays, and the two menu LED bits blink at each repeat of a playing beat ([menu-map.md](menu-map.md), H4 and N2) | measured 10 Dec 2026; code |
| R2 | `F0 18 0A dd 19 0s F7` | **switch press** (press and release, through the current mode's handler, as if pressed): s = 0 Master, 1 Edit, 2 Enter, 3 data wheel −1, 4 Cursor, 5 data wheel +1 (3 and 5 call the current mode's wheel handler with −1 / +1). Other values of s do nothing. No reply; read the screen to see the result | measured 10 Dec 2026 (s = 4); code |
| R3 | `F0 18 0A dd 14 vv F7` | set the master volume, 0–127: **one raw byte**, not a 14-bit pair, applied through the volume knob's own routine (0x6E88) | code |
| R4 | `F0 18 0A dd 16 F7` | request the master volume: the reply is a `14` message | code |

Measured on 10 Dec 2026: the screen request returned exactly what the LCD showed; repeated Cursor presses stepped the
cursor 16 → 1 → 7 → 15 → 16, so **the cursor wraps** from the last field back to the page title.

## How it was found

Reading the V2.00 image as 68000 code: the SysEx receive handler (0x79EE) accepts product `0A` or `04`, checks the
device ID and jumps on the command byte through a 52-entry table (commands `00`–`33`, at 0x7A42). Every entry was
followed. Besides the commands in the Orbit manual, only `14`, `16`, `17` and `19` lead anywhere; their behaviour
matches note 9 of [E-mu's Proteus SoundEngine MIDI specification](https://dosdays.co.uk/media/e-mu/Proteus%20technical.txt) exactly, LED bits included. No Orbit-specific mention
of them was found online [reported: searched 9 Dec 2026]. The screen dump and Cursor press were then tried on a unit.

The whole image was then read in Ghidra to rule out anything else: every handler in the table, the parameter-number
decoder (every number it accepts is in the manual), the control-change handler (no RPN or NRPN, no unlisted CC)
and every writer of the MIDI-out queue. Nothing further is hidden; the code-level details of the documented
messages are in [midi-documented.md](midi-documented.md), "Where the unit differs" [code].

### Practical notes

| ID | Note | Tag |
|---|---|---|
| T1 | **One Cursor button is enough.** The Orbit has two cursor buttons, the protocol one (s = 4); either moves the cursor to the next field. Pages are chosen by putting the cursor on the page title and turning the wheel; values by putting it on the value and turning the wheel. So R2 with s = 4, 3 and 5 reaches every field of the Master and Edit menus | documented (the manual's cursor controls); measured (wrap) |
| T2 | "Cursor back" can be faked by pressing forward until R1's cursor byte shows the previous field | inferred |
| T3 | Lost over SysEx: holding a cursor while turning the wheel (a remote press is press-and-release), the Beats button, and two-button chords | code |
| T4 | **The Beats screen can't be reached remotely.** Only the physical Master + Edit chord opens or closes it (the button-scan routine detects it, 0x6B60 → 0x6C7E sets panel mode 5); R2 calls single-button handlers and bypasses that check, and nothing else sets mode 5. On the Beats screen, Master and Edit alone do nothing (their handlers are a bare `rts`) | code |
| T5 | Once the Beats screen is open by hand, the remote works on it: Enter starts and stops, cursor and wheel choose the beat or Song, tempo, X-Factor and preset. The Beats settings in the Master menu are ordinary pages, so editable remotely | code |
| T6 | The ROM's instrument names (12 characters), ROM preset names, filter types, LFO shapes and tuning names are all in the OS image, so a host can label things without asking the unit; the documented name lists (S10 in [midi-documented.md](midi-documented.md)) cover user presets too | code |
| T7 | Every edit page is stored in the OS as a 32-character template (both lines, blanks where values go): 79 of them in a row, Master pages first, then the preset pages in front-panel order. That is the page list a remote editor would mirror | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Master, Edit, Enter and the wheel (s = 0, 1, 2, 3, 5) not yet tried on a unit |
| Q2 | Which of the two physical cursor buttons s = 4 corresponds to |
| Q3 | R3/R4 (master volume) not tried |
| Q4 | Whether the V1 firmware has the same commands (only V2.00 was read) |


# Orbit 9090: hardware

No schematic or service manual for the Orbit, Planet Phatt or Carnaval has been found. The chips come from a repair
shop's photo of an Orbit main board and the manuals; the addresses come from the V2.00 code (a static reading,
nothing run). The family pattern is the original Proteus's, whose schematics are public (1989: 68000, a 68901 doing
MIDI, buttons and timers, an LCD on the data bus, two program EPROMs) [documented: Proteus 1 schematics], but the
Orbit's board is a later design.

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | CPU | Motorola MC68HC000FN10 (68000, 10 MHz, PLCC) | reported (board photo); code (68000 instruction set) |
| H2 | Program memory | two 27C2001-type EPROMs (256 KB each; U23 = even/high bytes, U24 = odd/low bytes), 512 KB at address 0, apparently socketed | reported (board photo); code |
| H3 | RAM | two 32K × 8 SRAMs (64 KB), battery-backed through a DS1210; at the top of the address space (stack 0xFFFFFE) | reported (board photo); code (addresses) |
| H4 | Sample ROM | 8 MB on a SIMM-style card in an edge connector (CN2); 384 instruments | reported (board photo); documented |
| H5 | Voices | 32, 16-part multitimbral | documented |
| H6 | Playback | 16-bit samples at 39 kHz; response 20 Hz–15 kHz | documented |
| H7 | DACs | six AD1861 (18-bit) | reported |
| H8 | Outputs | Main L/R unbalanced; Sub 1 and Sub 2 L/R on TRS insert jacks (tip send, ring return into Main); front headphones carry Main only; a sub jack with nothing plugged folds back to Main. Output impedance 1 kΩ | documented |
| H9 | Display | 2 × 16 character LCD, HD44780-type, backlit; 7 custom characters loaded at boot | code; documented |
| H10 | Controls | Master, Edit, Enter, two cursor buttons, Beats (Master + Edit chord), data wheel (quadrature), volume knob (ADC) | documented; code |
| H11 | MIDI | IN (Sharp PC900V opto), OUT, THRU | reported (photo); documented |
| H12 | Custom chip | AMI "E-mu Rev B" (large QFP beside the CPU): very probably the address decoding and I/O that the Proteus 1 did with a 68901 and logic, which would explain the mixed odd/even register addresses at 0x600000 | reported (photo); inferred (role) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | MC68HC000FN10 | CPU | | reported |
| C2 | 27C2001 × 2 | OS, even/odd bytes | 0x000000–0x07FFFF | reported; code |
| C3 | 32K × 8 SRAM × 2 + DS1210 | battery-backed RAM | 0xFF0000–0xFFFFFF (layout below) | reported; code |
| C4 | AMI "E-mu Rev B" custom | I/O, interrupts, LCD and button interface | registers at 0x600000–0x600116 | reported; code |
| C5 | HD44780-type LCD | display | 0x600081 command/status, 0x600083 data | code |
| C6 | "G-chip" (the diagnostics' name) | 32 voices × 0x20 bytes of 24-bit sample addresses (start, loop, end): the sample-playback address generator | 0x800000 | code (address, test); inferred (role) |
| C7 | "H-chip" (the diagnostics' name) | 32 voices × 0x80 bytes in two halves of 16 (0xA00000 and 0xA01000), each half with its own setup words at +0x40–0x46; a read-back window at +0x8000 that the H-chip test compares against: the per-voice filter and amplifier | 0xA00000 | code (address, test); inferred (role) |

## Memory map

From the absolute addresses in V2.00 and what the code around them does [code]. RAM addresses are the 24-bit ones the
code writes as 0xFFFFxxxx.

| ID | Address | Contents | Evidence |
|---|---|---|---|
| A1 | 0x000000–0x07FFFF | OS EPROMs; vector table at 0 (reset PC 0x2980) | the vectors |
| A2 | 0x600081 / 0x600083 | LCD command/status (bit 7 busy) / data; line 2 at display address 0x40 | init sends 38, 0C, 06, 02, 01; routines 0x3012 / 0x3022 |
| A3 | 0x6000C1 | LED latch (shadow 0xFFF31E), bits set from the panel mode at 0xFFF348 | 0x6E3A |
| A4 | 0x600102 | button matrix row select, bits 0–1 (shadow 0xFFF4E6) | 0x6AB4 |
| A5 | 0x600107 | MIDI out data, written in interrupt vector 70 (0x703C) | |
| A6 | 0x60010D / 0x60010F | interrupt enables / acknowledge (write the bit's mask, e.g. FE, FD, DF): MFP-like, but not a plain 68901 layout | |
| A7 | 0x600110 | volume knob ADC (word, used >> 5), self-calibrating min/max | 0x6E88 |
| A8 | 0x600112 | button matrix columns (rows 1–3: 3 + 2 + 2 bits); data wheel quadrature on bits 1–2 | 0x6AB4, 0x684C |
| A9 | 0x600116 | MIDI in data, read in interrupt vector 71 (0x6F28) | |
| A10 | 0x600100, 0x600104, 0x600109, 0x600113 | not identified: 0x100 is written by the boot and voice code, 0x109 at 0x3126; 0x104 is written 0x7E when a MIDI byte arrives and 0x3F when the in ring is empty; 0x113 is read at 0x2C2E | |
| A10a | 0x800000 | G-chip (C6) | 0x315E (init), 0x66B2 (G-chip test) |
| A10b | 0xA00000 | H-chip (C7) | 0xFDD0 (init), 0xDA3C (H-chip test), 0x10000 (voice → address table) |
| A11 | 0xFF2000–0xFF20FF | boot RAM probe: 128 words written and read back twice; the result sets the model byte (boot-and-firmware.md B3b) | 0x34A6 |
| A11a | 0xFF2100–0xFFA4FF | user presets 0–255, 132 bytes each (the ROM presets have the same layout at image 0x26AA0) | 0xE030 |
| A11b | 0xFFA500 | a magic word: 0x1234 makes the diagnostics, when entered, resume their auto cycle | 0x5F08 |
| A11c | 0xFFC600 | per-channel state, 16 × 0x24 bytes (volume, pan, bank, controllers, pressure) | |
| A11d | 0xFFC840–0xFFC84F | master MIDI settings: basic channel, MIDI mode, mode change, overflow, controller A–D numbers, footswitch numbers, device ID (0xFFC84B), channel-enable and program-change-enable bit masks | the parameter descriptors |
| A11e | 0xFFC8D0–0xFFC8D3 | master tune, transpose, bend range, velocity curve | the parameter descriptors |
| A11f | 0xFFC8D8 / 0xFFC8DA | the program map's word sum (checked at boot) / the user tuning table, 128 words | 0x328C |
| A11g | 0xFFC9E0–0xFFC9FE | Beats settings (tempo 0xFFC9EC, Beats mode 0xFFC9F0, X-Factor 0xFFC9F3, Beats MIDI Out 0xFFC9EA, keys 0xFFC9F6–0xFFC9F8, beat/Song number 0xFFC9FE …) | the parameter descriptors |
| A11h | 0xFFCA00–0xFFCAFF | program map, 128 words | |
| A11i | 0xFFCB00–0xFFCC8F | user beat settings, beats 0–99 × 4 bytes: tempo, X-Factor (signed), preset (word) | 0x4FCC0 |
| A11j | 0xFFCC90–0xFFD0EF | Songs 0–27 × 40 bytes: 10 events × (tempo, X-Factor, repeats, event) | 0x5062C |
| A11k | 0xFFD0F2–0xFFD119 | preset count, last preset number, model byte (0xFFD0FC), sound-set configuration | 0x344E |
| A11l | 0xFFEE40 | MIDI in ring, 512 bytes (write index 0xFFF240, read index 0xFFF242) | 0x6F28 |
| A12 | 0xFFF040 | MIDI out ring, 512 bytes (indices 0xFFF244 / 0xFFF246) | 0x8158 |
| A13 | 0xFFF27E / 0xFFF280–0xFFF29F / 0xFFF2A0 | cursor position / screen buffer (32 characters, both lines) / copy of what is on the LCD; 0x2EDC sends only changed characters. Panel mode at 0xFFF348 (5 = the Beats screen) | |
| A14 | 0xFFF30C, 0xFFF316 | data wheel counts | |
| A15 | 0xFFFFFE | initial stack | the vectors |

### Interrupts

| ID | Vector | Handler | Does |
|---|---|---|---|
| I1 | 65 | 0x2D0A | the slow tick: with Global Tempo at a BPM, puts F8 bytes into the MIDI in ring at that tempo; also runs the demo sequence |
| I2 | 66 | 0x3688 | the fast tick; runs the data-wheel decoder (0x684C, a state table) |
| I3 | 70 | 0x703C | MIDI out: sends from the out ring |
| I4 | 71 | 0x6F28 | MIDI in: fills the in ring. An incoming F8 is dropped when Global Tempo is a BPM; with Ext its spacing is measured, then it is queued |

## Sources

| ID | Source | Used for |
|---|---|---|
| Z1 | [Repair shop photo of an Orbit 9090 main board](http://studiorepair.com/gallery/E-MU/Orbit/slides/E-MU_Orbit_9090_Mainboard__STUDIOREPAIR_06112101_1705179160.html) ("Digital Circuitry") | CPU, EPROM labels and positions, RAM, battery backup, custom chip, sample ROM card, MIDI opto |
| Z2 | E-mu, Orbit V2 manual, specifications | voices, playback rate, outputs |
| Z3 | E-mu, Proteus 1 schematics (rev D, 1989) | the family pattern only |
| Z4 | OS V2.00, read as 68000 code (a linear disassembly, then Ghidra) | every address |

Details in [sources.md](sources.md).


# Orbit 9090: boot and firmware

## Firmware images

| ID | Item | Detail | Tag |
|---|---|---|---|
| F1 | Where it lives | two 256 KB EPROMs (27C2001 type): U23 holds the even bytes ("MSB"), U24 the odd bytes ("LSB"). Interleaved, even byte first, they make one 512 KB 68000 image at address 0 | reported (board photo); code |
| F2 | Header | at 0x140: the checksum byte (0x10 in V2.00); at 0x144 the length it covers (0x80000, the whole image); from 0x148 the version string "1997 E-mu v2.00" (the version reply sends its digits from 0x154, 0x156 and 0x157) | code |
| F3 | Free space | the last ~190 KB of the image (from 0x50B4E to the end) is one run of zeros, almost certainly unused; nothing else free is bigger than 452 bytes | code |
| F4 | Vectors | reset PC 0x2980, initial stack 0xFFFFFE | code |
| F5 | Builds | V1 (the original 9090 firmware, 1996) and V2.00 (the 9095 upgrade kit, 1997). Only V2.00 was read | documented; code |
| F6 | Layout | code 0x100–0x107FF (hand-written assembly, then C from about 0xC7CC) and 0x4E000–0x50B4D (the C-compiled Beats and Song code); between them the screen templates (from 0x8000), the parameter descriptors (0x9528) and value types (0xA560), instrument and sample tables, the ROM presets (0x26AA0, 132 bytes each), tempo tables, and the ROM beats (a linked list from 0x3E100); the factory Songs at 0x506EE | code |

## Boot sequence

| ID | Step | What happens | Tag |
|---|---|---|---|
| B1 | Reset | starts at 0x2980 | code |
| B2 | Diagnostics check | reads row 2 of the button matrix; **if both of its buttons are held**, jumps to the diagnostics menu (0x5E70) instead of booting. Row 2 holds scanned buttons 3 and 4, and 4 is the remote panel's Cursor, so the two are very probably **both cursor buttons**: the same entry E-mu's Proteus 2000 family is reported to use | code; inferred (which buttons); untried |
| B3 | LCD | HD44780 initialisation (38, 0C, 06, 02, 01) and 7 custom characters loaded into the character RAM | code |
| B3a | Settings check | adds up the program map and compares it with the sum kept at 0xFFC8D8. **If they differ, the master settings, Beats settings, program map, per-channel state, user beat settings and all 28 Songs are reset to the factory values below** (0x32B6). User presets are not touched by that reset | code |
| B3b | RAM probe | writes and reads back 128 words at 0xFF2000. If they hold, the model byte is 2 and there are 256 user presets (640 presets in all); if not, 0 and 64 user presets (192 in all). Inferred: this tells a unit with the full RAM from one without | code; inferred (purpose) |
| B4 | Running | the OS; a crash shows "* SYSTEM ERROR * pc=" with the address | code |

**The diagnostics menu** ("DIAGNOSTICS"), as read from the code; nothing here has been run [code]. Expect to leave it
by switching off.

| ID | Item | Needs | Safe for user data? |
|---|---|---|---|
| G1 | 3 Panel, 4 LCD | someone pressing buttons and looking | yes |
| G2 | 6 Program ROM, 7 G/H/Sound ROM | nothing (self-checks) | yes |
| G3 | 9 MIDI | a cable from MIDI OUT to MIDI IN: it sends bytes 0–127 sixteen times and compares what comes back; without the loop it reports a failure | yes |
| G4 | 10 Freq Response, 11 Channel Test, 12 Audio Return | ears or an analyser on the outputs: they only generate tones (5 Hz–19 kHz, channel by channel); nothing is read back | yes |
| G5 | 5 NV RAM | nothing, but after a pass it runs the factory reset of B3a (as Initialize does): master and Beats settings, program map and Songs go back to factory. **It also replaces all 256 user presets with the factory ones** (0xCE4E calls 0xD7EC) | **no** |
| G6 | 1 Auto Cycle, 2 Auto Test | Auto Test runs RAM, Program ROM, Sound ROM and MIDI in a row, so it needs the MIDI loop and **wipes RAM**; Auto Cycle presumably repeats it | **no** |
| G7 | 8 NV Glitch | not traced | assume no |
| G8 | 13 Initialize | | **no**: that is its job |

Back up user presets, Beats data and Master settings over SysEx before running any of the unsafe ones.

## Factory values

What the reset in B3a (also run by the diagnostics' Initialize) writes [code, 0x32B6 and 0x50448].

| ID | Setting | Factory value |
|---|---|---|
| V1 | Master tune, transpose | 0, 0 |
| V2 | Global bend range, velocity curve | 2, 3 |
| V3 | MIDI basic channel, MIDI mode, device ID | 1, Multi, 0 |
| V4 | MIDI Overflow, Mode Change | off, off |
| V5 | Controllers A–D, footswitches 1–3 | CC 1–4, CC 64–66 |
| V6 | Channels | all enabled, program change on for all; volume 127, pan P; program map 1:1 |
| V7 | Beats | mode Factory, tempo 120, beat 0, X-Factor 0, Song Start/Stop on, Beats MIDI Out off |
| V8 | Beats keys | Start 126, Stop 127, Mute 125 |
| V9 | Beats controls | Tempo up/down CC 8/9, X-Factor up/down CC 5/6 |
| V10 | Retrigger, scratch | retrigger channel 16, rate setting 11; pitch-wheel scratch channel 16, amount 10 |
| V11 | User beats 0–99 | each beat's tempo and preset from the ROM beat, X-Factor 0 |
| V12 | Songs 0–27 | the 28 factory Songs (below) |

**The factory Songs** (image 0x506EE, 40 bytes each, the layout of `33` in [midi-documented.md](midi-documented.md)
D24). Songs 0–15 each loop one beat forever at its own tempo and X-Factor (Song 0: beat 64, 120 BPM, X −2). Songs
16–27 play a beat two to five times at different X-Factors or tempos, then go back to event 0 forever (Song 16:
beat 58 at X −12, −17, −12, −16; Song 21: beat 88 four times at 156 BPM, once at 78, twice at 156). Every Song ends
in a Stop event [code].

## Firmware update

| ID | Topic | Detail | Tag |
|---|---|---|---|
| U1 | Route | **chips only**: there is no flash and no software update path. V1 → V2 was E-mu's EPROM kit 9095, fitted by the owner | documented; reported (kit) |
| U2 | Undo | keep the original EPROMs: putting them back restores the unit | inferred |
| U3 | Checksum | the low byte of the sum of every byte in the image (length from 0x144) must equal the byte at 0x140; it holds on V2.00. **Only the diagnostics check it** (Program ROM and Auto Test); the boot does not. So a modified image would boot as long as the hardware takes it, and needs only that byte adjusted for the diagnostics to pass | code |
| U4 | Sample ROM | separate (the 8 MB card); unchanged between V1 and V2 | documented |

## Open questions

| ID | Question |
|---|---|
| Q1 | Confirm the diagnostics entry on a unit (which two buttons), using only the safe items |
| Q3 | V1's image: not read |
| Q4 | The sound chips' part numbers and register meanings (their addresses are in hardware.md; no schematic found) |
| Q5 | What "8 NV Glitch" does |


# Orbit 9090: file and filesystem formats

The Orbit 9090 has no filesystem and no removable file storage. User data lives in battery-backed NV RAM and
travels only as the SysEx dumps in [midi-documented.md](midi-documented.md); the firmware and the ROM content are
in two EPROMs ([boot-and-firmware.md](boot-and-firmware.md)). Below is where each kind of data is kept and the
layout of each stored record.

## Storage

| ID | Medium | Holds | Tag |
|---|---|---|---|
| M1 | battery-backed NV RAM | the **user presets** (256 with the full RAM, else 64), the **100 user beats**, the **28 Songs**, the program map, master and Beats settings, per-channel state | code |
| M2 | two 256 KB EPROMs | the 68000 firmware, the ROM presets, the ROM beats and the factory Songs (not user-writable) | code |
| M3 | 8 MB sample ROM card | the factory PCM samples (not user-writable) | documented |

A boot checksum resets the master and Beats settings, the program map and all 28 Songs to the factory values if
NV RAM is corrupt; user presets survive it ([boot-and-firmware.md](boot-and-firmware.md), B3a).

## Formats

Each stored record is only ever seen as a SysEx dump payload; the full byte tables are in
[midi-documented.md](midi-documented.md).

| ID | Record | Layout | Where (midi-documented.md) |
|---|---|---|---|
| C1 | a **preset** | 281 bytes: the preset number, then 136 parameters as 14-bit words, then a checksum (the parameter bytes summed mod 128) | S2 message, parameter list P1 |
| C2 | a **Song** (0–27) | 80 bytes: 10 events of four 14-bit values — tempo, X-Factor, event, repeats | D24 (command `33`) |
| C3 | a **user beat** (0–99) | tempo, X-Factor and preset as 14-bit pairs | S11 (command `31`) |
| C4 | the **master settings** | returned as five `03` parameter messages | D13 |

The contents of the 28 factory Songs are summarised in [boot-and-firmware.md](boot-and-firmware.md) (factory
values). The checksum byte in a preset dump is read but not checked [code].


# Orbit 9090: menu map

How to get to every screen of an Orbit running **OS V2.00**. Page names, page order and cursor positions were read from
the firmware; names and order agree with the V2 manual, which doesn't give cursor positions. The main screen and all 77
Master and Edit pages were then walked on a unit over SysEx, and agreed. The map is complete for the main screen, the Master and Edit menus and the Beats screen. The diagnostics menu
and the hidden credits are entered here but not walked. The V1 firmware has fewer Master pages and was not read.

The format is explained in [the template](../TEMPLATE/menu-map.md); `python3 menumap.py route orbit-9090 STATE`
prints a route.

## Panel

Remote messages are complete, with device ID 0 (`dd` = `00`); see
[midi-undocumented.md](midi-undocumented.md), R1 and R2.

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | MASTER | opens or closes the Master menu; its LED shows it is open | `F0 18 0A 00 19 00 F7` | documented; code |
| C2 | EDIT | opens or closes the Edit menu; its LED shows it is open | `F0 18 0A 00 19 01 F7` | documented; code |
| C3 | ENTER | (Home/Enter) while its LED flashes or is lit: does what the page offers. **LED off: puts the cursor back on the page title** (on the main screen, on the preset number) | `F0 18 0A 00 19 02 F7` | documented (the first); code (the second: 0xE784, 0xE6EC) |
| C4 | CURSOR < / CURSOR > | previous / next field. The fields go round; on the Master and Edit pages the title is one of the stops | `F0 18 0A 00 19 04 F7` (CURSOR > only) | documented (next); code (previous: 0x6C66); measured 10 Dec 2026 (remote) |
| C5 | WHEEL | the data wheel. On the page title it changes page; on a field it changes the value. Turning fast skips values | `F0 18 0A 00 19 05 F7` up, `F0 18 0A 00 19 03 F7` down, one step each | documented; code |
| C6 | CURSOR >+WHEEL | moves the cursor both ways | none | documented |
| C7 | ENTER+WHEEL | on the main screen: changes the preset bank, 128 presets a step | none | documented; code |

## Overview

```mermaid
stateDiagram-v2
    off --> main: power-on
    off --> diagnostics: hold both cursors
    main --> master: MASTER
    master --> main: MASTER
    main --> edit: EDIT
    edit --> main: EDIT
    master --> edit: EDIT
    edit --> master: MASTER
    main --> beats: MASTER+EDIT
    beats --> main: MASTER+EDIT
    master --> demo: ENTER on DEMO SEQUENCE
    demo --> master: ENTER
    credits --> main: ENTER
    main --> credits: MASTER+CURSOR >+EDIT
```

## States

"You see" gives the fixed text of the two 16-character lines, with the values left out; `→` is the LCD's arrow
(character `7E` in a screen dump). "Cursor stops" are the positions the cursor takes, 0–31 (0–15 is the top line), as
the last-but-one byte of a screen dump reports them. Every Master and Edit page also has stop 0, the page title [code; measured 17 Dec 2026].

| ID | State | You see | Path | Set here | Cursor stops | Tag |
|---|---|---|---|---|---|---|
| S1 | `main` | `C   Vol    Pan` / the preset's number and name; both menu LEDs off | (home) | MIDI channel; its volume, pan and preset | 1, 7, 15, 16 | documented; code; measured 10 Dec 2026 |
| S2 | `master.master-tune` | `MASTER TUNE` | MASTER, WHEEL to page | master tuning, ±1 semitone in 64ths | 17 | code; documented; measured 17 Dec 2026 |
| S3 | `master.transpose` | `TRANSPOSE` / `semitones` | MASTER, WHEEL to page | transpose everything, ±12 semitones | 17 | code; documented; measured 17 Dec 2026 |
| S4 | `master.global-bend` | `GLOBAL BEND` / `+/- semitones` | MASTER, WHEEL to page | pitch bend range for presets set to "global" | 20 | code; documented; measured 17 Dec 2026 |
| S5 | `master.global-vel-curve` | `GLOBAL VEL CURVE` | MASTER, WHEEL to page | velocity curve for presets set to "global" (off or 1–8) | 16 | code; documented; measured 17 Dec 2026 |
| S6 | `master.mix-output` | `MIX OUTPUT` / `channel :` | MASTER, WHEEL to page | MIDI channel; its output: from the preset, Main, Sub 1 or Sub 2 | 24, 28 | code; documented; measured 17 Dec 2026 |
| S7 | `master.midi-mode` | `MIDI MODE ID` | MASTER, WHEEL to page | MIDI mode (Omni, Poly, Multi, Mono); SysEx device ID 0–15 | 16, 29 | code; documented; measured 17 Dec 2026 |
| S8 | `master.midi-mode-change` | `MIDI MODE CHANGE` | MASTER, WHEEL to page | whether MIDI mode messages are obeyed | 16 | code; documented; measured 17 Dec 2026 |
| S9 | `master.midi-overflow` | `MIDI OVERFLOW` | MASTER, WHEEL to page | pass notes beyond the voice limit on to MIDI OUT | 16 | code; documented; measured 17 Dec 2026 |
| S10 | `master.midi-enable` | `MIDI ENABLE` / `channel :` | MASTER, WHEEL to page | MIDI channel; receive on or off | 24, 28 | code; documented; measured 17 Dec 2026 |
| S11 | `master.midi-bank` | `MIDI BANK` / `channel :` | MASTER, WHEEL to page | MIDI channel; its preset bank 0–4 | 24, 28 | code; documented; measured 17 Dec 2026 |
| S12 | `master.midi-program-map` | `MIDI PROG→PRESET` / `→` | MASTER, WHEEL to page | incoming program number; the preset it selects | 21, 27 | code; documented; measured 17 Dec 2026 |
| S13 | `master.preset-change` | `PRESET CHANGE` / `channel :` | MASTER, WHEEL to page | MIDI channel; program changes obeyed or not | 24, 28 | code; documented; measured 17 Dec 2026 |
| S14 | `master.controller-numbers` | `CONTROLLER# ABCD` | MASTER, WHEEL to page | the CC numbers of realtime controllers A, B, C and D | 16, 20, 24, 28 | code; documented; measured 17 Dec 2026 |
| S15 | `master.x-factor-control` | `X FACTOR CONTROL` / `up: down:` | MASTER, WHEEL to page | which controllers shift the X-Factor up and down while they are raised (CC 0–31, mono pressure, pitch wheel or off) | 19, 29 | code; documented; measured 17 Dec 2026 |
| S16 | `master.tempo-control` | `TEMPO CONTROL` / `up: down:` | MASTER, WHEEL to page | which controllers shift the tempo up and down while they are raised (CC 0–31, mono pressure, pitch wheel or off) | 19, 29 | code; documented; measured 17 Dec 2026 |
| S17 | `master.retrigger` | `RETRIGGER` / `ch: rate:` | MASTER, WHEEL to page | retrigger: MIDI channel; rate, a controller, or off | 19, 27 | code; documented; measured 17 Dec 2026 |
| S18 | `master.pitch-wheel-scratch` | `PITCH WH→SCRATCH` / `ch: amt:` | MASTER, WHEEL to page | pitch-wheel scratch: MIDI channel, all or none; amount | 19, 28 | code; documented; measured 17 Dec 2026 |
| S19 | `master.footswitch-numbers` | `FOOTSWITCH #` / `1: 2: 3:` | MASTER, WHEEL to page | the CC numbers of footswitches 1, 2 and 3 | 18, 24, 30 | code; documented; measured 17 Dec 2026 |
| S20 | `master.send-midi-data` | `SEND MIDI DATA` | MASTER, WHEEL to page | what to dump; **ENTER sends it** from MIDI OUT as SysEx | 16 | code; documented; measured 17 Dec 2026 |
| S21 | `master.beats-midi-out` | `BEATS MIDI OUT` | MASTER, WHEEL to page | whether Beats play out of MIDI OUT: no, yes, or yes with the Orbit itself silent | 16 | code; documented; measured 17 Dec 2026 |
| S22 | `master.user-key-tuning` | `USER KEY TUNING` / `Key: -` | MASTER, WHEEL to page | the user tuning table: key; semitone; fine tune in 64ths | 20, 25, 29 | code; documented; measured 17 Dec 2026 |
| S23 | `master.song-start-stop` | `SONG START/STOP` | MASTER, WHEEL to page | whether MIDI Start and Stop run Beats | 16 | code; documented; measured 17 Dec 2026 |
| S24 | `master.global-tempo` | `GLOBAL TEMPO` / `bpm` | MASTER, WHEEL to page | tempo in BPM, or external clock below the lowest value | 16 | code; documented; measured 17 Dec 2026 |
| S25 | `master.beats-control` | `BEATS CONTROL` | MASTER, WHEEL to page | which Beats key (start, stop, mute); its note number | 16, 26 | code; documented; measured 17 Dec 2026 |
| S26 | `master.beats-mode` | `BEATS MODE` | MASTER, WHEEL to page | how tempo, X-Factor and preset follow a new beat number | 16 | code; documented; measured 17 Dec 2026 |
| S27 | `master.demo-sequence` | `DEMO SEQUENCE` / `Start` | MASTER, WHEEL to page | ENTER on "Start" plays the demo | 16 | code; documented; measured 17 Dec 2026 |
| S28 | `master.viewing-angle` | `VIEWING ANGLE` | MASTER, WHEEL to page | LCD viewing angle, −8 to +7 | 17 | code; documented; measured 17 Dec 2026 |
| S29 | `edit.preset-name` | `PRESET NAME` | EDIT, WHEEL to page | the preset's name, 12 characters | 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31 | code; documented; measured 17 Dec 2026 |
| S30 | `edit.instrument-pri` | `INSTRUMENT pri` | EDIT, WHEEL to page | primary instrument | 17 | code; documented; measured 17 Dec 2026 |
| S31 | `edit.instrument-sec` | `INSTRUMENT sec` | EDIT, WHEEL to page | secondary instrument | 17 | code; documented; measured 17 Dec 2026 |
| S32 | `edit.key-range` | `KEY RANGE` / `→` | EDIT, WHEEL to page | key range of the whole preset | 16, 22 | code; documented; measured 17 Dec 2026 |
| S33 | `edit.key-range-pri` | `KEY RANGE pri` / `→` | EDIT, WHEEL to page | key range of the primary layer | 16, 22 | code; documented; measured 17 Dec 2026 |
| S34 | `edit.key-range-sec` | `KEY RANGE sec` / `→` | EDIT, WHEEL to page | key range of the secondary layer | 16, 22 | code; documented; measured 17 Dec 2026 |
| S35 | `edit.tuning-coarse` | `TUNING coarse` / `pri: sec:` | EDIT, WHEEL to page | coarse tuning of each layer, ±36 semitones | 21, 30 | code; documented; measured 17 Dec 2026 |
| S36 | `edit.tuning-fine` | `TUNING fine` / `pri: sec:` | EDIT, WHEEL to page | fine tuning of each layer, ±1 semitone in 64ths | 21, 30 | code; documented; measured 17 Dec 2026 |
| S37 | `edit.volume` | `VOLUME` / `pri: sec:` | EDIT, WHEEL to page | volume of each layer | 20, 29 | code; documented; measured 17 Dec 2026 |
| S38 | `edit.pan` | `PAN` / `pri: sec:` | EDIT, WHEEL to page | pan of each layer, −7 to +7 | 21, 30 | code; documented; measured 17 Dec 2026 |
| S39 | `edit.alt-vol-envelope` | `ALT VOL ENVELOPE` / `pri: sec:` | EDIT, WHEEL to page | whether each layer uses its own envelope instead of the instrument's | 20, 29 | code; documented; measured 17 Dec 2026 |
| S40 | `edit.pri-vol-envelope` | `P: A H D S R` | EDIT, WHEEL to page | primary volume envelope: attack, hold, decay, sustain, release | 18, 21, 24, 27, 30 | code; documented; measured 17 Dec 2026 |
| S41 | `edit.sec-vol-envelope` | `S: A H D S R` | EDIT, WHEEL to page | secondary volume envelope: attack, hold, decay, sustain, release | 18, 21, 24, 27, 30 | code; documented; measured 17 Dec 2026 |
| S42 | `edit.delay` | `DELAY` / `pri: sec:` | EDIT, WHEEL to page | delay before each layer sounds | 20, 29 | code; documented; measured 17 Dec 2026 |
| S43 | `edit.sound-start` | `SOUND START` / `pri: sec:` | EDIT, WHEEL to page | how far into the sample each layer starts | 20, 29 | code; documented; measured 17 Dec 2026 |
| S44 | `edit.reverse-sound` | `REVERSE SOUND` / `pri: sec:` | EDIT, WHEEL to page | play each layer backwards | 20, 29 | code; documented; measured 17 Dec 2026 |
| S45 | `edit.solo-mode-pri` | `SOLO MODE pri` | EDIT, WHEEL to page | solo mode of the primary layer | 16 | code; documented; measured 17 Dec 2026 |
| S46 | `edit.solo-mode-sec` | `SOLO MODE sec` | EDIT, WHEEL to page | solo mode of the secondary layer | 16 | code; measured 17 Dec 2026 |
| S47 | `edit.portamento-rate` | `PORTAMENTO RATE` / `pri: sec:` | EDIT, WHEEL to page | portamento rate of each layer | 20, 29 | code; documented; measured 17 Dec 2026 |
| S48 | `edit.chorus` | `CHORUS` / `pri: sec:` | EDIT, WHEEL to page | chorus amount of each layer | 20, 29 | code; documented; measured 17 Dec 2026 |
| S49 | `edit.xfade-mode` | `XFADE MODE` | EDIT, WHEEL to page | how the layers share the keyboard: off, crossfade or switch | 16 | code; documented; measured 17 Dec 2026 |
| S50 | `edit.xfade-direction` | `XFADE DIRECTION` | EDIT, WHEEL to page | crossfade direction | 16 | code; documented; measured 17 Dec 2026 |
| S51 | `edit.xfade-balance` | `XFADE BALANCE` | EDIT, WHEEL to page | crossfade balance point | 16 | code; documented; measured 17 Dec 2026 |
| S52 | `edit.xfade-amount` | `XFADE AMOUNT` | EDIT, WHEEL to page | crossfade width | 16 | code; documented; measured 17 Dec 2026 |
| S53 | `edit.switch-point` | `SWITCH POINT` | EDIT, WHEEL to page | the key or value where the layers switch | 16 | code; documented; measured 17 Dec 2026 |
| S54 | `edit.filter-type-pri` | `FILTER TYPE pri` | EDIT, WHEEL to page | primary filter type | 16 | code; documented; measured 17 Dec 2026 |
| S55 | `edit.filter-pri` | `FILTER pri` / `Fc: Q:` | EDIT, WHEEL to page | primary filter cutoff and Q | 19, 30 | code; documented; measured 17 Dec 2026 |
| S56 | `edit.filter-type-sec` | `FILTER TYPE sec` | EDIT, WHEEL to page | secondary filter type | 16 | code; documented; measured 17 Dec 2026 |
| S57 | `edit.filter-sec` | `FILTER sec` / `Fc: Q:` | EDIT, WHEEL to page | secondary filter cutoff and Q | 19, 30 | code; documented; measured 17 Dec 2026 |
| S58 | `edit.aux-envelope-amount` | `AUX ENV AMT DLY` | EDIT, WHEEL to page | auxiliary envelope: amount; delay | 25, 29 | code; documented; measured 17 Dec 2026 |
| S59 | `edit.aux-envelope-shape` | `A: A H D S R` | EDIT, WHEEL to page | auxiliary envelope: attack, hold, decay, sustain, release | 18, 21, 24, 27, 30 | code; documented; measured 17 Dec 2026 |
| S60 | `edit.lfo1-shape` | `LFO1 SHAPE AMT` | EDIT, WHEEL to page | LFO 1 waveform; amount | 21, 29 | code; documented; measured 17 Dec 2026 |
| S61 | `edit.lfo1-rate` | `LFO1 RT DLY VAR` | EDIT, WHEEL to page | LFO 1 rate; delay; variation | 21, 25, 29 | code; documented; measured 17 Dec 2026 |
| S62 | `edit.lfo2-shape` | `LFO2 SHAPE AMT` | EDIT, WHEEL to page | LFO 2 waveform; amount | 21, 29 | code; documented; measured 17 Dec 2026 |
| S63 | `edit.lfo2-rate` | `LFO2 RT DLY VAR` | EDIT, WHEEL to page | LFO 2 rate; delay; variation | 21, 25, 29 | code; documented; measured 17 Dec 2026 |
| S64 | `edit.key-velocity-ctl` | `KEY/VELOCITY CTL` / `→` | EDIT, WHEEL to page | key and velocity patches: which of six; source; destination; amount | 16, 18, 20, 29 | code; documented; measured 17 Dec 2026 |
| S65 | `edit.realtime-ctl` | `REALTIME CTL` / `→` | EDIT, WHEEL to page | realtime patches: which of eight; source; destination | 16, 18, 25 | code; documented; measured 17 Dec 2026 |
| S66 | `edit.footswitch-ctl` | `FOOTSWITCH CTL` / `→` | EDIT, WHEEL to page | footswitch routing: which of three; destination | 16, 20 | code; documented; measured 17 Dec 2026 |
| S67 | `edit.pitch-bend-range` | `PITCH BEND RANGE` / `+/- semitones` | EDIT, WHEEL to page | pitch bend range, or "global" | 20 | code; documented; measured 17 Dec 2026 |
| S68 | `edit.pressure-amount` | `PRESSURE AMOUNT` | EDIT, WHEEL to page | amount of mono or poly key pressure | 17 | code; documented; measured 17 Dec 2026 |
| S69 | `edit.controller-amt-ab` | `CONTROLLER AMT` / `A: B:` | EDIT, WHEEL to page | amounts of controllers A and B | 19, 29 | code; documented; measured 17 Dec 2026 |
| S70 | `edit.controller-amt-cd` | `CONTROLLER AMT` / `C: D:` | EDIT, WHEEL to page | amounts of controllers C and D | 19, 29 | code; documented; measured 17 Dec 2026 |
| S71 | `edit.velocity-curve` | `VELOCITY CURVE` | EDIT, WHEEL to page | velocity curve, or "global" | 16 | code; documented; measured 17 Dec 2026 |
| S72 | `edit.keyboard-center` | `KEYBOARD CENTER` | EDIT, WHEEL to page | the key treated as the centre for keyboard modulation | 16 | code; documented; measured 17 Dec 2026 |
| S73 | `edit.keyboard-tuning` | `KEYBOARD TUNING` | EDIT, WHEEL to page | tuning table, including the user table | 16 | code; documented; measured 17 Dec 2026 |
| S74 | `edit.mix-output` | `MIX OUTPUT` | EDIT, WHEEL to page | output: Main, Sub 1 or Sub 2 | 16 | code; documented; measured 17 Dec 2026 |
| S75 | `edit.link-1` | `LINK 1 →` | EDIT, WHEEL to page | first linked preset: its key range; the preset, or off | 9, 13, 16 | code; documented; measured 17 Dec 2026 |
| S76 | `edit.link-2` | `LINK 2 →` | EDIT, WHEEL to page | second linked preset: its key range; the preset, or off | 9, 13, 16 | code; documented; measured 17 Dec 2026 |
| S77 | `edit.link-3` | `LINK 3 →` | EDIT, WHEEL to page | third linked preset: its key range; the preset, or off | 9, 13, 16 | code; documented; measured 17 Dec 2026 |
| S78 | `edit.save-preset` | `SAVE PRESET to` | EDIT, WHEEL to page | the user preset to write to; **ENTER overwrites it** | 16 | code; documented; measured 17 Dec 2026 |
| S79 | `beats.beat` | `B:   T:    X:` / the preset; MASTER and EDIT LEDs both on, ENTER flashing (steady while playing) | MASTER+EDIT | beat 00–99; tempo; X-Factor; preset (it is MIDI channel 16's) | 2, 7, 14, 16 | code; documented |
| S80 | `beats.song` | `S:   T:    X:` / `E:` and the Song event | MASTER+EDIT | Song 00–27; tempo; X-Factor; event number, what it does, how often | 2, 7, 14, 18, 24, 29 | code; documented |
| S81 | `demo` | `DEMO SEQ  1  2` / `ENTER=Stop >=Nxt` | MASTER, WHEEL to page, ENTER | which of the two demos plays (CURSOR < and >) | 10, 13 | documented; code |
| S82 | `credits` | `ORBIT V2` / `Development Team`, then one name or line to a screen, 23 in all; menu LEDs off, ENTER lit | MASTER+CURSOR >+EDIT | nothing | 0 | code |
| S83 | `diagnostics` | `DIAGNOSTICS` / a numbered test | power-on: CURSOR <+CURSOR > | the 13 tests, listed in [boot-and-firmware.md](boot-and-firmware.md) | 16 | code |

## Moves

"On the title" is where the cursor is when a menu opens, and where it stays while the wheel changes pages.

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `main` | | none | documented; code |
| M2 | `main`, `edit.*` | MASTER | `master.*` | opens the page last used; MASTER TUNE after power-on | `F0 18 0A 00 19 00 F7` | documented; code (0x6C18); measured 17 Dec 2026 (remote) |
| M3 | `master.*` | MASTER | `main` | | `F0 18 0A 00 19 00 F7` | documented; code (0x6C18) |
| M4 | `main`, `master.*` | EDIT | `edit.*` | opens the page last used; PRESET NAME after power-on | `F0 18 0A 00 19 01 F7` | documented; code (0x6C18); measured 17 Dec 2026 (remote) |
| M5 | `edit.*` | EDIT | `main` | | `F0 18 0A 00 19 01 F7` | documented; code (0x6C18) |
| M6 | `master.*`, `edit.*` | WHEEL up | next | on the title; stops at the last page | `F0 18 0A 00 19 05 F7` | documented; code; measured 17 Dec 2026 (remote) |
| M7 | `master.*`, `edit.*` | WHEEL down | prev | on the title; stops at the first page | `F0 18 0A 00 19 03 F7` | documented; code; measured 17 Dec 2026 (remote) |
| M8 | `master.*` | WHEEL down x26 | `master.master-tune` | on the title; from any page, because it stops at the first | `F0 18 0A 00 19 03 F7` | code |
| M9 | `edit.*` | WHEEL down x49 | `edit.preset-name` | on the title; from any page, because it stops at the first | `F0 18 0A 00 19 03 F7` | code |
| M10 | `main`, `master.*`, `edit.*` | MASTER+EDIT | `beats.*` | either button first; shows the beat or Song last chosen | none | documented; code (0x6B60) |
| M11 | `beats.*` | MASTER+EDIT | `main` | a playing beat goes on playing | none | documented; code (0x6C7E) |
| M12 | `beats.*` | WHEEL up | `beats.song` | on the beat number, turned past 99 | `F0 18 0A 00 19 05 F7` | documented; code |
| M13 | `beats.*` | WHEEL down | `beats.beat` | on the Song number, turned below 00 | `F0 18 0A 00 19 03 F7` | documented; code |
| M14 | `beats.*` | ENTER | same | starts or stops the beat or Song | `F0 18 0A 00 19 02 F7` | documented; code |
| M15 | `master.demo-sequence` | ENTER | `demo` | cursor on "Start" (stop 16) | `F0 18 0A 00 19 02 F7` | documented; code |
| M16 | `demo` | ENTER | `master.demo-sequence` | on the panel only: the demo doesn't listen to MIDI | none | documented; code (0x2270) |
| M17 | `master.send-midi-data` | ENTER | same | cursor on the data type (stop 16); sends the dump, and the cursor goes back to the title | `F0 18 0A 00 19 02 F7` | documented; code |
| M18 | `edit.save-preset` | ENTER | same | cursor on the destination (stop 16); **writes the preset**, and the cursor goes back to the title | `F0 18 0A 00 19 02 F7` | documented; code |
| M19 | `main`, `master.*`, `edit.*` | MASTER+CURSOR >+EDIT | `credits` | hold the first two, press EDIT last; only with Beats stopped | none | code (0x6B60, 0x6AEA) |
| M20 | `credits` | ENTER | `main` | | `F0 18 0A 00 19 02 F7` | code (0xE710) |
| M21 | `credits` | EDIT | `edit.*` | | `F0 18 0A 00 19 01 F7` | code (0x6C18) |
| M22 | `credits` | MASTER | `master.*` | | `F0 18 0A 00 19 00 F7` | code (0x6C18) |
| M23 | `off` | power-on: CURSOR <+CURSOR > | `diagnostics` | | none | code (0x2980, 0x6C66) |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Change a channel's preset | `main` | CURSOR to the channel, WHEEL to it; CURSOR to the preset number, WHEEL | documented |
| T2 | Change the MIDI mode or device ID | `master.midi-mode` | CURSOR to the mode (stop 16) or the ID (stop 29), WHEEL | documented; code |
| T3 | Send a part to another output, whatever its preset says | `master.mix-output` | pick the channel, then the output | documented |
| T4 | Dump presets or settings over SysEx | `master.send-midi-data` | pick the data, ENTER | documented |
| T5 | Follow an external clock | `master.global-tempo` | WHEEL down past 1 BPM to the external setting | documented |
| T6 | Let MIDI Start and Stop run Beats | `master.song-start-stop` | switch it on, **then open `beats.beat`**: Start and Stop work only while that screen shows | documented; code |
| T7 | Keep an edited preset | `edit.save-preset` | CURSOR to the destination, WHEEL to it, ENTER. Edits that aren't saved are temporary | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | M18 | overwrites the user preset shown, with no second question | documented; code |
| H2 | `diagnostics` | some tests wipe user memory (NV RAM, Auto Cycle, Auto Test, Initialize); leave by switching off | code |
| H3 | The Edit menu, while open | incoming program changes are ignored | documented; code |
| H4 | `demo` | **can be started over MIDI but not stopped**: while it plays the Orbit reads no MIDI at all, and the demos repeat until someone presses ENTER on the panel | code (0x2270–0x2298); documented (that they repeat) |
| H5 | Key-range, switch-point, keyboard-center, link, user-tuning, Beats-control and preset-name fields | a MIDI note played while the cursor is on one **changes its value** | code (0x8444); documented (for the name) |
| H6 | Changing the device ID (the MIDI MODE page) by remote | the next message must use the new ID | code (0x79EE) |

## Remote navigation

**Yes, for the main screen and both menus.** Press with `F0 18 0A dd 19 0s F7`, read with `F0 18 0A dd 17 F7`: the
answer carries the 32 characters, the cursor position and the LEDs, in about 16 ms [measured 10 and 17 Dec 2026: the read and
the MASTER, EDIT, Cursor and wheel presses; code: ENTER].

| ID | Rule for a script | Tag |
|---|---|---|
| N1 | **Know the mode from the LED byte**: MASTER only = Master menu, EDIT only = Edit menu, both = Beats, neither = main screen (or the credits, if ENTER is lit) | code (0x6E3A) |
| N2 | **Read it twice while a beat plays.** At each repeat of the pattern the two LEDs blink for about 75 ms (both on at the main screen, both off elsewhere), and a read in that moment gives the wrong mode | code (0x27EA–0x2818; the time is worked out, not measured) |
| N3 | **Read the cursor before every wheel step.** At 0 the wheel turns pages; anywhere else it changes a value | documented; code |
| N4 | Back to a page's title: press Cursor until the read shows 0. ENTER does it in one press, but only send it when the LED byte shows ENTER off; on the fields of SEND MIDI DATA, SAVE PRESET and DEMO SEQUENCE it acts instead. The main and Beats screens have no stop 0 | measured 10 Dec 2026 (the cursor goes round); code (the rest) |
| N5 | To reach page n from anywhere in a menu: wheel down past the first page, then up n − 1 | code |
| N6 | **When lost**: if one menu LED is lit, press that menu's button; if neither is and ENTER is lit, press ENTER. You are then on the main screen. Both lit on two reads means Beats, which needs hands. **No answer to the read** may mean a demo is playing | code |
| N7 | The Beats screen can't be opened or closed remotely, since a chord can't be sent. Once it is open, Cursor, the wheel and ENTER work on it | code |
| N8 | After a save or a preset dump, wait until the screen reads again before sending more: messages that arrive during it are thrown away | code (0x58A8) |

### Traps for a script

States and conditions that a script can't leave by itself. Never enter one with nobody at the unit.

| ID | Trap | Why | Can a script get in | Way out | Tag |
|---|---|---|---|---|---|
| X1 | `demo` | the unit reads no MIDI while a demo plays, and the demos repeat | **yes**: ENTER on the field of DEMO SEQUENCE (M15) | ENTER on the panel | code (0x2270) |
| X2 | `beats.*` | leaving takes MASTER+EDIT together, and a message carries one press | no, for the same reason | MASTER+EDIT on the panel | code (0x6C7E) |
| X3 | `diagnostics` | the tests run before normal operation; whether they read MIDI wasn't followed | no: buttons held at power-on | unknown; switch off | code; inferred (the way out) |

## Open questions

| ID | Question |
|---|---|
| Q1 | The main screen and all 77 Master and Edit pages have been seen on a unit, by remote. ENTER as "home", Beats, the demo, the credits and the diagnostics are from the code |
| Q2 | How the 13 diagnostics tests are stepped through and left has not been followed in the code |
| Q3 | How the V1 firmware's menus differ |


# Orbit 9090: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| W1 | E-mu, *Orbit V2 Operation Manual* | FI560 Rev. A, 1997, 140 pp. MIDI specifications: printed pp. 109–124 | [polynominal.com](https://www.polynominal.com/emu-orbit/emu-orbit-manual-v2.pdf) | the documented MIDI implementation, specifications |
| W2 | E-mu, *Orbit Operation Manual* | FI517 Rev. A, 1996, 130 pp. | [polynominal.com](https://www.polynominal.com/emu-orbit/emu-orbit-manual.pdf) | V1 differences |
| W3 | E-mu, *Proteus SoundEngine (Music Module) MIDI specification*, note 9 | | [dosdays.co.uk](https://dosdays.co.uk/media/e-mu/Proteus%20technical.txt) | the front panel request, data and switch press the Orbit inherited |
| W4 | E-mu, *SysEx specification for the Proteus 2000 family* | v2.2, 2003 | [archive.org](https://archive.org/details/synthmanual-e-mu-proteus-family-sysex-spec) | comparison: the later remote front panel protocol |
| W5 | E-mu, *Proteus (1) technical manual extract* | schematics rev D, June 1989 | [proteus.nekoweb.org](https://proteus.nekoweb.org/proteus1_schematics.pdf) | the family's hardware pattern |
| W6 | Studio Repair, "E-MU Orbit 9090 – Digital Circuitry" (board photo) | | [studiorepair.com](http://studiorepair.com/gallery/E-MU/Orbit/slides/E-MU_Orbit_9090_Mainboard__STUDIOREPAIR_06112101_1705179160.html) | chips |
| W7 | polynominal.com Orbit, Planet Phatt and Carnaval pages | | [polynominal.com](https://www.polynominal.com/emu-orbit/index.html) | model numbers (9090, 9095), shared hardware, DACs |

## Firmware builds read

None of these files are in this repo. Check your own copy against the SHA-256.

| ID | Build | File | Size (bytes) | SHA-256 | Where from |
|---|---|---|---|---|---|
| R1 | Orbit OS V2.00, even bytes (U23, "MSB") | EPROM dump | 262,144 | `193e62c6694fa071cb8175784c841b473d641f0d30ba57d20cde2427cb19e5e9` | a community archive of synth EPROM dumps |
| R2 | Orbit OS V2.00, odd bytes (U24, "LSB") | EPROM dump | 262,144 | `efcd07262cc9ae5f94e660217292e112f9e19e50ba1c9af6cae396e2528f42c3` | the same |
| R3 | R1 and R2 interleaved, even byte first: the 68000 image the addresses refer to | made from R1 + R2 | 524,288 | `991da68445e2d9cc8a51b3f63082c8087152fc6fa31753f5d161355c7bbc8745` | |

## Tools

| ID | Tool | Use |
|---|---|---|
| T1 | capstone (68000) and our own Python scripts | a linear disassembly (it loses sync in data areas), string and absolute-address scans |
| T1a | Ghidra 12.2 with its own 68000 module | the whole image: functions seeded from the vectors and from the jump tables inside the code, cross-references, the C-compiled parts decompiled; the parameter descriptors decoded with a short Python script |
| T2 | A MIDI interface and a Python script | every "measured" row |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| Y1 | [E-mu's Proteus SoundEngine MIDI specification](https://dosdays.co.uk/media/e-mu/Proteus%20technical.txt) (W3) | the remote panel commands themselves, for product `04` |
| Y2 | [Sound Quest MIDI Quest](https://www.squest.com/Products/MidiQuest13/Instruments/E-MUOrbit/index.html) | a commercial librarian/editor listing the Orbit (the documented SysEx) |
| Y3 | ["Orbedit" (discussed on Gearspace)](https://gearspace.com/threads/orbedit-software-for-e-mu-orbit.1272405/) | preset editing over the documented SysEx; no mention of the panel commands found |
