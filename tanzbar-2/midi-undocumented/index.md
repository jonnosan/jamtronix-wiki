# MFB Tanzbär 2: undocumented MIDI

## Summary

MFB never published the bytes of its SysEx. The sample-transfer protocol is known from the source of a third-party
uploader, [linuxbender/tanzbaer-2-app](https://github.com/linuxbender/tanzbaer-2-app) (a Web MIDI page, commit of
9 Apr 2026), read for this page; nothing here was sent to a unit by us. The pattern dump and the OS update file are not
decoded.

## Messages

### Sample transfer

All rows: reported ([linuxbender/tanzbaer-2-app](https://github.com/linuxbender/tanzbaer-2-app), its built `assets/index-lWsYMitQ.js`), unless a row says otherwise.

| ID | Message | Bytes | Meaning |
|---|---|---|---|
| X1 | Frame | `F0 00 21 0B 0A 00 cmd … F7` | `00 21 0B` MFB; `0A 00` probably the model (the Tanzmaus sample tool uses `04 00`: inferred) |
| X2 | Open a slot (`02`) | `F0 00 21 0B 0A 00 02 cc s1 s0 n1 n0 F7` | slot number `s` and block count `n`, each as two 7-bit bytes, high first; `cc` a 7-bit CRC over those four bytes |
| X3 | Sample data (`04`) | `F0 00 21 0B 0A 00 04 cc a1 a0` + 48 bytes + `F7` (59 bytes) | 16 samples, each 16-bit word as three bytes (bits 15–14, 13–7, 6–0); `a` the message's number within its section (0–1023), two 7-bit bytes; `cc` a CRC over `a` and the data |
| X4 | Next section (`03`) | `F0 00 21 0B 0A 00 03 F7` | starts a further section of up to 128 blocks, in place of `02` |
| X5 | Section end (`05`) | `F0 00 21 0B 0A 00 05 F7` | after each section |
| X6 | End (`06`, then `07`) | `F0 00 21 0B 0A 00 06 F7` about 1 s after the last section, then `F0 00 21 0B 0A 00 07 F7` about 2 s later | closes the transfer |
| X7 | Blocks | 128 samples a block, eight `04` messages; 128 blocks a section | |
| X8 | CRC | starts at 0, one 7-bit step per byte; the same routine as in MFB's own Tanzmaus sample tool ([francoisromain/tanzmaus-specs](https://github.com/francoisromain/tanzmaus-specs/blob/main/sysex.md)) | reported |
| X9 | Pacing | about 21 ms between messages, 0.4 s after each section end, each section at least about 1.7 s | |
| X10 | Audio | mono, 16-bit signed, 44.1 kHz (the app resamples to it) | |
| X11 | Slot numbers | 208 slots, 16 for each of the 13 sample instruments in the order Voice 1–3, Crash 1–2, closed and open hi-hat, Clap, Perc 1, Rim shot, Perc 2, Ride, Perc 3; slots 0–79 are sent as they are, 80–207 as 128–255, which the app labels a second flash chip | |
| X12 | Slot lengths | the app caps slots 0–3 at 22,000 samples (0.5 s), 4–11 at 44,000, the rest at 88,000 (2 s); the manual allows 8 s a sample, so the app's limits may come from the Tanzmaus | reported; origin inferred |

The CRC step, in C (restated from the app's code): `d ^= (c << 1) & 0xFF; if (d & 0x80) d ^= 9;
c = (d ^ (c & 0x78) ^ ((c << 4) & 0xFF) ^ ((c >> 3) & 0x0F)) & 0x7F;`, for each byte `d` with `c` the running CRC.

### Other SysEx

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | Pattern dump | sent on Shift + key 8, to USB or MIDI; layout not published, and whether the unit takes it back is not documented | documented (sent); layout not found |
| U2 | OS update | a `.syx` from MFB's Bootloader tool, only in the update loader; format not decoded | documented (route); format not found |

## How it was found

From MFB's two manuals and from the code of [linuxbender/tanzbaer-2-app](https://github.com/linuxbender/tanzbaer-2-app),
read as text; the Tanzmaus comparison from [francoisromain/tanzmaus-specs](https://github.com/francoisromain/tanzmaus-specs).
Nothing was sent to a unit.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the unit answers anything during a sample transfer, or the protocol is one-way as the app treats it |
| Q2 | The real sample-slot lengths and how the 8 s limit relates to the app's 0.5–2 s caps |
| Q3 | The pattern dump's layout, and whether sending it back restores patterns |
| Q4 | Whether `0A 00` is a model and device number, and whether the unit answers a Universal Identity Request |
| Q5 | The OS file's frame: whether it resembles the Tanzmaus OS file's `00 21 0B 04 00 01` frames ([francoisromain/tanzmaus-specs](https://github.com/francoisromain/tanzmaus-specs/blob/main/reverse/firmware.md)) |
