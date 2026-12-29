# BOSS VF-1: undocumented MIDI

What the 1.13 program takes and sends beyond the MIDI Implementation, read from its code [code], and what the update
files and owners' reports add [code; reported]. **Nothing here has been sent to a unit.** CPU addresses are given as
`0x…`; SysEx addresses as bytes.

## Summary

- **The received SysEx surface is the documented one, plus a screen read.** The parser takes only Roland `RQ1` and
  `DT1` under model `00 23` with the unit's device ID, and routes `DT1` to the documented areas and nothing else
  (U1–U5) [code].
- **A flag set only on the MIDI BULK LOAD page gates it** (U3): without the page, only `DT1` to the utility area,
  the edit buffer, the individual area and the SCR are taken, plus one `RQ1` [code]. This is the rule the documents
  state, in exact form [documented; code].
- **`RQ1` to `7F 00 00` answers with the screen**, a 136 × 32 bitmap, on any page (U6); it also takes model ID
  `00 0C` (U7) [code; untested]. There is **no message that presses a key**, no identity reply and no way into the
  test modes over MIDI (U8) [code]. So the screen can be read remotely but the panel can't be worked.
- **The update is a SysEx stream the documents don't describe**: DT1 messages to `F0 41 00 00 23 12` with a
  four-byte address in a window at `10 00 00 00`, taken only by the loader in the power-on `Flash Update` mode
  (N1–N3) [code; documented (the mode)]. Format in [boot-and-firmware.md](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md#the-update-files-113),
  the loader in [boot-and-firmware.md](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md#the-update-loader).
- **A power-on key combination makes the unit send its own program** over MIDI (U9) [code; untested].
- **Dumps changed after the MI was written**: from 1.12 each patch carries its common area twice, and 1.10 already
  has 202 user patches [reported; inferred]. **NRM(TAP)**, the tap-tempo source mode added in 1.12, has no
  documented value [reported].

## Received SysEx surface

From the receive state machine and its dispatch in the 1.13 program [code].

| ID | Item | What the code does | Tag |
|---|---|---|---|
| U1 | Parser (`0x2700A`) | takes `F0 41 dev 00 23 cmd aa bb cc … sum F7` byte by byte (state at `0x204846`, data into `0x2044E8`). `dev` must equal the unit's device ID (held at `0xFFFC08`); `cmd` must be `11` (RQ1) or `12` (DT1); the address is three bytes. Any other header byte drops the message silently. Data and checksum together may be at most 255 bytes; a longer message is dropped with an error | code |
| U2 | Check (`0x26E98`) | refuses a message whose address or size was cut short, one with fewer than two data bytes, or one that arrives while the unit is busy, and tests the Roland checksum; the outcomes are accepted, checksum error, format error and busy, which fit the screen messages `CHECK SUM ERROR!` and `MIDI FORMAT ERR!` ([menu-map.md](https://wiki.jamtronix.com/vf-1/menu-map/index.md#E3)) | code; inferred (which outcome shows which message) |
| U3 | **BULK-LOAD-READY gate** (`0x26F0C`, flag `0x202C7C`) | the flag is set only while UTILITY > MIDI > MIDI BULK LOAD is open. Flag clear: only `DT1` whose address starts `08` (utility), `10` (edit buffer), `20` (individual area) or `60` (SCR), and `RQ1` to exactly `7F 00 00` (U6), are taken; anything else is ignored. Flag set: every `DT1` and `RQ1` goes on | code; documented (the rule, [midi-documented.md](https://wiki.jamtronix.com/vf-1/midi-documented/index.md#U1)) |
| U4 | `DT1` routing (`0x26C72`) | by the first address byte: `00`–`03` user A, `04`–`07` user B, `08` utility, `10` edit buffer, `20` individual write-only area, `60` SCR, `70` PWR, as documented. No other area exists: no write reaches the program, the key matrix or the screen | code |
| U5 | `RQ1` reply (`0x25FB4`) | answers with `DT1` messages from the same map, only with the gate open | code; documented |
| U6 | **`RQ1` to `7F 00 00`: screen read** (`0x261AC`) | accepted on any page. It copies the whole screen, 136 × 32 pixels, with the routine at `0x1ECC` from the screen's copy in SRAM at `0x200032`, packs each 17-byte row into 20 seven-bit bytes, and sends the 640 bytes in a run of SysEx messages. The framing of the reply and what the request's size field does were not worked out | code; untested |
| U7 | Model ID `00 0C` | taken in place of `00 23`, but only for `RQ1` to `7F 00 00`; perhaps the ID of a Roland service tool | code; inferred (its purpose); untested |
| U8 | Not there | no message presses a key or turns the knob: nothing in the map reaches the key ports (`0xFFFFD6`, `0xFFFFD7`) or the key state. No Universal SysEx (identity request) is handled. The test and service modes start only from keys held at power-on ([boot-and-firmware.md](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md#K10)) | code |
| U9 | Program dump (sent) | with UTILITY + CATEGORY held at power-on the unit sends its own program over MIDI, in 15 pieces, with a `(FAST)` form ([boot-and-firmware.md](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md#K8)); the message format was not worked out | code; untested |

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| N1 | `F0 41 00 00 23 12 10 aa bb 00 <256 nibbles> sum F7` | update data: 128 bytes of program, as nibbles high first, to a four-byte address. 512 of them in each file, `aa bb` running from `00 00` to `07 7E` with `bb` going up by 2 each time (in 7-bit arithmetic, one step = 256 nibble addresses). They fill the loader's 64 KiB staging buffer, not the flash directly. Device ID `00`, i.e. panel DEV. ID 1; whether the loader checks it is not known | code; inferred (device ID) |
| N2 | `F0 41 00 00 23 12 10 08 00 00 <20 nibbles> sum F7` | closes each update file: five 16-bit values in nibbles, `0000`, `FFFF`, `001p` (p = the piece number, below), `0000`, and a check value that makes the 16-bit sum of the file's 64 KiB plus itself zero. The loader tests that sum and writes the piece to block p ([L3–L5](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md#the-update-loader)) | code |
| N3 | piece numbers in N2 | `0011` to `001E` for files 01 to 14, `0010` for file 16; no file 15 exists (see [boot-and-firmware.md](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md)) | code; inferred (no 15) |
| N4 | ASSIGN SOURCE MODE NRM(TAP) | a third source mode, offered from 1.12: a footswitch tapped four times sets the target (for example Master BPM) from the interval. Its stored value is probably `02`, after NORMAL `00` and TOGGLE `01` | reported ([owners' group thread 519](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/519/)); inferred (the value) |
| N5 | PATCH dump, 1.12 and later | each patch is three DT1 messages, 585 bytes: the common area (`00 00`–`01 23`), then the common area again with the start of the parameters (`00 00`–`01 73`), then the rest (`01 74`–`03 03`). A dump of all 202 user patches is 118,170 bytes, plus the edit buffer and two SCR messages | reported ([owners' group thread 1107](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1107/), [Ryan's VF-1 Editor manual](https://synth-diy.org/yg-archives2/raw/BOSSVF1/files/3_VF-1-Editor-MANUAL-0.10.3.pdf)) |
| N6 | PATCH dump, 1.10 and 1.00 | 410 bytes a patch (no repeat). A unit on 1.10 sent 83,256 bytes (202 patches); another sent 82,436 bytes, which fits 200 patches, i.e. 1.00 | reported ([owners' group thread 1159](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1159/), [thread 1107](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1107/)); inferred (1.00) |
| N7 | Patch bytes past the documented ones | a dumped patch runs to `03 03` (388 nibble addresses), past the highest documented parameter (`02 73`). What the rest holds is not known | inferred (from a shared patch file and the MI) |
| N8 | RQ1 for one patch | answered with 410 bytes on 1.12 (messages two and three of N5), only on the BULK LOAD page | reported ([Ryan's VF-1 Editor manual](https://synth-diy.org/yg-archives2/raw/BOSSVF1/files/3_VF-1-Editor-MANUAL-0.10.3.pdf)) |

## How it was found

U1–U9: from a disassembly and decompilation of the 1.13 program (Ghidra with an H8 module; see the
[Ghidra quick start](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md#ghidra-quick-start)), following the parser to its check, its dispatch and
the routines behind it, and the start modes to the keys that pick them [code]. N1–N3: by parsing the fifteen 1.13
update files (Standard MIDI Files, format 0) with a small SysEx reader: every one of the 7,695 messages passes the
Roland checksum, and the check value in N2 was recomputed for every file [code].
N4–N8: from owners' posts in the BOSS VF-1 owners' group (2001–2019, archived at
[synth-diy.org](https://synth-diy.org/yg-archives2/group/BOSSVF1/)), from
[Ryan's VF-1 Editor manual](https://synth-diy.org/yg-archives2/raw/BOSSVF1/files/3_VF-1-Editor-MANUAL-0.10.3.pdf),
and from one patch file shared there, whose four messages we parsed [reported; inferred].

## Open questions

| ID | Question |
|---|---|
| Q1 | The screen reply (U6): how its 640 bytes are framed into messages, and what the request's size field changes. |
| Q2 | Does the loader check the device ID of N1? (The piece number and the check value it does use: [L3, L5](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md#the-update-loader).) |
| Q3 | What is NRM(TAP)'s stored value? |
| Q4 | What do the patch bytes past `02 73` hold? |
| Q5 | Does writing to `10 xx xx` without an SCR change the sound at once on every version (W10 in [midi-documented.md](https://wiki.jamtronix.com/vf-1/midi-documented/index.md))? |
| Q6 | The format of the program dump (U9). |
