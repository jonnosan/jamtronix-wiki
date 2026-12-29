# E6400: documented MIDI implementation

What E-mu document for EOS machines, restated in our own words and checked against the EOS 4.62 receive code. The
last section lists where the unit behaves differently from, or more specifically than, the documents.

## Sources

| ID | Document | Covers |
|---|---|---|
| A1 | E-mu, *Remote Preset Editing via MIDI SysEx*, Draft #30 for EOS 4.00 (17 Feb 1999) | the `F0 18 21 dd 55 …` editor protocol: device inquiry, parameter edit and request, names, preset dumps, voices, zones, links, multimode map, erase, handshakes, and the parameter ID list. Its device-inquiry table lists the E6400 |
| A2 | E-mu, *EOS 4.0 operation manual* | MIDI modes and channels, MIDI preferences, Magic Load, MIDI Sample Dump, MMC, sequencer sync, SysEx recording |
| A3 | MMA, MIDI 1.0 specification (Sample Dump Standard, MMC, Identity Request) | the universal messages whose support A2 states |

Full details and links in [sources.md](https://wiki.jamtronix.com/e6400/sources/index.md). Everything below is documented by these unless a row says
otherwise; the "4.62" column says whether a receive handler for it exists in EOS 4.62 [code].

## Conventions

All rows: documented (A1–A3), unless a row says otherwise.

| ID | Item | Value |
|---|---|---|
| V1 | E-mu header | `F0 18 21 dd`: `18` = E-mu, `21` = EOS product, `dd` = the unit's device ID (Master → MIDI, 0–126, default 0) or `7F` for any unit |
| V2 | 14-bit values | two 7-bit bytes, **LSB first**; negatives are two's complement in 14 bits (−1 = `7F 7F`) |
| V3 | Editor messages | `F0 18 21 dd 55 cc …`, `cc` = command |
| V4 | Device inquiry reply | family `01 04`, member `06 05` = E6400, then the 4-character OS version |
| V5 | SysEx in sequences | every incoming SysEx is also offered to the sequencer, which can record it |

## Messages

### Universal non-real-time (`F0 7E dd …`)

| ID | Message | Function | 4.62 | Tag |
|---|---|---|---|---|
| U1 | `F0 7E dd 06 01 F7` | Identity Request. Reply `F0 7E dd 06 02 18 01 04 06 05 "4.62" F7` (model byte `06` = E6400; the version characters come from the OS header) | ✓ | measured 11 Dec 2026 |
| U2 | `F0 7E dd 01 ss ss bb pp pp pp ll ll ll aa aa aa cc cc cc tt F7` | Sample Dump header: sample number (0–999), bits, period (rate = 10⁹ ÷ period), length, loop start, loop end, loop type (`7F` = off). Replies WAIT then ACK | ✓ | measured 11 Dec 2026 |
| U3 | `F0 7E dd 02 kk <120 bytes> cs F7` | Sample Dump data packet, checksum = XOR of `7E dd 02 kk` and the data, masked to 7 bits; each packet ACKed | ✓ | measured 11 and 14 Dec 2026 |
| U4 | `F0 7E dd 03 ss ss F7` | Sample Dump request: the unit sends that sample | ✓ | measured 11 and 14 Dec 2026 |
| U5 | `F0 7E dd 7C/7D/7E/7F pp F7` | WAIT / CANCEL / NAK / ACK | ✓ | code |

### Universal real-time: MMC (`F0 7F dd 06 cc …`)

The manual says MMC is always received.

| ID | `cc` | Function | 4.62 | Tag |
|---|---|---|---|---|
| M1 | `01` | Stop | ✓ | measured 14 Dec 2026 |
| M2 | `02` | Play | ✓ | measured 14 Dec 2026 |
| M3 | `04` / `05` | Fast Forward / Rewind | ✓ | code |
| M4 | `06` | Record Strobe: records into the armed track from the start | ✓ | measured 11 Dec 2026 |
| M5 | `07` | Record Exit (acts as Stop) | ✓ | measured 11 Dec 2026 |
| M6 | `44 06 01 …` | Locate: return to zero | ✓ (zero only, see D9) | code |

### Editor protocol (`F0 18 21 dd 55 cc …`)

| ID | `cc` | Function | 4.62 | Tag |
|---|---|---|---|---|
| E1 | `01` | Parameter Value Edit: `55 01 nn idL idH vL vH … cs` (nn = number of id/value pairs; about 280 IDs: preset, voice, zone, link, master, MIDI globals, multimode, selection) | ✓ | measured 11–14 Dec 2026 |
| E2 | `02` | Parameter Value Request `55 02 01 idL idH` (reply is an `01`) | ✓ | measured 14 Dec 2026 |
| E3 | `03` / `04` | parameter min/max/default request / reply | ✓ / reply | code |
| E4 | `05`–`08` | preset name (ASCII) / request / one character / character request | ✓ | measured 11 and 14 Dec 2026 |
| E5 | `09`–`0C` | sample name / request / one character / character request | ✓ | measured 11 and 14 Dec 2026 |
| E6 | `0D 01`/`02` | Preset Dump, old format: header (LSB first) then 256-byte packets, checksum = one's complement | ✓ | code |
| E7 | `0D 03`/`04` | Preset Dump, new format: header with parameter counts, then 244-byte packets, ACK/NAK `7A`/`79` | ✓ | code |
| E8 | `0E pL pH` | Preset Dump Request | ✓ | code |
| E9 | `10`/`11`, `12`/`13` | preset memory / sample memory request / response | ✓ | code |
| E10 | `14`/`15`, `1E`/`1F` | configuration request / response | ✓ | code |
| E11 | `16`–`1D` | number of voices / links / zones in a preset / zones in a voice: request / response | ✓ | code |
| E12 | `20`, `21`, `22` | new / delete / copy voice | ✓ | `20` measured 11 Dec 2026 |
| E13 | `30`–`34` | new sample zone, get multisample, delete zone, combine, expand | ✓ | code |
| E14 | `40`, `41`, `42` | new / delete / copy link | ✓ | code |
| E15 | `50`, `52` | sample erase, sample memory defragment | ✓ | code |
| E16 | `70`, `71` | preset copy, preset delete | ✓ | measured 11 Dec 2026 (`70`) |
| E17 | `72` / `73` | Multimode Map Dump / Request: per channel preset, volume, pan, submix as 14-bit pairs; 16 or 32 channels | ✓ | code |
| E18 | `74`, `75`, `76` | erase the RAM bank / all RAM presets / all RAM samples | ✓ | `74` measured 11 and 14 Dec 2026 |
| E19 | `79`, `7A` | NAK / ACK (new dump format) | ✓ | code |
| E20 | `7B` | End Of File | ✓ | code |
| E21 | `7C` | Wait | **✗** (see D3) | code |
| E22 | `7D`, `7E`, `7F` | Cancel / NAK / ACK | ✓ | code |

### MIDI settings as SysEx parameters

Each Master → MIDI setting is also an editor parameter (E1/E2), stored in the unit's EEPROM.

| ID | Setting | Param ID | Values | Tag |
|---|---|---|---|---|
| G1 | Basic Channel | 198 | 0–15 (0–31 with the MIDI option card) | documented, code |
| G2 | MIDI Mode | 199 | 0 omni, 1 poly, 2 multi | documented, code |
| G3 | Pitch / Mod / Pressure / Pedal control | 201–204 | −1 off, 0–31 = CC 0–31, 32 = pitch wheel, 33 = channel pressure | documented, code |
| G4 | Switch 1 / Switch 2 / Thumb switch control | 205–207 | −1 off, 0–33 = CC 64–97 | documented, code |
| G5 | MIDI A–H control | 208–215 | as G3 | documented, code |
| G6 | Velocity Curve | 216 | 0 = linear (see D7) | documented, code |
| G7 | Volume Sensitivity | 217 | 0–31 | documented, code |
| G8 | CC 7 Curve | 218 | 0 linear, 1 squared, 2 logarithmic | documented, code |
| G9 | Global Pedal Override | 219 | 0/1 | documented, code |
| G10 | Receive / Send Program Change | 220 / 221 | 0/1 | documented, code |
| G11 | Magic Load Preset | 222 | 0 off, 1–128 = preset 000–127 | documented, code |
| G12 | Multimode channel select / preset / volume / pan / submix | 246 / 247 / 248 / 249 / 250 | submix −1 = the voice's own routing, 0 Main, 1–3 Sub 1–3 | documented, code |

The device ID, MIDI Clock Out, Clock Source and the MMC ID have no parameter ID; they are set on the panel [code].

### Channel and system messages

| ID | Message | Function | Tag |
|---|---|---|---|
| C1 | Note on/off | to the voices (and the arpeggiator and the sequencer's recorder) | documented |
| C2 | CC 7, CC 10 | channel volume, pan | documented |
| C3 | Assignable controllers | Pitch, Mod, Pressure, Pedal and MIDI A–P slots map CCs (or bend / pressure) to modulation sources | documented |
| C4 | Program change | selects a preset (per channel in multi mode); **Magic Load**: a program change equal to the Magic Load number, then a second one, loads that bank number from the current drive and folder | documented, code |
| C5 | Program change out | with Send Program Change on: bank select then program change | documented, code |
| C6 | F8 clock in | the sequencer follows it when Clock Source is external | documented |
| C7 | F8 clock out | when MIDI Clock Out is on | documented |
| C8 | FA / FB / FC | start / continue / stop the sequencer | documented |
| C9 | MMC out | from Sequencer → Setup → Transport with Destination = MMC | documented |

### Messages the unit sends when asked from the panel

| ID | Message | When | Tag |
|---|---|---|---|
| O1 | Preset Dump (E6) of the current preset | Preset Manage → Utils → Dump…: sent at once, no dialog. A flash preset is refused | documented; measured 17 Dec 2026 (no dialog); code (flash) |
| O2 | MIDI Sample Dump of a sample | Sample Manage → Utils → Dump…: a dialog first. **Direction may stand on Receive**, where F6 waits for a sample to replace the chosen one; set it to Transmit | documented; measured 17 Dec 2026 (the dialog) |
| O3 | SysEx recorded in a sequence | when the sequence plays | documented |

## Where the unit differs from the documents

| ID | Topic | What EOS 4.62 actually does | Tag |
|---|---|---|---|
| D1 | Parameter reply | a Parameter Value Request is answered as `F0 18 21 dd 55 01 02 idL idH vL vH 7F F7`, 13 bytes, in 9–15 ms. IDs above 270 (and 500, 1000, 8191, 16383) get no reply | measured 14 Dec 2026 |
| D2 | Parameter Value Edit checksum | not verified: the handler only checks that exactly one byte sits before `F7` (send `7F`). One message can carry several id/value pairs | code (handler 0xEDBF8) |
| D3 | `7C` Wait | documented, but not in 4.62's receive switch | code |
| D4 | Out-of-range values | most numeric parameters clamp to the nearer end of their range; choice parameters (filter type, cord source and destination) ignore a value that isn't one of theirs; ids 22–37 read 0 | measured 14 Dec 2026 (ids 0–182) |
| D5 | Selections | preset, voice and zone selections (223, 225, 226) are not checked: a preset, voice or zone that doesn't exist is simply selected and reads back as set. Selecting a preset also selects voice 0 and clears the zone, link and group selections | measured 14 Dec 2026; code |
| D6 | Multimode channel select (246) | **1-based**: a set of 0 reads back as 1 | measured 12 Dec 2026 |
| D7 | Velocity curves | 24 curves (0–23), not the 13 the document lists | code (tables at 0x12BDD6) |
| D8 | Parameter 200 | listed as "not used"; it addresses the same variable as 245, the master effects' multimode control channel | code |
| D9 | MMC | Deferred Play (`03`) and MTC full frames are ignored. Locate acts only on a zero target (return to zero). Record Strobe arms only when stopped or armed; within 200 ms of a Play it stops first. Only the first command in a message is used | code (0x112C3C) |
| D10 | MMC sent | Stop `01`, Play `02`, FF/Rewind `04`/`05`, punch in/out `06`/`07`, Pause `09` then Record Pause `08`, return to zero `44 06 01 00 00 00 00 00` (then `03` if playing), and track arm states `40 05 4F 03 b0 b1 b2` (Write to Record-Ready Tracks) | code (0x112552–0x112A00) |
| D11 | Start / Stop / Continue / SPP out | **never sent**, even with MIDI Clock Out on. FA and FB start the sequencer on internal clock too, so Start/Stop can be used while the unit keeps its own tempo | code; measured 13–14 Dec 2026 |
| D12 | Song Position Pointer in | parsed, then ignored (empty handler 0x111B14) | code |
| D13 | MTC | quarter frames ignored; the full-frame handler is empty | code |
| D14 | Song Select (F3) | selects that sequence | code |
| D15 | Poly aftertouch | ignored | code |
| D16 | Pitch bend | 8-bit resolution (MSB plus the top bit of the LSB) | code (0x111516) |
| D17 | CCs | CC 32 = the channel's bank (preset = bank × 128 + program, if the bank exists); **CC 79 = the channel's submix**; footswitches on CC 64–66 by default; CC 120 All Sound Off; CC 121 and 123 only in poly/multi; **CC 124–127 act as All Notes Off** without changing mode; CC 122 (Local) ignored | code |
| D18 | Stop releases | on MMC Stop or FC the unit sends `Bn 40 00` and `Bn 41 00` on all 16 channels within 4 ms, nothing else | measured 14 Dec 2026 |
| D19 | Interrupted SysEx | a SysEx interrupted by a channel status byte is dropped | code |
| D20 | SysEx queue | incoming E-mu SysEx goes through a 1 KB queue handled from the main idle loop; a message that doesn't fit is dropped, so a fast stream of edits loses most of them. Read each edit back. While sampling is armed or recording, the queue isn't serviced at all | measured 11 Dec 2026; code (queue 0xF46206, loop 0x1010A2) |
| D21 | Reply ring | the MIDI transmit ring is 4 KB per port and overflows rather than waiting: wait for each reply before asking for the next | code |
| D22 | Unhandled universal sub-IDs | anything else under `7E` (e.g. `05` loop points, `07` File Dump) cancels a sample dump in progress | code (0x120C14) |
| D23 | Sample Dump receive | accepted at any time, no receive screen needed; stored as 16-bit mono; ≤14 bits → 2 bytes per word, 15–21 → 3, more → 4. **Stored one word late**: stored frame i + 1 = sent frame i, so frames 0 and 1 read back as 0 and the last sent frame is lost (send the data one word early, with padding, to land it in place); loop points are stored as sent; the rate is stored from the period in whole nanoseconds (44,100 Hz → 44,099) | code; measured 11 and 17 Dec 2026 |
| D24 | Sample Dump send | packets carry channel byte `00`, not the device ID; 16-bit words as offset binary in 3 bytes; **while sending, the unit ignores all incoming MIDI** (ACK, NAK, WAIT, CANCEL, new requests): it sends the header, waits about 3.5 s, then a 40-word packet every 0.2055 s on its own timer, about 195 frames/s, about 4 minutes per second of audio | measured 11 and 14 Dec 2026 |
| D25 | Dump contents | a dump is the sample as stored in sound memory, word for word: a 4,410-frame sample received by Sample Dump (so stored as 4,412 frames, D23) came back by dump as 4,412 frames identical to a direct read of sound memory on [EOS 4.63](https://wiki.jamtronix.com/e6400/eos-4.63/index.md), with the same rate and loop. A 1.0 s take is dumped as 48,001 frames (its stored length [inferred]) | measured 14 and 17 Dec 2026 |
| D26 | Sampled rate | takes from the sample inputs are 48 kHz (period 20,833 ns) | measured 14 Dec 2026 |
| D27 | Dump while sampling screen is up | **don't**: the dump reads sample RAM through the sound chip's host port, which the Create Sample screen's live meters also use, so data comes back as noise or live input under correct headers (the stored sample is unharmed). Dumps from other screens are bit-exact | measured 11 Dec 2026; code (0x10E17C) |
| D28 | Armed on a MIDI note | when a take is armed to trigger on a MIDI note (Create Sample → Key), the unit answers nothing (identity, editor, panel, dump) and ignores other notes until that note (default C4 = note 72, channel 1) arrives | measured 12 Dec 2026 |
| D29 | Names of empty slots | a preset name request for a missing preset answers "Empty Preset"; for a missing sample "Empty Sample"; preset 0 of an erased bank is "Untitled Preset". There is always a reply | measured 14 Dec 2026 |
| D30 | Erase timing | after Erase RAM Bank (`74`) the unit answers again about 3 s later | measured 14 Dec 2026 |
| D31 | Identity to another ID | an Identity Request to a device ID other than the unit's own (or `7F`) gets no reply | measured 14 Dec 2026 |
| D32 | Arpeggiator out | arpeggiated notes go out at a fixed velocity of 110, in the order the notes were played | code (0x12A05C) |
| D33 | Sequencer out | every channel event a sequence plays also goes to MIDI OUT (running status, resent after 1 s); there is no per-track destination | code |
