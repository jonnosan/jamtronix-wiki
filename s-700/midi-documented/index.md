# Roland S-770, S-750 and S-760: documented MIDI implementation

What Roland documents, restated in our own words. Nothing was tried on a unit.

## Sources

| ID | Document | Date | Where |
|---|---|---|---|
| R1 | S-760 MIDI Implementation, version 1.00 | 18 Nov 1993 | [Roland](https://cdn.roland.com/assets/media/pdf/S-760_MI.pdf) |
| R2 | S-770 owner's manual: MIDI implementation and chart, version 1.00 | 19 Jan 1990 | [Roland](https://cdn.roland.com/assets/media/pdf/S-770_OM.pdf) |

Both are scans; the values below were read from them. The S-750 runs the S-770's system and has no separate
implementation here. Details in [sources.md](https://wiki.jamtronix.com/s-700/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Maker ID | `41` (Roland) | documented |
| N2 | Model ID | `34`, on the S-770 and on the S-760 | documented (R1, R2) |
| N3 | Device ID | `00`–`1F`; the units have several basic channels, each of which can take a device ID | documented |
| N4 | Control channel | one channel (1–16) controls the whole unit: master tune, master level, the performance or volume chosen by program change | documented |
| N5 | Address and size | 4 bytes each, 7 bits a byte | documented |
| N6 | Data | each value split over two bytes, high nibble then low nibble (`0000aaaa 0000bbbb`); four nibbles for a 16-bit value | documented |
| N7 | Checksum | address, data and checksum sum to a multiple of 128 | documented |
| N8 | Transfers | one-way RQ1/DT1 and handshake WSD/RQD/DAT/ACK/EOD/ERR/RJC, as on Roland's other samplers ([S-550](https://wiki.jamtronix.com/s-550/midi-documented/index.md)) | documented |

## Messages

### Channel messages

| ID | Message | Direction | Meaning | Tag |
|---|---|---|---|---|
| C1 | Note on, off | in | notes 21–108, on each part's channel; velocity 0 counts as note-off | documented |
| C2 | Polyphonic and channel aftertouch | in | which one is set per part | documented |
| C3 | CC 1, 7, 10, 64 | in | modulation, volume (master level on the control channel), pan (S-760), hold; each with a receive switch | documented |
| C4 | CC 2 | in | breath (S-770) | documented |
| C5 | CC 0–95 | in | any one chosen as a patch's controller; on the S-760 the control channel's CCs also set the eight equalisers (defaults CC 16–31 and 70–85) | documented |
| C6 | RPN 0, RPN 1 | in | bend range up to 48 semitones; master fine tune ±50 cents, rounded to a cent | documented |
| C7 | Program change, part channel | in | patch change, if switched on | documented |
| C8 | Program change, control channel | in | 0–63 choose a performance; 64–127 a volume (S-770), or on the S-760 a volume file loaded from the current drive in its Perf/Vol mode | documented |
| C9 | Mode messages | in | all act as All notes off | documented |
| C10 | Active sensing | in | notes stop if nothing arrives for 300 ms (S-760) | documented |
| C11 | Clock, song position, start, stop | — | not used | documented (the charts) |
| C12 | Notes, controllers | out | not sent; only SysEx and sample dumps go out | documented (the charts) |

### SysEx: Roland format

| ID | Message | Meaning | Tag |
|---|---|---|---|
| X1 | `F0 41 dd 34 11 aa aa aa aa ss ss ss ss cs F7` | RQ1: answered with DT1 if the address is a parameter base address and the size at least 1 | documented |
| X2 | `F0 41 dd 34 12 aa aa aa aa <data> cs F7` | DT1: stored at the address; also sent by a volume dump from the panel | documented |
| X3 | `F0 41 dd 34 40`, `41`, `42` … | WSD, RQD, DAT: the handshake versions | documented |
| X4 | `F0 41 dd 34 43`, `45`, `4E`, `4F F7` | ACK, EOD, ERR, RJC | documented |

### Address map (S-760)

| ID | Address | Size | Block | Tag |
|---|---|---|---|---|
| A1 | `00 00 00 00` | `00 00 00 20` | volume parameters: the volume name | documented |
| A2 | `00 01 00 00` | 64 × 512 | performance parameters: name, the 32 parts' patch, channel, level, key zone and fades, receive switches, velocity curves | documented |
| A3 | `00 03 00 00` | 64 × 256 | extended performance parameters: eight equalisers, each part's output and pan | documented |
| A4 | `00 04 00 00` | 128 × 512 | patch parameters | documented |
| A5 | `00 08 00 00` | 256 × 256 | partial parameters (filter, amplifier, LFO, four sample slots); a DT1 must not write the 256th | documented |
| A6 | `00 0C 00 00` | 512 × 96 | sample parameters: name, start, loop and release points | documented |
| A7 | `01 02 00 00` | 256 × 256 | extended partial parameters | documented |
| A8 | `02 00 00 00` | 4 | **request for sample load**: the unit loads from its current drive the samples the volume in memory names; MIDI may not be answered while it loads | documented |

The S-770's map has the same first blocks: volume at `00 00 00 00`, performance at `00 01 00 00`, patch at
`00 04 00 00`, partial at `00 08 00 00`, sample at `00 0C 00 00` (documented: R2). The S-760's extended
blocks and the sample-load request are not in it.

### Sample dump standard

| ID | Message | Meaning | Tag |
|---|---|---|---|
| U1 | `F0 7E cc 03 ss ss F7` | dump request for a sample number | documented |
| U2 | `F0 7E cc 01 …` | dump header: 16-bit format, loop points | documented |
| U3 | `F0 7E cc 02 pp …` | data packets, 40 words in three bytes each | documented |
| U4 | `F0 7E cc 7F`, `7E`, `7D`, `7C pp F7` | ACK, NAK, Cancel, Wait | documented |

## Where the unit differs from the documents

Nothing was tried on a unit. The S-760's manual leaves out reading Akai S1000 media, which the unit does
([Sound On Sound](https://www.soundonsound.com/reviews/roland-s760)) (reported).

The rest of this section is what the S-760's System 2.24 does with the documented messages, read from its code
(addresses are of that build; the S-770 and S-750 systems were not read).

### How SysEx is received and sent (S-760)

| ID | Item | What the code does | Tag |
|---|---|---|---|
| W1 | Frame | `F0 41 <device ID> 34 <command> …`; the reply header is built by `FUN_a4ab`, which writes `34` literally | code |
| W2 | Gates | a message is taken only when the device ID matches the one in battery-backed RAM (`0x8f9a`), the Exclusive-receive switch (`0x8f9b`) is on, and the unit is not busy (`0x2964` = 0) | code |
| W3 | Receive path | an interrupt fills a ring buffer (`0x196c`–`0x1b6b`); the main loop drains it (`FUN_5d3a`); a status classifier (`FUN_5d74`) takes channel messages by a length table (`0x9c21`), opens the SysEx buffer on `F0` and dispatches on `F7` | code |
| W4 | Receive buffer | `0xb04f`–`0xb157`, about 264 bytes; a longer message is an error (ERR) | code |
| W5 | Checksum | Roland's additive sum, kept as the bytes arrive (`0xb04c`) | code |
| W6 | Sending | one byte at a time to the MIDI data register (`0x0116`), waiting for the transmit-empty bit of the status register (`0x0114`, bit 1) | code |
| W7 | Address map | the address is looked up in a table of **21 areas** built at start-up in RAM (`0xafb6`), each a 4-byte base and a 2-byte size; the documents list seven parameter blocks and a sample-load request ([A1 to A8](#A1)). Each 7-bit data byte carries one nibble, high or low by the address's parity. Bases include battery-backed RAM `0x8000` (area 0, system), `0x8bbd` (area 9), `0x57ce` (area 10) and `0xa7c0` (area 11), and nibble stores at base + `0x4000` for areas 1, 2 and `0xc` to `0x13` (performance, patch, partial, sample and wave groups). Which SysEx address range reaches each area is not traced: the table is built in RAM at start-up | code |
| W8 | Sample dump standard | implemented: a tagged route (`0xb04a` = `0x10`) leads to its own accumulator (`0xa876`); a sub-ID dispatcher (`0xa8dd`) scans a RAM table from `0xb158` (ended by `0xff`) and jumps through a table at `0x6d02` to seven sub-handlers [code], presumably one for each standard message: dump header, data packet, dump request, ACK, NAK, Cancel and Wait ([U1 to U4](#U1)) [inferred]; which sub-ID reaches which handler is set up in RAM at run time and not traced | code; inferred (the handler names) |

### Command handlers (S-760)

The command byte goes at `F7` to one dispatcher, `FUN_9b6f` (`0x9b6f`), which jumps through a table of 4-byte
`LJMP`s at `0x9bb0`. This is the whole table: every command byte the S-760 acts on is in it.

| ID | Command | Handler | What it does | Tag |
|---|---|---|---|---|
| H1 | RQ1 `11` | `0x9c49` | reads the address and size and answers with one or more DT1 messages of 256 data bytes each (`FUN_9cf7`) | code |
| H2 | DT1 `12` | `0x9e61` | writes the parameter store through the area table (W7) | code |
| H3 | WSD `40` | `0xa28e` | checks the header, then answers ACK `43` (accepted) or RJC `4F` (rejected) | code |
| H4 | RQD `41` | `0xa2b5` | sends DAT messages in 256-byte pieces (`FUN_a2da`) | code |
| H5 | DAT `42` | `0xa394` | writes the store and answers | code |
| H6 | ACK `43` | `0xa3d0` | acknowledge | code |
| H7 | EOD `45` | `0xa3fe` | end of data | code |
| H8 | ERR `4E` | `0xa423` | communication error | code |
| H9 | RJC `4F` | `0xa43e` | rejection | code |
| H10 | any other | `0x9c30` | rejected: a flag is set and nothing is sent | code |

So the S-760 answers requests (RQ1 with DT1, RQD with DAT, WSD with ACK or RJC, errors with ERR or RJC): its
parameter memory can be read back as well as written [code].
