# Behringer DSP1000P: documented MIDI implementation

What the manual documents, restated in our own words. The last section says where the firmware differs from the
chart.

## Sources

The user manual's MIDI implementation chart and controller table, and its "MIDI control" section (details in
[sources.md](https://wiki.jamtronix.com/dsp1000p/sources/index.md)). There is no separate SysEx document for the DSP1000P.

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | Channel | one MIDI channel, set on the MIDI menu's first page (a small `c`); `0` (shown as `-`) switches MIDI off | documented |
| C2 | Omni | the second MIDI page (`O`): receive/transmit on all channels | documented |
| C3 | Controller mode | the third page (`C`): 0 off, 1 receive only, 2 transmit only, 3 both | documented |
| C4 | Program-change mode | the fourth page (`P`): 0 off, 1 receive only, 2 transmit only, 3 both | documented |
| C5 | Store enable | the fifth page (`S`): 1 lets CC 28 overwrite a preset over MIDI; off at power-on | documented |

## Messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| M1 | Program change 0–99 | recall a preset (1–100) | chart | documented; code (clamped to < 100) |
| M2 | CC 20 | effect (algorithm) 0–31; loads that effect's default parameters | controller table | documented; code |
| M3 | CC 21 | variation 0–31 | controller table | documented; code |
| M4 | CC 22 | engine: 0 couple, 1 left, 2 right (which side CC 23–27 change) | controller table | documented; code |
| M5 | CC 23 / CC 24 | Edit A / Edit B (algorithm-dependent; on the delay presets, the delay time and the feedback) | controller table | documented; code |
| M6 | CC 25 / CC 26 / CC 27 | EQ low, EQ high (0–32 = −16 to +16), mix 0–100 | controller table | documented; code |
| M7 | CC 28 | store the current settings to preset *value* + 1 (only when store-enable is on) | manual | documented; code |
| M8 | CC 29 | the IN/OUT (bypass) state | controller table | documented; code |
| M9 | CC 30 | the Mix-mode state | controller table | documented; code |
| M10 | Clock, transport, SPP, notes, bend, pressure | not used | chart | documented; code (real-time bytes dropped in the UART ISR) |
| M11 | SysEx | the chart marks it ✕ both ways | chart | documented; **but the firmware has an undocumented set — see [midi-undocumented.md](https://wiki.jamtronix.com/dsp1000p/midi-undocumented/index.md)** |

Exactly CC 20 through CC 30 are acted on (eleven controllers); the firmware's control-change handler rejects any
other controller number [code]. Bit 0 of the controller and program-change modes is receive and bit 1 is send: the
receive filter drops CCs unless the controller mode is 1 or 3, and program changes unless the program-change mode
is 1 or 3 [code].

## Backing up and restoring presets as CCs

The manual describes archiving presets by recording the CCs the unit sends for a preset, and restoring them by
playing those CCs back, then storing on the panel or letting CC 28 store them [documented]. The firmware has this
path, one preset at a time. (A whole-unit dump can also be loaded back, through the panel's receive mode: see
[midi-undocumented.md](https://wiki.jamtronix.com/dsp1000p/midi-undocumented/index.md#loading-a-dump-back).) All read from the code, untested on a unit.

| ID | Step | Settings | What happens | Tag |
|---|---|---|---|---|
| B1 | back up | program-change mode 1 (receive only), controller mode 2 or 3 (send) | send program change *n* (0–99): the unit loads preset *n* + 1 and answers with that preset as CCs: CC 20 effect, CC 21 variation, CC 22 = 1, CC 23–27 for the left engine, CC 22 = 2, CC 23–27 for the right engine, CC 22 = the active side (then 0 if coupled), and last **CC 28 = *n***. Program changes 0–99 in turn back up all 100 presets with no panel action | code |
| B2 | restore to the same slots | controller mode 1 or 3, store enable (`S`) = 1 on the panel | play the recorded CCs back: each set rebuilds the current settings and its closing CC 28 stores them to the slot they came from | code |
| B3 | restore by hand | controller mode 1 or 3, store enable 0 | play one preset's CCs (CC 28 is then ignored), then STORE, choose a slot, STORE | documented; code |

- Values round-trip exactly: the unit keeps mix (and Edit A on four of the effects) at half resolution, sends it
  doubled and halves it again on receipt [code].
- The CCs can follow each other at full MIDI speed: CC 20 loads the effect's defaults at once, and the algorithm
  is loaded into the DSP about 80 ms later from the settings as they stand then, so CC 21–27 sent straight after
  CC 20 are kept [code].
- Store enable is off after every power-on, so B2 needs that one panel step each session [documented; code].

## Where the unit differs from the documents

| ID | The document | The firmware | Tag |
|---|---|---|---|
| D1 | the chart marks SysEx ✕ sent and received, though the manual's MIDI setup documents a panel-started bulk dump, sent and received | the firmware also answers four undocumented SysEx commands, among them a whole-unit dump on request (`4F`) ([midi-undocumented.md](https://wiki.jamtronix.com/dsp1000p/midi-undocumented/index.md)) | documented; code |
| D2 | the "MIDI menu" has five pages | there are **six**: the manual itself describes a sixth page `d` for the SysEx dump after saying there are five | documented (the sixth page is described); code |
| D3 | page `d` = 1 receives a SysEx dump | it does, and more than the manual says: it writes all 1 KB (every preset and the MIDI settings), checks no checksum, and restarts the unit when done. A dump made on another MIDI channel is ignored unless Omni is on; with its device byte changed to `7F` it always loads ([midi-undocumented.md](https://wiki.jamtronix.com/dsp1000p/midi-undocumented/index.md#loading-a-dump-back)) | code; run in an emulator, 23 Dec 2026 |
| D4 | to archive presets, set program-change mode 0 and controller mode 3, then choose each preset with the wheel: it sends its parameters as CCs | it does, as the manual says: each preset chosen sends its full CC set, ending in CC 28 = its number less one. With program changes sent too (mode 2 or 3), only the program change goes out. Editing on the panel sends the CC of what was turned. The CC set is also the reply to a received program change (B1) | code; run in an emulator, 23 Dec 2026 |
| D5 | pitch semitones (CC 24) run 0–24 | CC 24 accepts **25** (the panel stops at 24): +13 semitones, and with positive cents it reads past the end of the semitone table, giving a garbage pitch | code |
