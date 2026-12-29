# Bass Station II: undocumented MIDI

What the firmware does on MIDI beyond Novation's documents, read from the firmware images. The rows tagged
*measured* were also tried on one unit running build 696 (v4.15), over USB; the rest were not. Anchored on the AFX build **4.14.19 (675)**, with the pre-AFX build (reports v1.605), **4.14 (673)** and
**4.15 (696)** compared to date each feature. "Since (diff)" means the version was pinned by comparing those
images; "Since (guide)" means the oldest image read already had it, so the date is Novation's, not ours.

> **Three of these messages can do lasting harm.** Class `0x75` and command `04` overwrite the synth's calibration in flash
> at once, with no check, and class `0x74` changes what `0x75` stores. None of them is for tuning. Don't send them. [code]

## Summary

| ID | Find | Since | Tag |
|---|---|---|---|
| X1 | The SysEx dispatcher reads **byte[5] as a message-CLASS selector**: `0x33`, `0x70`, `0x71`, `0x74`, `0x75` — the documents only ever show `0x33` | ≤pre-AFX | code |
| X2 | **`F0 00 20 29 00 71 00 33 F7` reboots the synth into its update bootloader** (sets a battery-backed flag, then a CPU reset); a firmware file starts with the same command, with a version field added | ≤pre-AFX | code |
| X3 | Class `0x70` = a **version query**: the bootloader's and the application's version words, five nibbles each | ≤pre-AFX | code; measured 17 Dec 2026 |
| X4 | Class `0x74` = **analogue calibration and key-velocity tables** (read, set one, load), class `0x75` = **write the calibration to flash**. Not tuning; **do not send** | ≤pre-AFX | code |
| X5 | Undocumented class-`0x33` commands: **`04`/`44`** globals block write/read (**`04` overwrites the wheel calibration**), **`45`** panel-report mode, **`46`** LED and display lamp test | ≤pre-AFX | code |
| X6 | **`50`** = set the AFX overlay bank over SysEx (the SysEx twin of NRPN 0:112) | v4.14 (diff) | code; measured 17 Dec 2026 |
| X7 | v4.15 adds an **eight-command overlay-editor block `51`–`58`**, including **read-back** commands (`54` reads a 16-byte config slot, `58` reads the MIDI channel) | v4.15 (diff) | code; measured 17 Dec 2026 (`54`, `58`) |
| X8 | The BS2 **answers a Universal Device Identity Inquiry** (undocumented) | ≤pre-AFX | code; measured 17 Dec 2026 |
| X9 | The AFX overlay commands `49`–`4F` were **added in v4.14** (absent in the pre-AFX image); their 106-byte body decodes to an 81-byte slot ([file-formats.md](https://wiki.jamtronix.com/bass-station-2/file-formats/index.md)) | v4.14 (diff) | code |
| X10 | **No remote front panel**: nothing reads the 7-segment display or injects a panel key over MIDI | all | code |
| X11 | **Ten NRPNs not in the guide change the patch**: 0:81, 83, 85, 88, 92, 94, 95, 102, 103, 104 (T8) | not dated | measured 17 Dec 2026 |

## Messages

### The message-class selector (byte[5])

Every frame is `F0 00 20 29 00 <class> …`. After matching the 5-byte prefix `F0 00 20 29 00`, the dispatcher
switches on byte[5]. The set is byte-identical across the pre-AFX and all AFX builds [code]:

| ID | byte[5] | what it does | tag |
|---|---|---|---|
| C1 | `0x33` `'3'` | the documented patch/config/overlay command set (byte[6] = proto 0, byte[7] = command) | code |
| C2 | `0x70` `'p'` | version query → a `0x70` reply, 19 bytes: bootloader version word, then application version word (five nibbles each; build 675 = `00 00 06 07 05`), then `0C 01`. A unit on build 696 answered `F0 00 20 29 00 70 00 00 05 01 08 00 00 06 09 06 0C 01 F7`, the same twice: bootloader word `0x518`, application `0x696` | code; measured 17 Dec 2026 |
| C3 | `0x71` `'q'` | **reboot into the bootloader** (see X2 and [boot-and-firmware.md](https://wiki.jamtronix.com/bass-station-2/boot-and-firmware/index.md)); gated on length ≥ 9, byte[6] = 0, byte[7] = `0x33` | code |
| C4 | `0x74` `'t'` | **analogue calibration.** Length 7 = read (31-byte reply, 24 of the 32 calibration bytes); 9 = set one calibration byte (`nn` 0–31, `vv`), effective at once; 264 = load one of two 128-value tables that turn key speed into velocity (RAM only). **Not tuning. Do not send the 9- or 264-byte form** | code |
| C5 | `0x75` `'u'` | **writes the 32-byte analogue calibration from RAM to flash**, replacing what the factory stored. No arguments, no check. **Do not send** | code |

Any other byte[5] value is dropped.

### Undocumented class-`0x33` commands (byte[7])

Alongside the documented commands ([midi-documented.md](https://wiki.jamtronix.com/bass-station-2/midi-documented/index.md)), these are present but undocumented
[code]:

All rows: code, unless a row says otherwise.

| ID | cmd | behaviour | since |
|---|---|---|---|
| D1 | `04 00 <16 bytes>` | overwrites the **globals block** and stores it: MIDI channel, master tune, input gain, two settings not identified, and the **pitch and mod wheel calibration** (bytes 6–15). The length is not checked, so a short message stores leftovers from the receive buffer. The calibration needs bytes above `7F`, which SysEx cannot carry. **Do not send** | ≤pre-AFX |
| D2 | `44` | reads the globals block; the 18-byte reply holds only the first 8 of its 16 bytes, so it is not a backup. A unit answered `F0 00 20 29 00 33 00 04 00 02 40 00 05 01 00 06 00 F7` (measured 17 Dec 2026; not decoded) | ≤pre-AFX |
| D3 | `45 01 01` / `45 01 00` | panel-report mode on / off (RAM only). While on, controls that have no CC are sent as `F0 00 20 29 00 33 00 45 00 cc hh ll F7`, and SAVE does nothing on the unit | ≤pre-AFX |
| D4 | `46 01` / `46 02` / `46 00` | lamp test: every LED and display segment lit / a changing pattern / off | ≤pre-AFX |
| D5 | `50 nn` | set the AFX overlay bank (internal parameter 0x68 = NRPN 0:112 over SysEx) | v4.14 (diff) |
| D6 | `51`–`58` | v4.15 overlay-editor block over a table of 16-byte records, numbered 1–25 and stored per bank by `4A`: `51` clear-all, `52` clear-one, `53` write-16, **`54` read-16 back** (26-byte reply, sent as command `53`), `55`/`56` set one value each in the overlay in use, `57` select, **`58` returns the MIDI channel** (10-byte reply) | v4.15 (diff) |

The patch-dump commands also accept **two message lengths** — 122 bytes (`0x7a`) and 154 bytes (`0x9a`) — the longer
being the current form; both are parsed [code]. Commands `0x42`/`0x43` are unimplemented in every build.

### Universal SysEx

| ID | message | behaviour | tag |
|---|---|---|---|
| U1 | **Device Identity Inquiry** `F0 7E <dev> 06 01 F7` (dev `0x7F` = broadcast) | the synth **replies** with a 17-byte Identity Reply `F0 7E 00 06 02 00 20 29 33 00 00 00 vv vv vv vv F7` — manufacturer `00 20 29`, **family `0x0033`**, member `0x0000`, the last four bytes are the build number, one digit each (675 = `00 06 07 05`). Undocumented. A unit answered `F0 7E 7F 06 01 F7` with `… 00 06 09 06 F7`, build 696 (the panel's own version display was not compared) | code (template read directly); measured 17 Dec 2026 |
| U2 | **MTS real-time single-note tuning** `F0 7F <id> 08 02 …` | accepted into the 9 tuning tables (see midi-documented T1); `7F 7F 7F` = no-change is skipped, table ≥ 9 rejected | code |
| U3 | master volume (`7F … 04 01`), GM on/off, MMC, non-real-time tuning (`7E … 08 xx`) | **not handled** — only U1 and U2 on the universal path | code |

### Tried on a unit

One unit, build 696 (v4.15), over USB, 17 Dec 2026. Each change was judged by reading the current patch back with
`40` (154-byte dump) and the overlays with `4F` before and after.

| ID | What was sent | Result | Tag |
|---|---|---|---|
| T1 | NRPN 0:112, banks 0–8, then `4F 00`–`19` in each | every bank read. Banks 1–4 hold 25 used overlays each and 5–8 are blank (flag `FF`), as the guide gives the defaults. With bank 0 every overlay reads as zeros | measured 17 Dec 2026 |
| T2 | the same, reading the patch dump | the bank number is stored in the patch: byte 125 of the 154-byte dump holds bank × 8 | measured 17 Dec 2026 |
| T3 | `50 nn` | **does the same as NRPN 0:112**: the same overlays, the same patch byte | measured 17 Dec 2026 |
| T4 | `54 NN` | silent with bank 0. With any bank 1–8 it **answers for NN 0 to 25** (26-byte reply, command byte `53`), so NN 0 answers too, though the code numbers the records 1–25. Entry 0 is `00 78 0C 79 0A 7A 27 7B 5B 7B 79 7C 02 7D 05 7F`, entries 1–25 are all `7F`. The table was the same in every bank compared (all 26 entries in banks 1 and 4). What entry 0 means is not known | measured 17 Dec 2026 |
| T5 | `58` | `02` in every bank. The unit was set to MIDI channel 2, which fits the code's reading (the channel); no other channel was tried | measured 17 Dec 2026; inferred (that it is the channel) |
| T6 | `46 01`, then `46 00` | no MIDI sent within 1 s, and no CC or NRPN sent afterwards | measured 17 Dec 2026 |
| T7 | `41 00`–`7F` | all 128 patches returned, as 154-byte dumps | measured 17 Dec 2026 |
| T8 | every CC 0–119 (except 6, 38 and 96–101) and NRPN 0:0–127, at values 0, 1, 64 and 127 | **78 CCs and 41 NRPNs change the patch dump.** Ten of those NRPNs are not in the guide's list: **0:81, 83, 85, 88, 92, 94, 95, 102, 103, 104**. What each does to the sound was not judged; 0:81 and 0:85 are the sub-oscillator settings the code has behind FUNCTION with the oscillator buttons ([menu-map.md](https://wiki.jamtronix.com/bass-station-2/menu-map/index.md), Q4) | measured 17 Dec 2026; code (0:81, 0:85) |
| T9 | NRPN MSB 1–7, every number, values 1 and 127 | no change to the patch dump | measured 17 Dec 2026 |

The overlay commands' measured behaviour (move and clear, unsaved edits) is in [midi-documented.md](https://wiki.jamtronix.com/bass-station-2/midi-documented/index.md), W5–W7.

## How it was found

Four firmware images were decoded from their SysEx-stream distribution files and placed as ARM Cortex-M3 images
at `0x08003020` ([boot-and-firmware.md](https://wiki.jamtronix.com/bass-station-2/boot-and-firmware/index.md)), then disassembled and decompiled. The receive
path was followed from the generic MIDI byte parser (which buffers `F0`…`F7` and hands each complete frame to a
callback) to the SysEx dispatcher, and the class/command switches read off directly.

Each feature's **version** was dated by comparing the images: the AFX overlay commands `49`–`4F` and the bank-
select `50` are absent in the pre-AFX image and present from build 673 (v4.14); the editor block `51`–`58` is
absent in 675 and present in 696 (v4.15). Features already in the oldest (pre-AFX) image — the message-class
architecture, the Identity Reply, the config/settings commands — can only be dated to "≤ pre-AFX" from the images;
where Novation's own guides name a version (greeting, microtuning, the v2.5 NRPNs) that is used instead.

## Open questions

| ID | Question |
|---|---|
| Q3 | What globals bytes 2 (NRPN 64:7, 0–12) and 4 (NRPN 64:20) do; the `44` reply in D2 is not decoded |
| Q6 | Whether sending `71` actually drops a unit into the loader (risky — recovery is the loader itself) |
| Q7 | What entry 0 of the `54` table means (T4), and whether `54` and `58` read live state or the last value written |
| Q8 | Why a moved overlay's source and a cleared slot still read as used ([midi-documented.md](https://wiki.jamtronix.com/bass-station-2/midi-documented/index.md), W5) |
| Q9 | What the ten NRPNs not in the guide (T8) do to the sound |
