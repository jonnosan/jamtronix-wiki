# MFB Tanzmaus: undocumented MIDI

## Summary

MFB never published the bytes of its SysEx. Three messages are known from other people's work, restated here and not
checked by us: the **bank dump**, decoded from captures by [Windfisch/tanzmaus-reversing](https://github.com/Windfisch/tanzmaus-reversing)
(2020); the **sample upload**, read from the source of MFB's sample tool by
[francoisromain/tanzmaus-specs](https://github.com/francoisromain/tanzmaus-specs/blob/main/sysex.md); and the **OS
file**, decoded by the same project ([firmware.md](https://github.com/francoisromain/tanzmaus-specs/blob/main/reverse/firmware.md)).
That project's author says it was written with AI help and may hold errors. Our read of OS 1.63 confirms the OS file's
checksum, finds two more received commands, and shows the unit never replies ([X8](#X8), [X9](#X9)).

## Messages

| ID | Message | Bytes | Function | Tag |
|---|---|---|---|---|
| X1 | Bank dump frame | `F0 00 21 0B 00 03 00 00 ss [pp] … F7` | `00 21 0B` MFB; `00 03 00 00` probably the model; `ss` counts 0–13 within a pattern; `pp`, the pattern number, only when `ss` is 0; then 7-bit packed payload | reported ([Windfisch/tanzmaus-reversing](https://github.com/Windfisch/tanzmaus-reversing)) |
| X2 | Bank dump size | 16 patterns × (13 messages of 317 bytes + one of 84) | 67,280 bytes a bank, by that count | reported; total inferred |
| X3 | Sample: pick slot (`06`) | `F0 00 21 0B 04 00 06 nn F7` | `nn` the slot, 0–15; the instrument (SP1 or SP2) is carried by the page addresses | reported ([francoisromain/tanzmaus-specs](https://github.com/francoisromain/tanzmaus-specs/blob/main/sysex.md)) |
| X4 | Sample: data (`05`) | `F0 00 21 0B 04 00 05 aL aH ii` + 48 bytes + `cc F7` | a 14-bit page address (low first), sub-frame `ii` 0–10, 24 samples as low and high 7 bits, a 7-bit CRC over everything after `F0`; 11 frames a page of 264 samples | reported |
| X5 | Sample: end (`07`) | `F0 00 21 0B 04 00 07 F7` | ends the upload | reported |
| X6 | Sample rules | one-way, no reply; 22 ms between messages; OS 1.6 or later, sequencer stopped, Rec and Real lights off | | reported |
| X7 | OS frame (`01`) | `F0 00 21 0B 04 00 01 00 aH aL` + 38 bytes + `k0 k1 k2 F7` (52 bytes) | address high first, counting from 1; 38 bytes of 7-bit packed image; a 21-bit XOR-linear checksum over address and payload; the last data frame shorter, then a header frame whose address is the frame count | reported ([francoisromain/tanzmaus-specs](https://github.com/francoisromain/tanzmaus-specs/blob/main/reverse/firmware.md)) |
| X8 | Two more received commands, `02` and `04` | `F0 00 21 0B 04 00 02 …` and `F0 00 21 0B 04 00 04 ss …` (`ss` 0–3) | `04` is accepted and does nothing: its handler at `0x08008024` only returns. `02` is a bulk-data loader: it finds its own framing inside the message, rebuilds 14- and 16-bit fields from 7-bit bytes and checks them with the same 7-bit CRC as the sample upload ([X4](#X4); the routine at `0x08000B4C`), into a buffer of about 640 bytes; what that data is was not traced | code (1.63) |
| X9 | No replies | nothing in the receiver sends; the MIDI output is only set up at start, and no handler compares `7E`, so there is no answer to an Identity Request | | code (1.63) |

The CRC step (restated from the sample tool's source as the project gives it): for each byte `d` with `c` the running
CRC, from 0: `d ^= c << 1; if (d & 0x80) d ^= 9; c = (d ^ (c & 0x78) ^ (c << 4) ^ ((c >> 3) & 15)) & 0x7F`. The
[Tanzbär 2](https://wiki.jamtronix.com/tanzbar-2/midi-undocumented/index.md#X8)'s sample transfer uses the same routine.

## How it was found

Not by us: from the two projects linked on each row. Their findings were read, not tried; nothing was sent to a unit.

## Open questions

| ID | Question |
|---|---|
| Q1 | The bank dump's two possible checksum bytes and its one unknown byte ([Windfisch/tanzmaus-reversing](https://github.com/Windfisch/tanzmaus-reversing)) |
| Q2 | Whether `00 03 00 00` (dump) and `04 00` (sample and OS) are a model number and device number, and why they differ |
| Q3 | What the data that command `02` loads is ([X8](#X8)) |
