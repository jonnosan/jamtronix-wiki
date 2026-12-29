# SR18: undocumented MIDI

Everything firmware V1.02 accepts over MIDI beyond the documented dump and restore, and what it does not. The
SysEx parser and command addresses are **image offsets** in V1.02; the rest say **runtime**. SDRAM code runs at
image offset − 0x14 below image 0x10016 and − 0x1E above it ([hardware.md](https://wiki.jamtronix.com/sr18/hardware/index.md)).

Facts read from code and then confirmed on a unit are tagged `measured`; the rest say `code`.

> **Caution before sending anything.** This firmware is a debug build with its asserts live, so a message a handler
> dislikes may stop the unit with `file.c:line expression` scrolling on its LCD until it is power cycled. The
> property commands write without replying, so nothing on the wire tells you whether a write worked — you have to
> observe the effect.

## Summary

| ID | Find | Tag |
|---|---|---|
| X1 | The SysEx parser accepts two headers: Alesis SR18 **and Akai XR20** | code |
| X2 | Six command bytes are accepted; **two (`02`, `07`) are an undocumented parameter interface** | code |
| X3 | **`07` `SYX_CMD_CONTROL_BATCH`**: set properties by ID, in batches; **not gated** on anything | **measured 15 Dec 2026** |
| X4 | **`02`**: the same, streaming (applied every 4 bytes, before `F7`); not gated | code |
| X5 | `04`, `05`, `06`: the backup's header, data packets and end; **gated on RESTORE mode** | **measured 15 Dec 2026** |
| X6 | **No read command of any kind**: nothing replies with memory or parameters | code |
| X7 | `03`, the firmware-update command, is **not** accepted by the running application | code |
| X8 | **63 property IDs are known**, so the effects, the per-pad mix and the setup menus can all be set remotely — none of which the manual offers | **measured 15 Dec 2026** |
| X9 | **No remote front panel**: no message injects a key, and nothing transmits the display | code |
| X10 | **The backup dump has no MIDI trigger**: only the System Setup page starts it | code |
| X11 | **Hidden effect-edit pages** (reverb, compressor, EQ) send a `07` batch of their effect's properties; unreachable in this build | code |

Everything above is the **stock** surface. An unofficial build adds a command `0x08` **monitor** that gives the
read path X6 lacks (peek/poke/call) and, host-side over it, the remote key injection X9 rules out and a reflash
X7 rules out — see [firmware-v2.07.md](https://wiki.jamtronix.com/sr18/firmware-v2.07/index.md). [measured 18 Dec 2026]

## Messages

### Headers

From the byte-by-byte parser at image 0x139FC, a state machine that resets to idle on any byte out of place [code]:

All rows: code (the parser at image 0x139FC), unless a row says otherwise.

| ID | Header | For |
|---|---|---|
| H1 | `F0 00 00 0E 2D <cmd> … F7` | Alesis (`00 00 0E`), product `2D`: the SR18 |
| H2 | `F0 47 6E <cmd> … F7` | Akai (`47`), product `6E`: the XR20 |

### Commands

The dispatch at image 0x13A70 accepts exactly these; any other value resets the parser [code]:

All rows: code (the dispatch at image 0x13A70), unless a row says otherwise.

| ID | `cmd` | What it does |
|---|---|---|
| C1 | `00` | resets the parser |
| C2 | **`02`** | **streaming property set**: `02` then repeated `<id> <v0> <v1> <v2>`. Its collector (image 0x13842) acts on every 4 bytes without waiting for `F7`; same value encoding and setter as C6 |
| C3 | `04` | **backup header**: two NUL-terminated strings, the **firmware and sound ROM versions** — one unit sent `V1.02` and `V1.06d` [measured 15 Dec 2026]. On restore, its handler reads none of the message's bytes [code] |
| C4 | `05` | **`SYX_CMD_BACKUP_PACKET`**: the backup's data packets (an assert at `file\restore.c:322` names it) |
| C5 | `06` | **end of backup**: a 2-byte block count checked against the packets received (error 5 on mismatch), then the restore closes |
| C6 | **`07`** | **`SYX_CMD_CONTROL_BATCH`**: sets properties (below) |

The backup commands go through a dispatcher at image 0x0D8EE, and `04`'s handler (image 0x0D72A) requires the
filesystem to be in **RESTORE mode**; the two property commands are gated on nothing [code]. The dispatcher
branches `< 5` to 0xD934, `== 5` to 0x0D864 and `== 6` to a `CALL` of 0x0D790, an ordinary function that decodes
the block count, so **all six commands are consumed, and none of them requests anything** [code]. The backup format
is in [boot-and-firmware.md](https://wiki.jamtronix.com/sr18/boot-and-firmware/index.md).

### `SYX_CMD_CONTROL_BATCH` (`07`) — verified on a unit

```
F0 00 00 0E 2D 07   [ 02 <id> <v0> <v1> <v2> ] [ 02 … ] …   F7
```

| ID | Rule | Tag |
|---|---|---|
| B1 | Records are exactly 5 bytes; up to **25** fit in one message (the receive buffer is 128 bytes) | code |
| B2 | Byte 0 of every record must be `02`; anything else aborts the whole batch and nothing after it is applied | code |
| B3 | `<id>` is bounds-checked (image 0x0D08C); an out-of-range id is **skipped and the batch carries on** | code |
| B4 | Value = `v0 \| (v1 << 7) \| (v2 << 14)`, 21 bits, least significant first, **sign-extended** (so negative values work for pan, tuning and dB) | code |
| B5 | Each record goes to the setter (image 0x0D12C), which calls the property's handler and raises a change notification. **No reply, ever** | code |
| B6 | **Nothing set this way is saved.** A power cycle reverts it; only the panel's own save makes a setting persist | **measured 15 Dec 2026** |

**How it was proven.** `SETUP_MIDI_THRU` (`0x3B`) was chosen because its effect is observable over MIDI alone:
with MIDITHRU on, a note sent to MIDI IN is echoed from MIDI OUT. `02 3B 00 00 00` stopped the echo and
`02 3B 01 00 00` restored it [measured 15 Dec 2026].

### The property IDs

Recovered from the `Property` structs in the image, not guessed. Each 24-byte struct holds its **handler** (a
runtime code address, called by the message dispatcher at runtime 0xFFA097BE) as its first word, a pointer to its
name at 0x08, and its `Id` at 0x0C. **All 63 handler words are function entries** [code]. The structs for ids
`0x01`–`0x0E` and `0x25`–`0x3F` are in L1 data SRAM at runtime 0xFF8079BC–0xFF807F8C (e.g. `PROGRAM_BNK` at
0xFF807CA4), and those for `0x0F`–`0x24` in SDRAM data at runtime 0x401870–0x401A68 [code]. **63 IDs, a dense
ascending run:**

All rows: code (the property table), unless a row says otherwise.

| ID | Range | Properties |
|---|---|---|
| P1 | `0x01`–`0x13` | `FX_REVERB_` ENABLE, INPUTLEVEL, FILTER0_ENABLE, FILTER0_FREQ, FILTER1_ENABLE, FILTER1_FREQ, FEEDBACK, DAMPING, WIDTH, PREDELAY, NEARLY, EARLYLEVEL, NCOMB, NALLPASS, GATE_ENABLE, GATE_THRESHOLD, GATE_ATTACK, GATE_HOLD, GATE_RELEASE |
| P2 | `0x14`–`0x19` | `FX_COMPRESSOR_` ENABLE, THRESHOLD, ATTACK, RELEASE, RATIO, GAIN |
| P3 | `0x1A`–`0x23` | `FX_EQ_` ENABLE, BAND0_FREQ, BAND0_GAIN, BAND1_FREQ, BAND1_GAIN, BAND1_Q, BAND2_FREQ, BAND2_GAIN, BAND2_Q, BAND3_FREQ |
| P4 | `0x24` | not matched to a name; `FX_EQ_BAND3_GAIN` by position [inferred] |
| P5 | `0x25`–`0x32` | `PROGRAM_` BNK, **PAD (`0x26`)**, SOUND, MIXLVL, MIXPAN, TUNE, AMPLATK, AMPLDCY, AMPLREL, FILTFREQ, ASNMODE, **MIXDEST (`0x30`)**, MIXFXLVL, MIXEQ |
| P6 | `0x33`–`0x38` | `SETUP_RECORD_` QUANTIZE, GATE, SWING, CLICK, CLICKVOL, VELOCITY |
| P7 | `0x39`–`0x3F` | `SETUP_MIDI_` CLOCKIN, CLOCKOUT, **THRU (`0x3B`)**, PGMCHANGE; `SETUP_PANEL_BACKLIGHT`, `SETUP_BATTERY_THRESHOLD`, `SETUP_TEMPO_MODE` |

**Finding the table without knowing the data base.** The names sit contiguously in read-only data, so the
*differences* between their offsets form a signature; a run of pointers sharing those differences locates the
table, and the base falls out of the match. Two traps: the pointers are **strided** by the struct size rather than
adjacent, and **value-name tables** (enum labels such as `SOFT`, `LOUD`, `GROUP1`) have the same shape — they are
told apart by the handler field, a real function address for a property and a small integer for an enum.

### Notes on specific properties

| ID | Finding | Tag |
|---|---|---|
| S1 | **`PROGRAM_MIXDEST` (`0x30`) is the Main/Aux output routing**, and the stored values are **0-based: 0 = Main, 1 = Aux**, where the panel uses the number buttons 1 and 2 (the page shows `MAIN` or `AUX`) | **measured 15 Dec 2026** |
| S2 | `PROGRAM_PAD` (`0x26`) selects which pad the other `PROGRAM_*` writes apply to | **measured 15 Dec 2026** |
| S3 | **Each `PROGRAM_*` handler writes one byte of the current pad's voice record**: MIXLVL `+0x9`, MIXPAN `+0xA`, AMPLATK `+0xB`, AMPLDCY `+0xC`, AMPLREL `+0xD`, TUNE `+0xE`, FILTFREQ `+0xF`, ASNMODE `+0x10`, MIXDEST `+0x11`, MIXEQ `+0x12`, MIXFXLVL `+0x13`. These are the fields the drum-kit file stores, so its value ranges apply ([file-formats.md](https://wiki.jamtronix.com/sr18/file-formats/index.md)) | code |
| S4 | `PROGRAM_TUNE`'s handler clamps to −12…+12 semitones; `PROGRAM_MIXDEST`'s (runtime 0xC0DE) stores the value as a raw byte with **no range check** | code |
| S5 | **There is no MIDI-channel property.** `SETUP_MIDI_*` is exactly CLOCKIN, CLOCKOUT, THRU and PGMCHANGE, and no channel property exists anywhere in the image, so the per-layer channels **cannot be set this way** — only from the panel, or through a restore of a built setup ([boot-and-firmware.md](https://wiki.jamtronix.com/sr18/boot-and-firmware/index.md)) | code |
| S6 | Each `SETUP_*` property is a get/set pair on one field of the saved setup (bus message 0x40000F get, 0x400010 set): e.g. THRU is setup byte `0x03`, BACKLIGHT `0x53` (0 off … 10 full) | code |
| S7 | `PROGRAM_SOUND` changes the current pad's sound: the same note went silent with one value and played another sound with a second. The value is **not** the sound's position in the sound ROM's table; its numbering is not worked out | measured 19 Dec 2026 |

### The hidden effect-edit pages

The EFFECTS key steps through a four-page list — the normal EFFECTS page, then **`REVERB EDIT`, `COMPRESSOR EDIT`
and `EQ EDIT`** — only if the byte at runtime 0x42EB2C is set (0x15C30). Nothing in the image writes that byte and
no pointer to it exists, so those pages cannot be reached in this build. On them, SAVE/COPY sends that effect's
whole property set out of MIDI OUT as a `F0 00 00 0E 2D 07 [02 id v0 v1 v2]… F7` batch (runtime 0x165DC →
0xD1A0) [code]. That looks like the maker's voicing tool for the effect presets, and the reason the `07` receiver
exists [inferred].

### What can't be done over MIDI

| ID | Question | Answer | Tag |
|---|---|---|---|
| N1 | Read a parameter or memory | no: both property commands are writes with no reply and no address | code |
| N2 | Get factory patterns, kits or samples out | no. The only outbound bulk path is the backup, which walks the **serial flash** in 64-byte blocks over SPI and skips free blocks: user patterns, songs, setup and user kits. The factory content is on the **parallel flash**, read only by the audio engine's streaming cache | code |
| N3 | Start a firmware update from the running app | no: `03` is not in the dispatch, so only the boot loader takes update blocks | code |
| N4 | **Trigger the backup dump remotely** | **no.** `BackupStart` (runtime 0x04) and `BackupSend` (0xCE) each have exactly one caller, the System Setup page's message handler (`ui\uisysset.c`, runtime 0x1A46E). On a key-down message with key code 0x29 — REC by the manual's page 17, inferred — and no backup running, it starts the backup, then sends one packet per periodic message until the end, showing `SENDING` / `MIDI`. Key messages come only from the panel (N5) | code |
| N5 | **Press a key remotely** (half of a remote panel) | no. The panel is a 6-row key matrix scanned by a timer interrupt (runtime 0xFFA0B388) into RAM that nothing else writes; the main loop turns changes into key-down, key-up and dial messages on the message bus, and **that loop is the only place in the image that posts them** (all 79 broadcast call sites checked). No MIDI path writes the key state or posts a key message | code |
| N6 | **Read the screen remotely** (the other half) | no: no transmit path carries display text ([midi-documented.md](https://wiki.jamtronix.com/sr18/midi-documented/index.md), "What it transmits") | code |
| N7 | **Select a pattern or a song** | no MIDI path at all: not Song Select (ignored), not a CC, not a note, not a property. Program Change selects kits only | code |

What remote control there is: notes, bass bend, Program Change for kits (with PROG CHANGE on),
Start/Continue/Stop and SPP (with CLOCK IN on), and the `02`/`07` property writes. A whole configuration — setup,
patterns, songs, kits — can also be written by a restore, which needs RESTORE mode entered at the panel and replaces
all user memory.

## How it was found

The V1.02 update file was unpacked (see [boot-and-firmware.md](https://wiki.jamtronix.com/sr18/boot-and-firmware/index.md)); the image turned out to be a
Blackfin boot stream, so it was loaded into Ghidra (with a Blackfin module) block by block at the runtime address
each block header gives, and decompiled; GNU binutils built for `bfin-elf` served for spot disassembly. The strings
came first: this is a debug build, so asserts carry file, line and the expression itself, and they named
`SYX_CMD_BACKUP_PACKET`, `SYX_CMD_CONTROL_BATCH` and the handler `OnPropetySysEx` (the maker's spelling). The parser,
dispatch and handlers were then read from their own entry points, so each command byte is the value the code
compares against, not a guess.

**The property IDs** came from the `Property` structs in initialised data, located by the difference-signature
method described above.

**The receive path and the remote-panel answer** came from following every byte from the UART ring through the
parser's tables to the message bus, listing every handler registered on the bus and every call site that posts a
message, and every caller of the one transmit routine.

**The hardware verification** (15 Dec 2026) was done by sending to a unit and observing effects, because nothing
replies: `SETUP_MIDI_THRU` was toggled and the MIDITHRU echo watched; `PROGRAM_MIXDEST` was changed and the result
heard on the outputs; and the backup format was confirmed by restoring a config and reading the value back from the
panel. Captures were taken before and after each change and diffed.

**Method notes** that may save time on other devices:

- **Prefer a check the data can fail.** The 7-bit packing was settled by asking which scheme makes a checksum come
  out, not by which output looks plausible.
- **Beware a check that cannot fail.** Two different checksum relations on these packets both hold perfectly and
  are algebraically the same statement, true of any data whatsoever. Which byte is the checksum had to be settled by
  behaviour instead.
- **A checksum cannot see where high bits go.** Moving bit 7 between the bytes of one packed group keeps the sum,
  and a packer that inverts its unpacker round-trips anyway. Text in the payload, which never carries bit 7, settles
  the order.
- **Look for boot-stream block headers before inferring a memory map.** A Blackfin image that is a boot stream
  carries every block's runtime address; deltas inferred from call targets or switch tables can be off by a few
  bytes per block and still look right, because "every switch-table entry lands in code" survives a small shift.
- **A uniform array makes a wrong data delta look right**: off by a multiple of the record size, it still lands on
  "a valid struct". Pin it by the array's ends, or by what the code does with the address.

## Open questions

| ID | Question |
|---|---|
| Q1 | Which pad index is the kick (a test deliberately set all twelve at once, so the index was never isolated) |
| Q2 | The value range of each effect property; the pad properties' ranges follow from the kit file and `MIXDEST` is measured |
| Q3 | SPP past the end of a pattern (the wrap modulo its length), and SPP in Song mode, are read from code only ([midi-documented.md](https://wiki.jamtronix.com/sr18/midi-documented/index.md), D2) |
| Q4 | The remote-panel negative rests on the message bus being the only route from the parser to the UI. The parser's own actions call nothing but the bus, the SysEx parser and the transmit routine, so the gap (a direct call from L1 code the disassembly did not follow) is small |
