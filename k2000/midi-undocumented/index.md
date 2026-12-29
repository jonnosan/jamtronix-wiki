# Kurzweil K2000R, K2500R and K2600R: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for this device describes.

## Summary

None found. The K2000 OS 2.0J was read off line: its receive code checks the documented header, `F0 07 dd 78`, and its object dispatcher carries out Kurzweil's documented message types, among them the remote panel in both directions (button events in, screen text and graphics out), with a Sample Dump Standard receiver beside it ([below](#receive-envelope-in-the-k2000-20j-code)); four non-standard type bytes are not worked out (code). The K2500 and K2600 OS were triaged (container, boot stub, memory map), not disassembled in full, and no unit was tried. The remote panel and screen read are documented by Kurzweil ([midi-documented.md](https://wiki.jamtronix.com/k2000/midi-documented/index.md#remote-panel-and-screen)); what others have measured while using them is below. The Pong game's notes on channel 16 are described by Kurzweil's support FAQ, though not by the manual ([midi-documented.md](https://wiki.jamtronix.com/k2000/midi-documented/index.md#channel-and-real-time-messages), [menu-map.md](https://wiki.jamtronix.com/k2000/menu-map/index.md#states)).

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | none found | — | — |

### Receive envelope in the K2000 2.0J code

Addresses are of 2.0J at its run-time base, `0x100000` ([B4](https://wiki.jamtronix.com/k2000/boot-and-firmware/index.md#B4)).

| ID | Item | Where | What | Tag |
|---|---|---|---|---|
| H1 | Receive code | `0x15B1CC`–`0x15B788`, bytes from `0x15B3E8` | the block that receives incoming SysEx; `0x15B1CC` itself is a byte-compare helper, and the enclosing routine's start is not cleanly bounded | code |
| H2 | Start and end | `0x15B618`, `0x15B620` | `F0` begins a message, `F7` ends it | code |
| H3 | Manufacturer | `0x15B5E4` | compared with `07`, Kurzweil | code |
| H4 | Product | `0x15B5B4` | compared with `78`: the documented product byte applies to the K2000, which [psobot/k2000](https://github.com/psobot/k2000) had verified only on a K2500 | code |
| H5 | Device ID | `0x15B58C`, `0x15B5D0` | compared with the stored SysEx ID, with `7F` accepted as any, as Kurzweil documents ([V2](https://wiki.jamtronix.com/k2000/midi-documented/index.md#V2)) | code |
| H6 | Branch on the ID byte | `0x15B5E4` | Kurzweil's `07` goes to the object dispatcher ([H7](#H7)); the universal non-real-time `7E` goes to the sample dump receiver ([H9](#H9)) | code |
| H7 | Object dispatcher | `0x15B788`, values read as 7-bit groups, most significant first, by `0x15B630` | a chain of compares on the message-type byte; what each branch does matches Kurzweil's documented types: `00` sends an object, `01` loads one into RAM (after an exists check at `0x15E3C4` and an allocation at `0x15D332`), `04`–`0F` the object and bank operations | code; the names from the documents |
| H8 | Remote panel, carried out | `14` → `0x101722`; `15` `0x15D1D0`, `16` `0x15D1F4`, `17` `0x15D218`, `18` `0x15D23C` | PANEL reads button codes in a loop and hands each to the user-interface event routine, as if pressed; ALLTEXT, PARAMVALUE, PARAMNAME and GETGRAPHICS each open a reply, read their own source, the screen text (`0x15326E`), the parameter value (`0x1532C4`), the parameter name (`0x15333C`) and the graphics buffer (`0x153450`) in that order, send it byte by byte (`0x15C29E`; opened at `0x15C4E6`, sent through `0x15C2EA`, closed at `0x15C46E`) and close the reply: the documented remote panel works in both directions | code |
| H9 | Sample Dump Standard receiver | `0x160300`, values read as 7-bit groups, least significant first, by `0x15FE20` | header (`01`), data packets (`02`) with a checksum at `0x15F92C` answered by ACK (`0x15FFCC`) or NAK (`0x15FFA6`), request (`03`), and WAIT, NAK and ACK (`7C`, `7E`, `7F`); `0x10BED0`, also called after a header, keeps a seven-entry history of MIDI events for the MIDI Scope monitor | code; the standard named from its behaviour |

The order `F0`, `07`, device ID, `78` and a type byte matches the documented frame ([V1](https://wiki.jamtronix.com/k2000/midi-documented/index.md#V1)). Strings in the image corroborate the documented object model: object and bank dump prompts, a per-sample dump, a bad-object error and a MIDI Scope monitor that names every incoming message type (code).

### Practical notes from others

| ID | Note | Tag |
|---|---|---|
| N1 | ALLTEXT answers in about 132 ms (321 bytes) and GETGRAPHICS in about 963 ms (2,561 bytes) on a K2000R; there is no partial-screen request, so a remote reads the text first and the graphics only when the text changed | reported ([lentferj/k2kremote](https://github.com/lentferj/k2kremote)) |
| N2 | the GETGRAPHICS layer omits the text characters; a full picture is the text drawn over the graphics | reported ([lentferj/k2kremote](https://github.com/lentferj/k2kremote)) |
| N3 | a gap of at least 120 ms between SysEx messages keeps a K2000R responsive | reported ([lentferj/k2kremote](https://github.com/lentferj/k2kremote)) |
| N4 | the whole protocol, screen read included, works on the K2000, K2500 and K2600 from one Python client | reported ([psobot/k2000](https://github.com/psobot/k2000)) |
| N5 | the effects unit's SysEx travels on the scanner's serial line inside the K2000, not on MIDI | reported ([rommix0/kurzweil-k2000-reborn](https://github.com/rommix0/kurzweil-k2000-reborn)) |

## How it was found

The K2000 OS 2.0J image was disassembled in Ghidra and the receive parser read for its header checks ([Ghidra quick start](https://wiki.jamtronix.com/k2000/boot-and-firmware/index.md#ghidra-quick-start)). A pitfall for others: the `cmpi` chain of the VAST DSP-name lookup at `0x115C48` compares bytes from `01` to `44` and can look like a type switch, but each case loads a DSP block-name string; judge a dispatcher by what each case does, not by its constants. Also read the remote and library projects ([psobot/k2000](https://github.com/psobot/k2000), [lentferj/k2kremote](https://github.com/lentferj/k2kremote)), the emulator's design notes ([rommix0/kurzweil-k2000-reborn](https://github.com/rommix0/kurzweil-k2000-reborn)), MAME's driver and Kurzweil's support pages.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the K2 answers a Universal Identity Request, and with what |
| Q2 | Whether message types between `11h` and `14h`, or above `19h`, do anything |
| Q3 | Whether the boot loader listens to MIDI at all |
| Q4 | What the non-standard type bytes `78`, `79`, `7C` and `7E` do in the object dispatcher ([H7](#H7)) |
| Q5 | Whether DUMP and LOAD keep every documented detail (offsets, sizes, both data forms); the branches were matched to the documents by what they do, not traced line by line |
