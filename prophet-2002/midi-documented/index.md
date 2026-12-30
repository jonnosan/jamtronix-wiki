# Sequential Prophet 2002: documented MIDI implementation

Sequential documented the whole MIDI side in the Prophet 2000/2002 operation manual (CM2000C, April 1986): a MIDI
chapter, a byte-level specification of the channel and real-time messages, and a separate System Exclusive document dated
27 January 1986 for the V3.0 firmware, written for programmers of computer editors. Everything below is restated from that
manual ([scan on synthxl.com](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Operation-Manual.pdf)).
The open-source tools [p2000floppy](https://sourceforge.net/projects/p2000floppy/) and
[wusel76/Prophet2012](https://github.com/wusel76/Prophet2012) implement the same messages.

## Sources

| ID | Source | Used for | Tag |
|---|---|---|---|
| R1 | Operation manual CM2000C (April 1986), chapter 8 and the V3.0 System Exclusive document ([synthxl.com](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Operation-Manual.pdf)) | every message on this page | documented |
| R2 | [p2000floppy](https://sourceforge.net/projects/p2000floppy/) 1.2.1 (2019), its definitions file | record offsets, cross-check | reported |
| R3 | [wusel76/Prophet2012](https://github.com/wusel76/Prophet2012) | messages as sent to real units | reported |
| R4 | [Music Technology, December 1986: the MIDI Sample Dump Standard](https://www.muzines.co.uk/articles/the-new-standard/211), by Chris Meyer of Sequential | the history of the sample dump | reported |

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Maker ID | `01` (Sequential) | documented |
| N2 | Second byte | `00` in a request, `11` in a dump or command, `7A` for the baud-rate command | documented |
| N3 | Packet number | `00`–`0F` a sound, `30`–`3F` a sound with its addresses and map settings to be applied, `40`–`4B` a preset, `60`–`6F` a map, `7E` delete, `7F` recover | documented |
| N4 | Data | each byte as two MIDI bytes, high nibble first | documented |
| N5 | Byte order | sample addresses big-endian, 24 bits, in words | documented |
| N6 | Destination | a received dump goes to the sound, preset or map now selected, whatever number its header carries; to choose the slot, request that number first, which also selects it | documented |
| N7 | Firmware | the System Exclusive set as described needs V3.0, which added 512 K-word memory, the 88-key range and several editor commands | documented |
| N8 | Running status | used on transmit wherever possible | documented |

## Messages

### Parameter dumps

| ID | Message | Function | Tag |
|---|---|---|---|
| D1 | `F0 01 00 pp F7` | request packet `pp` (a sound, a preset or a map); the unit makes it current and sends it | documented |
| D2 | `F0 01 11 0s` + 152 nibbles + `F7` | sound `s` (76 bytes): both envelopes, filter, velocity amounts, the eight sample addresses, loop and direction flags, velocity start, root key, tuning table, per-map transpose, top key and mix, sample rate | documented |
| D3 | `F0 01 11 3s` + 152 nibbles + `F7` | the same, but the unit takes the addresses and map settings as sent: how an editor allocates memory before sending a new sample, or works on part of a long one | documented |
| D4 | `F0 01 11 4p` + 94 nibbles + `F7` | preset `p` (47 bytes): the two maps, LFO, keyboard mode, split, stack, arpeggiator, bend range, MIDI mode, options and channels | documented |
| D5 | `F0 01 11 6m` + 44 nibbles + `F7` | map `m` (22 bytes): scalings of each sound's envelopes, filter and velocity, 0 to 200 %, and the direction flag | documented |
| D6 | `F0 01 11 7E nn F7` | delete: sample `00`–`0F`, half A `10`, half B `11`, all `12`; later samples move down | documented |
| D7 | `F0 01 11 7F nn F7` | recover memory: return the unused space before a sample's start and after its end to free memory, packing the rest | documented |
| D8 | `F0 01 7A bb F7` | set the MIDI rate to 500,000 / `bb` baud: `10` normal, `08` double; the unit sends it whenever the rate is changed on the panel, clears its MIDI buffers and waits 20 ms | documented |

The manual warns that the free-memory count can go wrong after a sound dump with forced addresses, and gives a work-around
(an end address one block higher, then a recover) (documented).

### Baud rate

| ID | Item | Value | Tag |
|---|---|---|---|
| B1 | Panel | MIDI Options, `bA`: EXECUTE toggles double speed (shown `+bA`) and sends D8 so a second unit follows | documented |
| B2 | Over MIDI | D8 can set 2, 3 or 4 times the normal rate; the UART is rated to 3 times, some units manage 4 | documented |
| B3 | Purpose | faster sample transfer to computer editors over the MIDI sockets themselves; at high speed the unit cannot talk to normal MIDI gear, and cables should be under about 25 feet | documented |

### Sample Dump Standard

The Prophet 2000 was the first instrument to use it (reported: [Music Technology](https://www.muzines.co.uk/articles/the-new-standard/211)), and the
manual's System Exclusive document describes the standard as the unit implements it.

| ID | Message | Function | Tag |
|---|---|---|---|
| S1 | `F0 7E cc 03 ss ss F7` | dump request for sample `ss ss`, low 7 bits first | documented |
| S2 | `F0 7E cc 01 …` | header: sample number, bits (always 12 when sent), period in ns, length, sustain loop start and end, loop type (always forwards) | documented |
| S3 | `F0 7E cc 02 kk` + 120 bytes + checksum `F7` | data packet: 60 twelve-bit words, left-justified in two bytes each | documented |
| S4 | `F0 7E cc 7F kk F7`, `7E`, `7D`, `7C` | ACK, NAK, cancel, wait | documented |

| ID | Behaviour | Tag |
|---|---|---|
| H1 | Sent periods: 15.625 kHz `00 74 03`, 31.25 kHz `00 7A 01`, 41.667 kHz `40 3B 01` (7-bit bytes, low first) | documented |
| H2 | On receipt the header's sample number and rate are ignored: the sample goes to the current sound at its rate, into the space already allocated; longer data is cut, a shorter sample leaves its spare space allocated | documented |
| H3 | After a header the sender waits at least 2 s; after each packet 20 ms, then assumes an open loop. Any other message aborts | documented |
| H4 | Received words over 12 bits are rounded at the 13th bit; when its memory is full the receiver cancels instead of acknowledging the last packet | documented |
| H5 | The sustain loop is the only one SDS carries; the release loop and the rest come over with D2, which should follow a sample dump | documented |

The Prophet keeps 16 samples, 8 in each half of memory (documented).

### Channel messages and modes

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | MIDI modes per preset | 0 (only SysEx and real time), 1 (send on one channel, receive on all), 3A (base channel only), 3B (two channels, one per map), 4 (no transmit; receive notes only, channel = sound number); each also as an overflow ("expansion") variant that passes notes it has no voice for to MIDI Out, for chaining units | documented |
| C2 | Notes | received with velocity; key 24 (hex) is the 2000's lowest C; V3.0 accepts the full 88-key range; release velocity ignored; in mode 4 only the lowest 2½ octaves | documented |
| C3 | Controllers received | 1 mod wheel; 2 breath, 3 (early DX7 pressure) and 4 foot, all treated as the mod wheel; 7 volume (overrides the panel); 64 hold, treated as the alternate-release footswitch; 69 (`45`) alternate release, also sent; 122 local on/off; 123 all notes off (not in mode 1) | documented |
| C4 | Mod wheel, pitch bend, preset number | sent and received when enabled in MIDI Options (eight transmit and receive switches); presets as program change | documented |
| C5 | Channel pressure | sent as a copy of the mod wheel when enabled; received and added to the mod wheel | documented |
| C6 | Clock, Start, Stop | sent while the arpeggiator runs (Start and Stop with it); with the rate set to MIDI (`Mi`) the arpeggiator follows received clock, one note every sixth clock, and echoes Start, Clock and Stop | documented |

The 2002 runs the same program as the 2000 and so has the same MIDI implementation (documented).

## Where the unit differs from the documents

Nothing was tried on a unit. The rows below are from our reading of the program images (code; addresses for the rack's
4.3B, [sources.md](https://wiki.jamtronix.com/prophet-2002/sources/index.md#firmware-builds-read)); the documented messages above stand as Sequential wrote them.

| ID | Message | What the code does | Tag |
|---|---|---|---|
| E1 | `F0` | the receive loop (`$F83B`) passes a SysEx to the dispatch at `$FB32`, which takes `7E` (Sample Dump Standard) or `01` (Sequential) and drops any other maker ID; the `01` branch has the same layout in 3.0, 4.x and 4.3B | code |
| E2 | `F0 01 00 pp` | `pp` `00`–`0F` a sound, `40`–`4B` a preset, `60`–`6F` a map; other values are ignored. Agrees with N3 and D1 | code |
| E3 | `F0 01 11 pp` | `7F` recover (`nn` below `10`), `7E` delete (`nn` below `13`), `60` and up a map, `40` and up a preset (47 bytes taken), below `40` a sound, `30`–`3F` with its addresses as sent. Agrees with D2–D7 | code |
| E4 | `F0 01 7A bb` | a `bb` below `04` is ignored, so the fastest rate is 500,000 / 4 = 125,000 baud, 4 times normal; `bb` = `10` sets normal speed, any other value the fast mode; a delay loop follows, which fits the documented 20 ms wait (inferred) | code |
| E5 | `F0 01 7E` | a message not in Sequential's document: [U1](https://wiki.jamtronix.com/prophet-2002/midi-undocumented/index.md#U1) | code |
| E6 | `F0 7E cc` | the universal branch takes sub-ID `01` (a dump header) and `03` (a dump request) only; an Identity Request (`06 01`) gets no answer | code |
| E7 | SDS send | after each packet the sender waits for `7C` (wait) or `7F` (ACK) and leaves the dump on anything else, as H3 documents; received packets are checked with the running XOR checksum of the standard | code |
| E8 | Control change | the controllers acted on are 1–4, 7, 64, 69, 122 and 123, exactly the documented list C3 (`$F911`); controllers 1–4 are acted on only when a bit of the MIDI options byte is set | code |
| E9 | MIDI port | the ACIA is set up with `$95`: divide by 16, 8 data bits and 1 stop bit, receive interrupt on (inferred from the 68B50's register layout) | code |

For program change the manual gives the range as 0 to 11 with 0 for preset 1, and in the same entry says that selecting
preset 1 sends `CN 01`; the two can't both hold (inferred). The
[Prophet 2012 manual](https://github.com/wusel76/Prophet2012/blob/main/docs/manual/README.md) reports SysEx packets that arrive damaged with
some disks loaded, for reasons its author did not find.
