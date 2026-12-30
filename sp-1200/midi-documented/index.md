# SP-1200: documented MIDI implementation

E-mu's MIDI implementation for the SP-1200, restated.

## Sources

E-mu, SP-1200 service manual (1987), interface specification and MIDI implementation of 21 May 1987
([Internet Archive](https://archive.org/details/emu-sp-1200-service-manual-1987_202010)); E-mu, SP-1200 owner's manual,
MIDI set-up and Special functions 23 and 24 ([Internet Archive](https://archive.org/details/synthmanual-emu-sp-1200-owners-manual)).
Details in [sources.md](https://wiki.jamtronix.com/sp-1200/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Channel | one, set in SET-UP 22; omni or poly | documented |
| N2 | Notes | keys 36 to 67 play the 32 sounds (A1 to D8); with "pitch keys" on, keys 69 to 83 replay the held sound at other pitches | documented |
| N3 | Velocity | sent fixed at `7C` unless dynamic buttons are on | documented |
| N4 | SysEx | none of E-mu's own; the MIDI Sample Dump Standard only | documented |
| N5 | Sample data | 12 bits, offset binary (`000` lowest, `800` silence, `FFF` highest); sample period fixed at 1/26.04 kHz | documented |

## Messages

### Channel and system messages

| ID | Message | Direction | Function | Tag |
|---|---|---|---|---|
| D1 | Note on | in, out | plays a sound; sent with an immediate note off | documented |
| D2 | Note on while another is held | in | plays the first sound at the pitch of the second | documented |
| D3 | Note off | in, out | | documented |
| D4 | Mode messages 123–127 | in | all notes from MIDI off; 124 also sets poly, 125 also omni | documented |
| D5 | Song position | in, out | in: only with MIDI sync, then it cues and waits for Continue and clock. Out: when SMPTE is the sync source and code arrives, followed by Continue | documented |
| D6 | Song select | in, out | chooses a sequence 0–99; sent when a song is chosen | documented |
| D7 | Clock | in, out | in: only with MIDI sync, each clock a 1/96 note. Out: while running, unless sync is MIDI | documented |
| D8 | Start, Stop | in, out | sent when a song starts or stops from the panel | documented |
| D9 | Continue | in, out | out only after a song position | documented |
| D10 | Program change, control change, pressure, pitch bend | — | not used | documented |

### Sample dump (Sample Dump Standard)

| ID | Message | Direction | Function | Tag |
|---|---|---|---|---|
| S1 | `F0 7E cc 03 ss 00 F7` dump request | in, out | in: stops whatever the unit is doing and sends sound `ss` (0 = A1 … 31 = D8). Out: from Special 24 | documented |
| S2 | `F0 7E cc 01 ss 00 0C …` dump header | in, out | 12 bits; length; sustain loop; loop type 0. In: replaces sound `ss`, keeping its length, loops and rate | documented |
| S3 | `F0 7E cc 02 nn … xx F7` data packet | in, out | 120 bytes. Sent as 60 12-bit words, 7 high bits then 5 low bits; received packed by the header's bit count, 8 to 14 bits and more | documented |
| S4 | `F0 7E cc 7F pp F7` ACK, `7E` NAK, `7D` cancel | in, out | handshake. 5 s for the first reply, then 20 ms a packet; with no reply the unit carries on open loop | documented |

The base channel `cc` is ignored on receipt (documented). An empty sound slot is neither sent nor received (documented).

## Where the unit differs from the documents

Nothing was tried on a unit. The manual's chart is a table of crosses; the rows above follow the message pages,
which are more detailed. A dump received into a slot is cut or padded with silence to the slot's existing length
(documented), so to load a longer sound the slot must first hold one at least as long (inferred).

### The reissue's 1.04 (code)

Nothing was tried on a reissue either; these rows are from Rossum's 1.04 image ([R1](https://wiki.jamtronix.com/sp-1200/sources/index.md#firmware-builds-read)).

| ID | Item | What the code does | Tag |
|---|---|---|---|
| W1 | Sound dump | Special 23 and 24 run the Sample Dump Standard of S1–S4: data packets `F0 7E 00 02 nn`, 60 words of data and an XOR checksum, sender at `0x4B8C`; ACK `7F` and cancel `7D` replies, sender at `0x4CB5` | code |
| W2 | Channel byte | data packets go out with `00` in the channel position; the handshake replies use a channel held in RAM (`0x691D`) | code |
| W3 | Transport | the dump reads and writes the SIO directly, polling it (`0x4C70`, `0x4C7B`; a receive gives up after a time-out); other output, such as Song Position (`F2`, `0x465A`), goes through a queue at `0x6700` (`0x4695`) | code |
| W4 | Other SysEx | the SysEx senders traced are the Sample Dump Standard's; the code was not searched for others, and the receive side of Special 29 ([X2](https://wiki.jamtronix.com/sp-1200/midi-undocumented/index.md#X2)) is not traced | code |

