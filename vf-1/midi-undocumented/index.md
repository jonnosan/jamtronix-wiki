# BOSS VF-1: undocumented MIDI

**Not yet studied (no firmware read).** The VF-1's program has not been disassembled, so nothing here says what the
firmware accepts beyond the MIDI Implementation. What is known beyond the documents comes from two places: the 1.13
update files, which are themselves SysEx under the VF-1's model ID [code], and owners' reports [reported]. Nothing
here has been sent to a unit.

## Summary

- **The update is a SysEx stream the documents don't describe**: DT1 messages to `F0 41 00 00 23 12` with a
  four-byte address in a window at `10 00 00 00`, taken only in the power-on `Flash Update` mode [code; documented
  (the mode)]. Full format in [boot-and-firmware.md](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md).
- **Dumps changed after the MI was written**: from 1.12 each patch carries its common area twice, and 1.10 already
  has 202 user patches [reported; inferred].
- **NRM(TAP)**, the tap-tempo source mode added in 1.12, has no documented value [reported].
- No remote front panel, display read, identity reply or test mode is known from any document or report. That is
  an absence of evidence, not a finding: the firmware has not been read [documented (absence)].

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| N1 | `F0 41 00 00 23 12 10 aa bb 00 <256 nibbles> sum F7` | update data: 128 bytes of program, as nibbles high first, to a four-byte address. 512 of them in each file, `aa bb` running from `00 00` to `07 7E` with `bb` going up by 2 each time (in 7-bit arithmetic, one step = 256 nibble addresses). Device ID `00`, i.e. panel DEV. ID 1; whether the loader checks it is not known | code; inferred (device ID) |
| N2 | `F0 41 00 00 23 12 10 08 00 00 <20 nibbles> sum F7` | closes each update file: five 16-bit values in nibbles, `0000`, `FFFF`, `001p` (p = the piece number, below), `0000`, and a check value that makes the 16-bit sum of the file's 64 KiB plus itself zero | code |
| N3 | piece numbers in N2 | `0011` to `001E` for files 01 to 14, `0010` for file 16; no file 15 exists (see [boot-and-firmware.md](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md)) | code; inferred (no 15) |
| N4 | ASSIGN SOURCE MODE NRM(TAP) | a third source mode, offered from 1.12: a footswitch tapped four times sets the target (for example Master BPM) from the interval. Its stored value is probably `02`, after NORMAL `00` and TOGGLE `01` | reported ([owners' group thread 519](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/519/)); inferred (the value) |
| N5 | PATCH dump, 1.12 and later | each patch is three DT1 messages, 585 bytes: the common area (`00 00`–`01 23`), then the common area again with the start of the parameters (`00 00`–`01 73`), then the rest (`01 74`–`03 03`). A dump of all 202 user patches is 118,170 bytes, plus the edit buffer and two SCR messages | reported ([owners' group thread 1107](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1107/), [Ryan's VF-1 Editor manual](https://synth-diy.org/yg-archives2/raw/BOSSVF1/files/3_VF-1-Editor-MANUAL-0.10.3.pdf)) |
| N6 | PATCH dump, 1.10 and 1.00 | 410 bytes a patch (no repeat). A unit on 1.10 sent 83,256 bytes (202 patches); another sent 82,436 bytes, which fits 200 patches, i.e. 1.00 | reported ([owners' group thread 1159](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1159/), [thread 1107](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1107/)); inferred (1.00) |
| N7 | Patch bytes past the documented ones | a dumped patch runs to `03 03` (388 nibble addresses), past the highest documented parameter (`02 73`). What the rest holds is not known | inferred (from a shared patch file and the MI) |
| N8 | RQ1 for one patch | answered with 410 bytes on 1.12 (messages two and three of N5), only on the BULK LOAD page | reported ([Ryan's VF-1 Editor manual](https://synth-diy.org/yg-archives2/raw/BOSSVF1/files/3_VF-1-Editor-MANUAL-0.10.3.pdf)) |

## How it was found

N1–N3: by parsing the fifteen 1.13 update files (Standard MIDI Files, format 0) with a small SysEx reader: every one
of the 7,695 messages passes the Roland checksum, and the check value in N2 was recomputed for every file [code].
N4–N8: from owners' posts in the BOSS VF-1 owners' group (2001–2019, archived at
[synth-diy.org](https://synth-diy.org/yg-archives2/group/BOSSVF1/)), from
[Ryan's VF-1 Editor manual](https://synth-diy.org/yg-archives2/raw/BOSSVF1/files/3_VF-1-Editor-MANUAL-0.10.3.pdf),
and from one patch file shared there, whose four messages we parsed [reported; inferred].

A firmware read would look for the SysEx handler of model `00 23`: which commands besides `11` and `12` it takes,
what the write-only area at `20 00 00` maps to, whether it answers an identity request, the loader behind
`Flash Update`, and any key or display path reachable over MIDI.

## Open questions

| ID | Question |
|---|---|
| Q1 | Does the firmware take any SysEx beyond RQ1 and DT1 (a remote panel, a display read, an identity reply)? Not studied. |
| Q2 | Does the loader check the device ID, the piece number and the check value of N2, and what does it do on a mismatch? |
| Q3 | What is NRM(TAP)'s stored value? |
| Q4 | What do the patch bytes past `02 73` hold? |
| Q5 | Does writing to `10 xx xx` without an SCR change the sound at once on every version (W10 in [midi-documented.md](https://wiki.jamtronix.com/vf-1/midi-documented/index.md))? |
