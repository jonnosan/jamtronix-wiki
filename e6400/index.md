# E-mu E6400 (Emulator IV Classic family)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | E-mu Systems (1997–) |
| I2 | Model(s) covered | the E6400 rack. The E4XT and E-Synth Rack share its main board (AP524) and parts list, and the E4X is the same board with 4 MB of CPU RAM; all run the same Classic EOS, so most of this should apply to them [documented: parts list, schematic; inferred for behaviour]. The Ultra models (E4 Ultra, E6400 Ultra…) are a different board and CPU (ColdFire) and are **not** covered, except where compared |
| I3 | Firmware studied | **EOS 4.62 for Classic units** (the last Classic OS) and **boot block v2.0a**. All firmware addresses in this folder are for these two builds. EOS 4.10a (Classic) and 4.61 (Ultra) were compared for the SysEx surface |
| I4 | Units examined | one E6400 Classic: EOS 4.62 (read over MIDI), boot v2.0a (seen at power-on), 64 voices, 1 MB CPU RAM, 2 MB CPU flash, no effects card, no digital I/O or option cards. Messages were sent to it over MIDI on 11–17 Dec 2026; everything tagged "measured" was tried on it. The menu walk of 17 Dec ran on the same unit with our patched [EOS 4.63](eos-4.63.md) |
| I5 | Findings as of | 17 Dec 2026 |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete: E-mu's EOS SysEx document checked command by command against the 4.62 receive code | [midi-documented.md](midi-documented.md) |
| S2 | Undocumented MIDI | the receive dispatchers are mapped completely; the main finds are measured on the unit, the rest read from the code | [midi-undocumented.md](midi-undocumented.md) |
| S3 | Hardware and memory map | the main chips placed from the code; a few minor regions unknown | [hardware.md](hardware.md) |
| S4 | Boot and firmware update | the boot block read in full (every reachable path); the floppy update and image format known | [boot-and-firmware.md](boot-and-firmware.md) |
| S5 | File and filesystem formats | the `.E4B` bank (every chunk 4.62 uses), the EMU3 disk filesystem, EOS and DOS floppies, read from the code and checked against real banks; a few preset and zone bytes that 4.62 never reads, and Resident Flash, open | [file-formats.md](file-formats.md) |
| S6 | Our patched OS, **EOS 4.63** | built and running on one unit: a SysEx monitor (peek, poke, call), four RAM hooks and a reserved RAM block, with the source and a script that turns your own 4.62 OS floppy image into an installer | [eos-4.63.md](eos-4.63.md) |
| S7 | Menu map | every screen, soft-key row and dialog known; the first two levels walked on the unit, the rest from the manual and the code. A script can press every key and read the screen | [menu-map.md](menu-map.md) |
| S8 | A tool | [jonnosan/e6400-remote](https://github.com/jonnosan/e6400-remote): a remote front panel and toolkit in Python with no dependencies (screen, keys, parameters, samples to and from WAV; on 4.63 the monitor and a fast sample read) | [e6400-remote](https://github.com/jonnosan/e6400-remote) |

## Main findings

1. **The remote front panel in stock EOS, E-mu's "PEPtalk"**, on E-mu product ID `7F` (`F0 18 7F dd …`): press and
   release any panel button, turn the data wheel, read the LEDs, dump the 240×64 screen. This much was already public:
   the session handshake ([midimachines, 2016](https://midimachines.wordpress.com/2016/04/30/arduino-midi-and-sampler-ultra-series/)),
   a working browser front panel with keys, wheel, LEDs and screen ([Ray Bellis's e-remote on emu.tools](https://www.emu.tools/#/e-remote)),
   and two open-source clients ([chrispurusha/EmuUtility](https://github.com/chrispurusha/EmuUtility) and
   [lentferj/eosed](https://github.com/lentferj/eosed)); the name and an E-mu document of 1996 describing the
   protocol are reported by [lentferj/eosed](https://github.com/lentferj/eosed) [reported]. **What this folder adds**
   is the receive side read from the 4.62 firmware: every command the handler accepts, including those no published
   client uses (set LEDs, lock out the local panel, pop up message boxes, draw soft-key labels, draw on the LCD,
   play notes), the session rules, and timing and lockout notes from driving a Classic unit [code; measured 11–14
   Dec 2026]. It is very probably also what E-mu's "EOS Link" software sent over SCSI [inferred].
2. **Remote disk commands** on E-mu command bytes `05`–`07` (`F0 18 21 dd 05|06|07 …`): list drives, folders, banks
   and their contents; load a bank, preset, sample or sequence; **save the RAM bank** to disk; audition from disk
   [code; also present in 4.10a].
3. **A second screen read** in the documented editor protocol's command space (`55 00 00 04`), with a settable pause
   between its ten messages [code].
4. **Open-loop preset dumps** (`55 0F`): the old-format preset dump with no handshake, for a one-way cable [code].
5. **A debug monitor in the boot block**, reached by holding cursor keys at power-on, that speaks the GDB remote
   protocol and can program the OS flash; it needs a serial chip that production boards don't carry, so on a
   production unit it should just hang [code; not tried].
6. **Holding Disk at power-on skips the SCSI mount and the auto-load bank** (not in the manual) [code].
7. **SysEx works over SCSI too** (SMDI message `0200` carries raw MIDI; `F202` carries E-mu SysEx with replies),
   so everything here should also work from a SCSI initiator [code; untried].
8. **Sample data is big-endian on floppies and little-endian on SCSI disks**: the bank code is byte-order blind and
   only the floppy transfer leaves words unswapped, so a bank copied unchanged between the two plays noise. Also
   from the code: a bank's `TOC1` is trusted on load, the master setup (`EMSt`/`EMS0`) is ignored by 4.62, all 24
   patch cords are live (SysEx reaches 18), and EOS floppies use a non-PC format gap ([file-formats.md](file-formats.md))
   [code; untested on a unit].

## Sources

[sources.md](sources.md). Provenance tags are explained in the [top-level README](../README.md#provenance).


# E6400: documented MIDI implementation

What E-mu document for EOS machines, restated in our own words and checked against the EOS 4.62 receive code. The
last section lists where the unit behaves differently from, or more specifically than, the documents.

## Sources

| ID | Document | Covers |
|---|---|---|
| A1 | E-mu, *Remote Preset Editing via MIDI SysEx*, Draft #30 for EOS 4.00 (17 Feb 1999) | the `F0 18 21 dd 55 …` editor protocol: device inquiry, parameter edit and request, names, preset dumps, voices, zones, links, multimode map, erase, handshakes, and the parameter ID list. Its device-inquiry table lists the E6400 |
| A2 | E-mu, *EOS 4.0 operation manual* | MIDI modes and channels, MIDI preferences, Magic Load, MIDI Sample Dump, MMC, sequencer sync, SysEx recording |
| A3 | MMA, MIDI 1.0 specification (Sample Dump Standard, MMC, Identity Request) | the universal messages whose support A2 states |

Full details and links in [sources.md](sources.md). Everything below is documented by these unless a row says
otherwise; the "4.62" column says whether a receive handler for it exists in EOS 4.62 [code].

## Conventions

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
| U3 | `F0 7E dd 02 kk <120 bytes> cs F7` | Sample Dump data packet, checksum = XOR of `7E dd 02 kk` and the data, masked to 7 bits; each packet ACKed | ✓ | measured |
| U4 | `F0 7E dd 03 ss ss F7` | Sample Dump request: the unit sends that sample | ✓ | measured |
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
| E4 | `05`–`08` | preset name (ASCII) / request / one character / character request | ✓ | measured |
| E5 | `09`–`0C` | sample name / request / one character / character request | ✓ | measured |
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
| E16 | `70`, `71` | preset copy, preset delete | ✓ | measured (`70`) |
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
| D25 | Dump contents | a dump is the sample as stored in sound memory, word for word: a 4,410-frame sample received by Sample Dump (so stored as 4,412 frames, D23) came back by dump as 4,412 frames identical to a direct read of sound memory on [EOS 4.63](eos-4.63.md), with the same rate and loop. A 1.0 s take is dumped as 48,001 frames (its stored length [inferred]) | measured 14 and 17 Dec 2026 |
| D26 | Sampled rate | takes from the sample inputs are 48 kHz (period 20,833 ns) | measured 14 Dec 2026 |
| D27 | Dump while sampling screen is up | **don't**: the dump reads sample RAM through the sound chip's host port, which the Create Sample screen's live meters also use, so data comes back as noise or live input under correct headers (the stored sample is unharmed). Dumps from other screens are bit-exact | measured 11 Dec 2026; code (0x10E17C) |
| D28 | Armed on a MIDI note | when a take is armed to trigger on a MIDI note (Create Sample → Key), the unit answers nothing (identity, editor, panel, dump) and ignores other notes until that note (default C4 = note 72, channel 1) arrives | measured 12 Dec 2026 |
| D29 | Names of empty slots | a preset name request for a missing preset answers "Empty Preset"; for a missing sample "Empty Sample"; preset 0 of an erased bank is "Untitled Preset". There is always a reply | measured 14 Dec 2026 |
| D30 | Erase timing | after Erase RAM Bank (`74`) the unit answers again about 3 s later | measured 14 Dec 2026 |
| D31 | Identity to another ID | an Identity Request to a device ID other than the unit's own (or `7F`) gets no reply | measured 14 Dec 2026 |
| D32 | Arpeggiator out | arpeggiated notes go out at a fixed velocity of 110, in the order the notes were played | code (0x12A05C) |
| D33 | Sequencer out | every channel event a sequence plays also goes to MIDI OUT (running status, resent after 1 s); there is no per-track destination | code |


# E6400: undocumented MIDI

Everything EOS 4.62 accepts or sends over MIDI that E-mu's EOS documents don't describe. Firmware addresses are
for EOS 4.62 (Classic). The E-mu manufacturer ID is `18`; `dd` is the unit's device ID.

## Summary

| ID | Find | What it gives you | Tag |
|---|---|---|---|
| X1 | **Remote front panel** ("PEPtalk"), E-mu product `7F` (`F0 18 7F dd ss cc …`). Session, keys, wheel, screen and LED read were public before this page (see below) | press any button, turn the wheel, read the screen, read/set LEDs, lock out the local panel, show messages: the whole UI from a computer | measured 11–14 Dec 2026 (main commands); code (the rest) |
| X2 | **Remote disk** commands `05`, `06`, `07` under product `21` | list drives/folders/banks/items; load a bank, preset, sample or sequence; save the RAM bank; audition from disk | code (also in 4.10a) |
| X3 | Screen read in the editor command space (`55 00 00 04`) | the LCD as 10 messages, with a settable pause | code |
| X4 | Open-loop preset dump (`55 0F`) and a fifth dump subcommand (`55 0D 05`) | preset dumps over a one-way cable | code |
| X5 | `55 77` | re-selects the current sequence when stopped | code |
| X6 | Product `21` commands `00`–`03` | three empty hooks and a level setting | code |
| X7 | MIDI over SCSI (SMDI `0200`, E-mu `F202`) | all of the above from a SCSI host | code |
| X8 | **Sent** on preset select for each external MIDI link: CC 7, CC 10 and controllers A–D | an external module's level, pan and controllers set from the preset | code |

With X1 and the documented editor protocol, stock EOS 4.62 can be operated entirely from a computer: every screen
can be read and every button pressed. Anything the documented SysEx can't reach (arming a track, sequencer setup
pages, naming, sampling) can be done by stepping through the screens.

## Messages

### Remote front panel: product `7F` (`F0 18 7F dd ss cc … F7`)

E-mu called this protocol **PEPtalk** and described it in a 1996 document that has not been published
[reported: [lentferj/eosed](https://github.com/lentferj/eosed)]. None of E-mu's public EOS documents covers it.
[Ray Bellis](https://www.emu.tools/#/e-remote) has since reverse-engineered and extended that document against EOS
firmware (his updated *SMDIPepTalk*, W14 in [sources.md](sources.md)); the fuller decode of the graphics commands
(P5, [below](#graphics-commands-30)) is from it. Its everyday commands were worked out from traffic before this
page, mostly on Ultra units:

| ID | Earlier public work | What it covers |
|---|---|---|
| E1 | [midimachines, "Talking SysEx with E-MU Ultra" (2016)](https://midimachines.wordpress.com/2016/04/30/arduino-midi-and-sampler-ultra-series/) | the session open (`10`) and its `7F 11 00 08` reply, close, and key press/release messages, captured between an Ultra and a Windows program called E-remote |
| E2 | [Ray Bellis's e-remote on emu.tools](https://www.emu.tools/#/e-remote) | a browser front panel over Web MIDI: session open and close, key and rotary events, LED read, full and run-length-coded screen reads (`10`, `11`, `40`, `43`, `50`–`52`, `60`/`61`, `7F` status) |
| E3 | [chrispurusha/EmuUtility](https://github.com/chrispurusha/EmuUtility) | a macOS front-panel app (GPL-3.0): session, keys, rotary events, full and delta screen reads; notes from an E5000 |
| E4 | [lentferj/eosed](https://github.com/lentferj/eosed) | a terminal editor whose front-panel mode drives keys, wheel and the 240×64 screen (full and delta reads), reverse-engineered on an E4XT Ultra (EOS 4.70); the key map and screen captures are in the repo |

The E-mu Proteus 2000 family's published SysEx specification has a related remote-control set (open and close
session `10`/`11`, button, rotary and LED events) under its own product ID and framing [documented: W6 in
[sources.md](sources.md)]. The tables below come from reading the 4.62 receive handler, so they also list the
commands those clients don't use.

| ID | Rule | Tag |
|---|---|---|
| R1 | Accepted only when `dd` is the unit's own device ID (**not** `7F`) | code; measured |
| R2 | `ss` is any byte; the unit echoes it in its replies, which have the form `F0 18 7F ss dd …` | code (0xF1DD5E); measured |
| R3 | Until a session is open, only `10` and `14` are accepted (a screen request before `10` or after `11` gets no reply) | code; measured 14 Dec 2026 |
| R4 | Handler 0xAEC6A queues the message; 0xAEE88 runs it; registered at boot from 0xAEC40 | code |

| ID | `cc` and arguments | Function | Tag |
|---|---|---|---|
| P1 | `00 ch note` | note off, straight to the voice allocator | code |
| P2 | `01 ch note vel` | note on, straight to the voice allocator | code |
| P3 | `10` | **open a session**: turns on the panel mirror (below) and sets a flow-control window of 0x400 bytes. Replies at once `F0 18 7F ss dd 7F 11 00 08 F7`, in 8–40 ms | measured 11 and 14 Dec 2026 |
| P4 | `11` | close the session | code; measured |
| P5 | `30 …` | **draw on the LCD** (E-mu's "Graphics Command"): a stream of canvas drawing operations — a 14-bit sub-command then 14-bit arguments, most starting with a canvas ID — run by EOS's own canvas code. The sub-command set is detailed [below](#graphics-commands-30). **Confirmed on our unit**: a filled or outlined rectangle drawn on canvas 1 appears on the live 240×64 screen and reads back through the `51` dump | code; decode [Ray Bellis, W14](sources.md); measured 19 Dec 2026 |
| P6 | **`40 kL kH p`** | **press (p = 1) or release (p = 0) front-panel key k** (14-bit, codes in the table below). Press then release is a real button press; there is no auto-repeat. Nothing is sent back for remote presses | measured 11 Dec 2026 (Master, soft keys, EXIT, cursors, Inc/Dec, and many more since) |
| P7 | `41 00 00 dL dH` | turn the **data wheel** by d (only the low 8 bits, signed, are used) | code |
| P8 | `41 01 00 vL vH` | set a 14-bit level (also reachable as `F0 18 21 dd 03`); probably the volume setting | code |
| P9 | `42 n f` | front-panel **LED** bit n of the LED latch: **f = 0 sets the bit, f = 1 clears it** (`f = 2` is inert; which bit value lights the LED is not checked). [Ray Bellis's doc (W14)](sources.md) models `42` instead as `<led-id> <Off/On/Flash>`, but reading the latch back with `60` shows plain set/clear on our unit | code; measured 19 Dec 2026 |
| P10 | `43 c vL vH` | post a **data-entry event** with code c and a signed 14-bit value (c = 1 is the data wheel) | code |
| P11 | **`51`** | **screen dump**. Reply `F0 18 7F ss dd 50 01 01 xL xH yL yH wL wH hL hH <bitmap> F7`, 2,212 bytes: x 0, y 0, w 240, h 64 as 14-bit LSB-first pairs, then the 240×64 bitmap as a stream of **7 bits per byte, MSB first, row by row**, 1 = dark pixel. Complete 0.73–0.75 s after the request on an idle unit (MIDI speed) | measured 11 and 14 Dec 2026 |
| P12 | `52` | compressed screen dump: same header; the bitmap as run lengths of alternating colour (`FF` = run continues) or the raw bitmap if that is smaller, 7-in-8 packed. A busy screen doesn't compress (2,212 bytes, 0.90 s) | code; measured 14 Dec 2026 |
| P13 | `60` | read the LEDs: reply `… 61 lL lH F7` | measured 11 and 14 Dec 2026 |
| P14 | `62` | read the level: reply `… 63 vL vH F7` | measured 14 Dec 2026 |
| P15 | `7F 00` / `7F 01` | toggle the panel's **input-event forwarding** flag (`0xF023D6` on our 4.63 build; reads `01` after `7F 00`, `00` after `7F 01`). [Ray Bellis's doc (W14)](sources.md) describes it as forwarding the unit's own key/wheel events back to the remote (the panel mirror, Q1/Q2); the mirror with keys pressed *on the unit* is still unobserved (Q9) | code; measured 19 Dec 2026 |
| P16 | `7F 09 v n ms` | repeat a data-wheel step n times, ms apart. v: bits 4–5 = step size 0–3, bit 6 = direction (set = up) | code |
| P17 | `7F 0B <text>` | show a **message box** with the text (< 128 characters) | code |
| P18 | `7F 0C` | close the message box | code |
| P19 | `7F 10 <6 labels>` | draw custom **soft-key labels**: six labels, up to 32 characters each as 14-bit pairs, in the six 40-pixel boxes along the bottom of the screen | code |

**What the unit sends while a session is open** [code]:

| ID | Message | When |
|---|---|---|
| Q1 | `F0 18 7F ss dd 40 kL kH p F7` | every key press and release **on the unit's own panel** (the panel mirror) |
| Q2 | `F0 18 7F ss dd 43 class vL vH F7` | every wheel or other UI event on the unit |
| Q3 | `F0 18 7F ss dd 7F 11 nL nH F7` | flow control: the unit sums `(message length + 2)` over received messages and sends this once the total passes 512, with `n` = the accumulated count, then resets (measured `n` = 518). The mechanism is detailed in [Ray Bellis's doc (W14)](sources.md) | code; measured 19 Dec 2026 |

**Front-panel key codes** (rack model; from the key table at 0xDDB2A and the Panel Test names) [code; the mode keys,
soft keys, ENTER, EXIT, cursors and Inc/Dec measured 11–14 Dec 2026]:

| ID | Code | Button | ID | Code | Button |
|---|---|---|---|---|---|
| K1 | 88 | Preset Manage | K11 | 98, 100, 102, 104, 106, 108 | F1–F6 |
| K2 | 89 | Sample Manage | K12 | 105 / 107 | Previous / Next Page |
| K3 | 90 | Preset Edit | K13 | 109 | ENTER |
| K4 | 91 | Sample Edit | K14 | 110 / 111 / 112 / 113 | cursor up / left / right / down |
| K5 | 92 | Master | K15 | 114 / 115 | Decrement / Increment |
| K6 | 93 | Disk | K16 | 116–124, 126 | keypad 1–9, 0 |
| K7 | 94 | EXIT | K17 | 125 / 127 | keypad − / . |
| K8 | 95 / 96 / 99 | Assignable Keys 1–3 | K18 | 81–87, 97, 103 | unused |
| K9 | 101 | Audition | K19 | below 81 | **never send**: keyboard note codes on keyboard models; the table is indexed with code − 81 |

The buttons are read by E-mu's keyboard scanner chip as key numbers 80–127 of a keyboard matrix (see
[hardware.md](hardware.md)). Transport, Sequencer and Controls/FX events exist for the keyboard models but have no
button on the rack [code].

#### Graphics commands (`30`)

The `30` command is a general drawing interface to EOS's own canvas code: `F0 18 7F dd ss 30 <sub-command> <args…>
F7`, where the sub-command and every argument are 14-bit, LSB first. The sub-command set below is from
[Ray Bellis's updated *SMDIPepTalk*](sources.md) (W14), reverse-engineered against EOS firmware; the rows marked
*confirmed* were checked on our own unit (EOS 4.63) by drawing and reading the result back with the `51` screen dump.

Most sub-commands take a leading **canvas ID**; shape commands then take a **mode** (0 = erase with the background
pattern, 1 = outline with the pen pattern, 2 = fill with the fill pattern) and coordinates. A separate
**compositing mode** (copy, OR, invert, XOR, AND) and the three 8-byte fill/pen/background patterns can be set first.

| Sub | Draws | Tag |
|---|---|---|
| `02` | box around the canvas rectangle | Ray's doc (W14) |
| `03` | rectangle (mode, xmin, ymin, xmax, ymax) | **confirmed** (fill and outline) |
| `04` | line (mode, x0, y0, x1, y1) | Ray's doc (W14) |
| `05` | ellipse (mode, cx, cy, w, h) | Ray's doc (W14) |
| `06` | pixel line (packed 1-bit-per-pixel data) | Ray's doc (W14) |
| `07` / `16` | 32×32 / 16×16 bitmap (inline, or a firmware bitmap by index) | **confirmed** (inline) |
| `08` / `09` / `0A` | set the fill / pen / background pattern (8-byte tile) | Ray's doc (W14) |
| `0B` | set the canvas font | Ray's doc (W14) |
| `0C` | draw a string (canvas, x, y, text) | **confirmed** — with the default font; setting font 0 (`0B`) blanks it |
| `0D` | word-wrapped string in a rectangle (alignment, compositing override) | Ray's doc (W14) |
| `0E` | set the compositing mode | Ray's doc (W14) |
| `0F` | delete a canvas | Ray's doc (W14) |
| `10` | lock / unlock a screen for update (screen 1–3) | Ray's doc (W14); **optional** for a single draw on our unit |
| `11` | create a canvas (screen, canvas ID, rectangle) | Ray's doc (W14) |
| `12` | set the canvas clip rectangle | Ray's doc (W14) |
| `13` | rounded rectangle (mode, rectangle, corner radii) | Ray's doc (W14) |
| `17` / `18` | define a 32×32 / 16×16 user bitmap | Ray's doc (W14) |

On our unit the visible 240×64 screen is **canvas 1**: a fill drawn there appears and reads back, while the same
draw on canvas 0, canvas 2–4 or a freshly created canvas changed nothing. A scribble stays until a screen change
repaints the whole LCD (a cursor key only repaints the region it touches). Confirmed on our unit: rectangles (fill
and outline), the string (`0C`, with the default font — setting font 0 blanks it), and the 16×16 and 32×32 bitmaps;
the lock/unlock (`10`) is not needed for a single draw. Not yet checked: the `17`/`18` user-bitmap definitions, and
whether `30` behaves the same on stock EOS 4.62 (ours ran 4.63).

### Remote disk: product `21`, commands `05`–`07` (`F0 18 21 dd cc sub …`)

Fields after the subcommand: drive `d` (0–8, `7F` = current), then 14-bit LSB-first folder `f`, bank `b`, item `i`
and destination `t`. Queued like the editor messages; registered at boot (0xAE38A) and dispatched by 0xADF48 [code].

| ID | Message | Function | Tag |
|---|---|---|---|
| L1 | `05 00` | list drives | code |
| L2 | `05 01 d` | list the drive's folders | code |
| L3 | `05 02 d fL fH` | list the folder's banks | code |
| L4 | `05 03` / `04` / `05 d fL fH bL bH` | list that bank's presets / samples / sequences | code |
| L5 | `05 06 d fL fH bL bH` | presets, samples and sequences together | code |
| L6 | `05 07 d` | the whole drive: its name, every folder, every bank in each, in one reply | code |
| L7 | `06 01 d fL fH bL bH` | **load a bank** (the same call as Magic Load) | code |
| L8 | `06 02 d f f b b iL iH tL tH` | load preset i from that bank into t (−1 = default) | code |
| L9 | `06 03 …` / `06 04 …` | load a sample / a sequence (same layout) | code |
| L10 | `06 11 d fL fH bL bH` | **save the RAM bank** to that drive, folder and bank number (the same save as the panel's) | code |
| L11 | `06 12` / `13` / `14 d f f b b iL iH` | save one preset / sample / sequence as a bank | code |
| L12 | `07 01 d f f b b iL iH t` | **audition** a preset (t = 0) or a sample from disk, until stopped | code |
| L13 | `07 02` | does nothing | code |

Replies [code]:

| ID | Reply | Form |
|---|---|---|
| L14 | list | `F0 18 21 dd 12 tt`, then entries `09 L n n n 20 <16-character name>` (L = a type letter, D/F/B/P/S…; nnn = three ASCII digits; samples above 999 use x or y), then `F7` |
| L15 | error | `F0 18 21 dd 11 ee F7` |

### Other product-`21` commands outside the editor set (`F0 18 21 dd cc …`)

| ID | Message | Function | Tag |
|---|---|---|---|
| H1 | `00 kk` / `01 kk` | reach an **empty** function (0x10FCA4) with (0xC3 or 0xC0, kk): a stubbed button hook, superseded by product `7F`. [EOS 4.63](eos-4.63.md) hooks it (G4) | code |
| H2 | `02 vL vH` | reaches an empty function (0x10A16E) with a 14-bit value. [EOS 4.63](eos-4.63.md) hooks it (G5) | code |
| H3 | `03 vL vH` | sets a 14-bit level, the same as P8 (probably master volume) | code |

### Editor-protocol extras (`F0 18 21 dd 55 …`)

| ID | Message | Function | Tag |
|---|---|---|---|
| N1 | `55 00 xx 04` | **screen read**: the unit sends the 240×64 bitmap (1,920 bytes, 7-in-8 packed) as 10 messages `55 00 00 03 nn …`. A Proteus 2000-family "LCD Screen Dump" does the same with different bytes | code |
| N2 | `55 00 xx 05 vL vH` / `55 00 xx 06` | set / read the pause between N1's 10 messages, in ms (0–47, clamped; 47 at power-on). The read replies `55 00 00 05 vL vH`. A full read takes about 1.2 s at 47, 0.8 s at 0 | code (0xF045FE) |
| N3 | `55 00 xx 03 …` | screen data (the reply form; ignored when received) | code |
| N4 | `55 0D 05` | a fifth preset-dump subcommand; resets the dump state | code (0xF1C3C) |
| N5 | `55 0F …` | **the preset dump receiver without handshakes**: no ACK/NAK replies for the old format (for a one-way cable). The new format always replies. The Proteus 2000 family documents open-loop dumps | code |
| N6 | `55 77` | re-selects the current sequence when the sequencer is stopped (purpose unclear) | code |

### SysEx over SCSI (SMDI)

EOS is an SMDI target only: it never starts a SCSI conversation with anything but a disk. A host on the bus sends
SCSI SEND/RECEIVE carrying an `SMDI` header, a message ID and a 3-byte length (entry 0xB1AA2, table at 0x139FE0)
[code; untried].

| ID | SMDI message | Handler | Function |
|---|---|---|---|
| S1 | `0000` Master Identify | 0xB0D46 | replies Slave Identify |
| S2 | `0103`, `0105`, `0110`, `0120`, `0121`, `0122` | 0xAFAE6 | sample transfer state machine (next packet, abort, data packet, header request, header, begin) |
| S3 | `0123` | 0xB0D9A | send a sample to the host |
| S4 | `0124`, `0125` | 0xB0EFC, 0xB10CE | receive a sample |
| S5 | **`0200` MIDI message** | 0xB1464 | up to 512 bytes of raw MIDI fed into the MIDI input ring as if from a port; E-mu `18 7F` and `18 21` SysEx gets the unit's own device ID patched in. So notes, CCs and every message in these files work over SCSI |
| S6 | `F200`, `F204` | 0xB158E, 0xB1A04 | E-mu extensions (not decoded) |
| S7 | **`F202`** | 0xB16B8 | E-mu SysEx over SCSI **with the replies returned over SCSI** (explicit cases for Identity and the panel's `51`, `60`, `62`) |

### Sent on preset select: external links

The manual says a MIDI (external) link sends a program change on its channel when the preset is selected, and that
its fades scale the MIDI volume it sends [documented, W2]. The preset-select code (0xFAB4A) also sends, for every
external link (a link element whose +0x19 holds its MIDI channel; [file-formats.md](file-formats.md), L7), **CC 7,
CC 10 and the preset's initial values of controllers A–D** (P7 there). A controller mapped to 0x20 or 0x21 goes out
as pitch bend or channel pressure instead of a CC [code; untried].

## How it was found

The 4.62 image was loaded into Ghidra as 68020 code at 0x10000 (7,056 functions after analysis). The MIDI parser's
SysEx path leads to a dispatcher (0x111BAE) that takes `F0 18 21 dd …` and a table of handlers registered at boot
by command byte; following every registration found the `05`–`07` and `55` handlers. A second registration, for E-mu
product `7F`, leads to the panel handler. Each command's bytes were read from its comparison, not guessed.

The panel protocol was then tried on a unit over MIDI (11 Dec 2026): a session opened with exactly the predicted
reply, and key presses, screen dumps and LED reads worked. A survey on 14 Dec 2026 timed every reply.

The command bytes agree with [Ray Bellis's e-remote](https://www.emu.tools/#/e-remote) (its command table, read from the page's code), and the screen format with [lentferj/eosed](https://github.com/lentferj/eosed)'s (240×64, seven bits per byte).

**It is almost certainly E-mu's EOS Link protocol** [inferred]. EOS Link (shipped October 1999) was Mac/PC
software that showed the sampler's front panel and operated it over SCSI, for any E4 with EOS 4.01 or later
[reported: [Sonicstate, 26 Oct 1999](https://sonicstate.com/news/1999/10/26/e-mu-ships-eos-link-software/)]. The SCSI path above carries exactly this SysEx with its replies, and 4.62 also
accepts it over MIDI. A compiled-out graphics stream in the drawing code (a queue at 0x37334 feeding three empty
stubs, 0xB37DC/E4/EC) looks like the sending half of P5, removed from release builds [code; inferred].

### Practical notes from driving a unit this way

| ID | Note | Tag |
|---|---|---|
| T1 | **A screen reply waits for the redraw.** After a key that changes the page, a `51` reply arrives 1.5 s (Master), 1.9 s (a soft key opening a settings page) or 2.4 s (EXIT) after the key, whenever it was requested; six or seven page changes 0.3 s apart delay it 3–6 s. A cursor key costs nothing | measured 14 Dec 2026 |
| T2 | **A reader that gives up early goes one screen behind**: the late reply is taken for the next request's. Wait 8 s, drain the port, and read until two dumps agree | measured 14 Dec 2026 |
| T3 | A request sent while the unit is busy (a screen change, a drive scan, a take being processed) can go unanswered: retry | measured 11 Dec 2026 |
| T4 | Pause 0.25–0.4 s between key presses that change pages; 0.12 s is enough for Inc/Dec on one field | measured 11 Dec 2026 |
| T5 | Values stop at their ends, so "Decrement many times, then Increment n times" sets a list field to its n-th value from anywhere | measured |
| T6 | **While sampling is armed or recording, no remote command runs**: the arm loop polls only the local panel (and a PC keyboard), and the queue waits. A take armed on a threshold that never triggers locks remote control out until a sound arrives or EXIT is pressed on the unit; keys sent meanwhile run afterwards | measured 11 Dec 2026; code (0x11FF10, 0x11FF68) |
| T7 | How a take ends: armed → recording when either input passes the threshold (Force starts at once); F1, F6, ENTER or EXIT cancel an armed take; F1, F5, F6, ENTER or EXIT stop a recording and keep it; otherwise it stops when Length runs out. Nothing ends a take on silence, and MIDI can't stop it, so **Length decides when an automated take ends** | code (state 0xF06C6E, loop 0x1202EA) |
| T8 | **Don't ask an armed unit for its screen**: a screen request while armed made takes start about 165 ms early or not end on time | measured 12 Dec 2026 |
| T9 | Placing a take: the "Place" option needs the target preset to exist; it adds a voice with one zone. In the placement mode stored as −1 the key range comes from **the last MIDI note-on received** (stepping on if it repeats the previous take's key), so a synth played over MIDI is placed on its own key | code (0x6B17C, 0x1295DA) |
| T10 | New Sample takes the current sample's number if that slot is empty, otherwise the lowest free number 1–999 | code (0x12022C) |
| T11 | **A running diagnostics test also locks remote control out**: the tests run outside the main loop that takes SysEx from its queue. A remote can enter the password and start a test, but not leave it | code; measured 12 Dec 2026 (RAM test); untested for the others |
| T12 | Read the soft-key labels from the screen before each F key: the same key differs by row, and some of them erase. The EOS 4.0 manual's text gives wrong F numbers in places; its screen pictures agree with the code. See [menu-map.md](menu-map.md) | documented; code |

## Open questions

| ID | Question |
|---|---|
| Q4 | The `30` user-bitmap definitions (`17`/`18`), not yet drawn on our unit, and whether `30` behaves the same on stock EOS 4.62 (confirmed on 4.63) |
| Q5 | Which LED each P9 bit drives, and whether 0 or 1 lights it |
| Q6 | What P8/H3's level is (master volume is the likely answer) |
| Q7 | The remote disk commands (X2) and the SCSI path (X7) have not been tried on a unit |
| Q8 | What `55 77` and `55 0D 05` are for |
| Q9 | The panel mirror (Q1, Q2) with keys pressed on the unit has not been observed |
| Q10 | The SMDI extensions `F200` and `F204` |


# E6400: hardware

The E6400 Classic's main board is **AP524** (schematic drawing **SK524 "680x", rev C, 1 Oct 1997**), shared with
the E4XT and E-Synth Rack [documented: E-mu parts list and schematic]. Addresses come from the EOS 4.62 code: the
address decoding is inside programmed PLDs, so the schematic names each chip select but not its address.

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | CPU | Motorola 68020 (68C020), 25 MHz, no FPU (EOS uses GCC's soft-float) | documented (parts list); code |
| H2 | Program memory | flash ROM SIMM in socket CN14 ("1M × 32 ROM module", room for 4 MB); **2 MB fitted**, AMD-style 29F parts. Boot block and OS run in place from it | documented (schematic, technical notes); code; measured (Config page: CPU flash 2 MB) |
| H3 | CPU RAM | two DRAMs at U58/U59: 256K×16 (40-pin) = **1 MB** on the E6400, or 1M×16 (42-pin) = 4 MB (as on the E4X), chosen by jumpers W1/W2 | documented (schematic sheet 7); measured (Config page: CPU RAM 1 MB) |
| H4 | Sample RAM | four 72-pin SIMMs, 4–128 MB, on the sound chip's own bus; plus Sound ROM / Sound Flash SIMM sockets | documented |
| H5 | Voices | 64 per G-chip; a second chip on the polyphony connector gives 128 | documented; code |
| H6 | Settings memory | 93C46 serial EEPROM, 128 bytes (master settings) | documented (schematic); code |
| H7 | Display | 240×64 monochrome LCD, Toshiba T6963C-style controller, CCFL backlight | code; documented |
| H8 | Outputs | 8 balanced TRS: Main L/R and Sub 1–3 L/R; headphones from Main only. 8 × AD1860 18-bit DACs | documented |
| H9 | Sampling | stereo sample inputs → 16-bit sigma-delta ADC; AES/EBU in on the optional breakaway board; an internal resample tap | documented |
| H10 | MIDI | IN, OUT, THRU (THRU is a hardware copy of IN); a second MIDI port on the MIDI option card (channels 17–32) | documented; code |
| H11 | Storage | SCSI (Centronics 50), 3.5" HD floppy | documented |
| H12 | Effects | EMU8000 on the optional G-0.5 effects card (SK507) or on the main board where stuffed (E4X) | documented; code |
| H13 | Options | four 34-pin expansion headers: MIDI B / 32 channels, 8 outputs, ADAT; polyphony connector; board ID jumpers read by EOS | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | 68C020 | CPU | | documented |
| C2 | MemPAL (Altera EPM7032) | DRAM timing, ROM selects | | documented |
| C3 | 68901 MFP | interrupt controller and timers (its own UART is unused) | 0x5A0000–0x5A002E | documented; code |
| C4 | 85C80 | SCSI controller + Z8530-type SCC; **the SCC is the MIDI UART** | SCSI 0x480000–0x48000E, SCSI data 0x4A0000; SCC 0x4C0000 | documented; code |
| C5 | Intel 82078 | floppy controller | 0x560000–0x560007 | documented; code |
| C6 | K-chip (E-mu IT433, U76) | keyboard / button scanner: buttons, data wheel (quadrature), volume knob (RC timing, not an ADC) | 0x500000–0x50000E | documented (sheet 11); code |
| C7 | LCD controller (T6963C-style) | 240×64 display | 0x580000 | code |
| C8 | 93C46 | 128-byte EEPROM, bit-banged through a control latch | latch 0x400000 bits 4–6 | documented; code |
| C9 | G-chip "Sound Engine 2.0" (E-mu custom) | sample playback, 64 voices; owns sample RAM | 0x440000 (64 voices) / 0x43F000 + 0x440000 (128) | documented; code |
| C10 | H-chip "Digital Filter 1.5" (E-mu custom), × 2 per 64 voices | per-voice filters | 0x460000–0x46FFFF | documented; code |
| C11 | EMU8000 (E-mu, 1994; the AWE32's chip) with 256K×4 delay DRAM | effects, when fitted | 0x520000 (main board) / 0x530000 (effects card) | documented; code |
| C12 | AD1860 × 8, each with a TL072 | output DACs and filter/inverter stages | | documented |
| C13 | 16-bit stereo sigma-delta ADC; sample PLD; 1K FIFO | sampling path into the CPU bus | | documented |
| C14 | AV9170 PLL; digital audio transmitter and receiver | clocks, sample-rate select, AES/EBU (breakaway board) | | documented |

### Block diagram

Our simplified reading of the schematic (sheets 2–24). The links on the sound side aren't all traced; the arrows show
signal order.

```
 CPU side
   Flash ROM SIMM (CN14) ── boot block + EOS code, run in place
   CPU DRAM (1 or 4 MB) ─┐
                         │
                      68C020 (25 MHz) ── MemPAL
                         │
   ═══════════════ buffered bus ════════════════════════════════════════════
     │          │            │          │            │           │
   68901      85C80        82078     K-chip       LCD 240×64   93C46
   MFP        SCSI + SCC   floppy    scanner      controller   EEPROM
   IRQs,      │    │                 │  │  │
   timers     │    └─ MIDI IN/OUT    │  │  └ buttons = key numbers 80–127
              └ SCSI CN50            │  └─── data wheel (quadrature)
                                     └────── volume pot (RC timing)
   The MFP collects SCSI, SCC (MIDI), floppy, K-chip, FIFO and expansion interrupts into one CPU interrupt.

 Sound side
   CPU bus ─► G-chip 2.0 (64 voices; 2nd chip on the polyphony connector = 128)
                │  └── sample RAM: 4 × 72-pin SIMM; Sound ROM / Flash SIMM sockets
                ▼ serial voice data (odd / even channels)
              H-chip ─► H-chip (filters)
                ▼
              EMU8000 effects (card or main board, else bypassed)
                ▼
              8 × AD1860 ─► 8 × TL072 (filter + inverter) ─► 8 balanced TRS outs
   Sampling: inputs ─► 16-bit ΣΔ ADC ─┐
             AES/EBU in (option) ─────┼─► sample PLD ─► 1K FIFO ─► CPU bus ─► (CPU writes sample RAM)
             resample tap (DAC data) ─┘
```

## Memory map

From a sweep of every absolute address in EOS 4.62, labelled by what the surrounding code does, and the boot block
[code].

| ID | Address | Contents | Confidence |
|---|---|---|---|
| A1 | 0x000000–0x00FFFF | flash: boot block (v2.0a), the three small bottom sectors | high |
| A2 | 0x010000–0x13FFFF | flash: the OS (4.62's payload runs 0x10400–0x140000, with a few KB of zeros near the end) | high |
| A3 | 0x140000–0x1FFFFF | flash: **Resident Flash** (768 KB, three 256 KB blocks): flash presets and sequences, managed from Master → Bank → Flash | high |
| A4 | 0x400000, 0x404000, 0x408000, 0x40C000 | write-only control latches, each with a RAM shadow. 0x400000: bits 4–6 the EEPROM (0x40 chip select, 0x20 data, 0x10 clock), bit 8 the LCD's command/data select. 0x40C000: front-panel LEDs; bit 8 the MIDI LED | high |
| A5 | 0x43F000–0x43FFFF, 0x440000–0x440FFF | G-chip register windows, 4 KB per chip. One chip at 0x440000 on 64-voice units; both from 0x43F000 with 128 voices ("128 Channel Card Installed" when the second answers) | high |
| A6 | 0x460000–0x46FFFF | H-chip per-voice filter blocks: base 0x464000 with 64 voices, 0x460000 with 128 | high |
| A7 | 0x480000–0x48000E | SCSI controller (8 byte registers) | high |
| A8 | 0x4A0000 | SCSI data port (probably pseudo-DMA) | medium |
| A9 | 0x4C0000 | SCC: the MIDI UART (MFP GP7 interrupt) | high |
| A10 | 0x500000–0x50000E | K-chip: reg 0 key code, reg 2 key data, reg 4 status (bit 7 event waiting, bit 6 new wheel/volume value), regs 6/8 value, reg 0xE control | high |
| A11 | 0x520000 / 0x530000 | EMU8000: main board / effects card (chosen by the board ID). Index/data pair, registers = (register << 5) \| channel; EOS probes for ID 0x50 | high |
| A12 | 0x540000–0x54FFFF | expansion bus; 0x54FF00 serviced on MFP GP6 when an option is fitted (probably the MIDI option card's SCC). The boot block's debug monitor expects an SCC here too | medium |
| A13 | 0x560000–0x560007 | 82078 floppy controller (DOR 2, MSR 4, FIFO 5, DIR/CCR 7) | high |
| A14 | 0x580000 | LCD controller | high |
| A15 | 0x5A0000–0x5A002E | 68901 MFP (24 registers on even addresses) | high |
| A16 | 0x5E0000 | jack-detect read latch (Sub 1–3 plugs) | high |
| A17 | 0x41C000 | keyboard models: the wheels and sliders ADC | medium |
| A18 | 0x414004/6, 0x4E0000, 0x5C0000 | unknown (few references; 0x414004 is probed by a dropped boot self-test) | — |
| A19 | 0xF00000–0xFFFFFF | CPU RAM (1 MB; 3 and 4 MB units start lower: boot probes 0xC4428A, 0xD4428A, 0xE4428A, 0xF4428A). Stack top 0xFFBFFE | high |

**CPU RAM at run time** (1 MB unit) [code]:

| ID | Range | Contents |
|---|---|---|
| B1 | 0xF00400–0xF083FF | initialised data (32 KB), copied from flash 0x138000 at reset |
| B2 | 0xF08400–0xF7B50F | other statics (~460 KB), including an 80 KB core heap at 0xF3027E |
| B3 | 0xF7B510–0xFD109F | **preset heap** (~350 KB; "Preset 341k" free with an empty bank): presets and sequences. Its start is an initialised-data value at 0xF06664 |
| B4 | 0xFD10A0–0xFE109F | 64 KB temporary handle pool (512 KB on 3/4 MB units) |
| B5 | 0xFE10A0–0xFF77FF | sample header table: 1,000 × 92 bytes |
| B6 | 0xFF7800–0xFF9FFF | 10 KB buffer |
| B7 | up to 0xFFBFFE | stack |
| B8 | 0xFFC000 | vector table (copied there by the boot block) |

### Interrupts and timing

**MFP vectors** (base 0x40) [code]:

| ID | Vector | Source | Handler |
|---|---|---|---|
| I1 | 0x40 | GP0 floppy | 0x12E558 |
| I2 | 0x41 | GP1 write-to-ROM fault | 0x102FCE |
| I3 | 0x42 | GP2 sampling FIFO half-full | 0x12E5C8 |
| I4 | 0x43 | GP3 SCSI | 0x12E588 |
| I5 | 0x45 | Timer C (acknowledged only) | 0x12E458 |
| I6 | 0x46 | GP4 K-chip | 0x12E528 |
| I7 | 0x47 | GP5 expansion 2 | 0x12E678 |
| I8 | 0x48 | **Timer B: the system tick** | 0x12E468 |
| I9 | 0x4E | GP6 expansion 1 | 0x12E618 |
| I10 | 0x4F | GP7 SCC (MIDI) | 0x12E4E8 |

Timer B runs at 500 µs (4 MHz ÷ 10 × 200); the handler works on every second interrupt, so **EOS ticks at 1 ms**.
Each tick advances the tempo and millisecond clocks, then runs a scheduler of due tasks with interrupts re-enabled.
Sequencer events are therefore timed to 1 ms, and all events on one tick go out back to back. On external clock,
each F8 jumps the song position by PPQ/24 with no interpolation and no flywheel [code].

### Sound chips (what the code shows)

| ID | Item | Detail | Tag |
|---|---|---|---|
| G1 | G-chip voice block | 0x40 bytes per voice, 64 per chip (the 4 KB window) | code |
| G2 | +0x00 | control/flags; bits 31–20 read back the current level | code |
| G3 | +0x04 | pitch: playback-rate increment, 0x1000 = original pitch | code |
| G4 | +0x0C | loop end, stored inverted | code |
| G5 | +0x10 | high word pitch target; low word target level (bits 15–4) + ramp rate (bits 7–0): **levels ramp in hardware** | code |
| G6 | +0x14 / +0x18 | loop start (flag bit 26) / sample address | code |
| G7 | +0x20–0x2E | 8 words cleared at voice start, probably per-output levels | inferred |
| G8 | base block +0x30/+0x34, +0x1C/+0x1E | host sample-RAM address (word address) and host data ports: the CPU streams sample RAM through these | code |
| G9 | H-chip block | 0x80 bytes per voice, 16 per page, voices interleaved over pages; mode byte at +0x7B from a table `37 01 13 25` at 0x9CF6A, the same table and layout as the Ultra's | code |
| G10 | Filter types | 22 records × 0x1E bytes at 0xE253E: type ID (same IDs as the Ultra), name, coefficient function, pole variant, display formatter. Displayed frequency = 20000 Hz × (1002/1024)^(255 − value) | code |
| G11 | Modulation | done in software: per voice, a control tick applies the 24 patch cords incrementally, runs 3 envelopes, 2 LFOs and glide, and rewrites chip registers | code (0xFD8C0) |

No register documentation for the G-chip or H-chip has been published by E-mu [reported: none found in searches].
The [EOS 4.71 beta project](https://github.com/rfidmusic/EOS-4.71-beta) has decoded the H-chip's coefficient format
on the Ultra; the Classic uses the same chip and block layout at different addresses.

### Analogue outputs (traced from the schematic, sheets 20–21)

| ID | Stage | Detail | Tag |
|---|---|---|---|
| O1 | DAC | AD1860 voltage output → three-capacitor low-pass around one half of a TL072 (in-phase leg) | documented (schematic) |
| O2 | Inverter | the other half of the TL072, unity gain (ring leg) | documented |
| O3 | Output | **truly balanced**: tip in-phase, ring inverted, each through 1 kΩ + 150 Ω, about 1.15 kΩ source impedance per leg (not the 50 Ω the earlier EIV manual quotes) | documented; inferred (impedance) |
| O4 | Mute | a 2N3904 per leg shorts it to ground while the power-rail sensor holds MUTE | documented |
| O5 | TS plug | the ring leg is shorted to sleeve through 1.15 kΩ: harmless, 6 dB less, no common-mode rejection | inferred |
| O6 | Sub jacks | plug detection (lines JKDET0/1): a plug in a Sub output takes that bus off the Mains and out of the effects | documented; code |
| O7 | Headphones | Main L/R only, TL072 + discrete 2N3904/2N3906 buffer + 22 Ω, own mute | documented |

### Settings EEPROM

128 bytes (64 words), a packed image of about 40 master settings (MIDI basic channel, device ID, sequencer preferences
including MIDI Clock Out…) with a checksum in the last byte. The multimode map is not kept there: it travels with the
bank. Diagnostics (Master → Utils → Tests, E-mu's documented code 1358) include Initialize EEPROM, which restores the
defaults [code; documented].

### Diagnostics

Master → Utils → Tests (code 1358): Panel, RAM, Jacks, Auto and Serial tests, then under More▲ floppy tests, hard-disk tests, FX RAM,
Sound SIMM and Initialize EEPROM [measured 17 Dec 2026 (the menus); documented]. **Several destroy data**: the RAM test clears the
RAM bank, and asks first only if the bank holds something; the floppy write test overwrites the floppy after `Insert Test Floppy`;
HDwrite erases the hard disk after two questions [code; documented]. While a test runs the unit reads no SysEx, so a remote can start
one but not stop it [code; measured 12 Dec 2026 for the RAM test]. One full RAM cycle over 72 MB took over 10 minutes [measured 12 Dec
2026]. The Serial Test checks a MIDI OUT to MIDI IN loop [measured 17 Dec 2026]; E-mu's service notes say its RS-232 part tests an
interface used only in development [documented]: very probably the debug port the boot block's monitor expects
([boot-and-firmware.md](boot-and-firmware.md)) [inferred]. Every key is in [menu-map.md](menu-map.md).

## Sources

| ID | Source | Used for |
|---|---|---|
| Z1 | E-mu technical documents: schematic SK524 "680x" rev C (sheets 2–24; sheet 6 control registers, 7 CPU ROM and RAM, 11 keyboard/button scanner, 20–21 outputs) | block diagram, chips, outputs, RAM options |
| Z2 | E-mu technical documents: "E4XT, E-Synth Rack, e6400 Parts List" | chips and counts |
| Z3 | E-mu technical documents: service notes (boot ROM and flash requirements, diagnostics) | flash size, diagnostics |
| Z4 | EOS 4.62 and boot v2.0a, read in Ghidra | every address |

Details in [sources.md](sources.md).


# E6400: boot and firmware

## Firmware images

**Where it lives.** All CPU code is in the 2 MB flash SIMM at address 0 and runs in place [code]:

| ID | Flash range | Contents | Written by |
|---|---|---|---|
| F1 | 0x000000–0x00FFFF | boot block ("E-mu boot v2.0a" on the unit studied) | never by an OS update; only by E-mu's own tools or a programmer |
| F2 | 0x010000–0x13FFFF | the OS (EOS) | the boot block's floppy update |
| F3 | 0x140000–0x1FFFFF | Resident Flash: user presets and sequences | EOS (Master → Bank → Flash) |

The flash is AMD-style (JEDEC 29F) on a 32-bit bus, commands on all four byte lanes: unlock `AAAAAAAA` to 0x15554
and `55555555` to 0xAAA8; autoselect `90`, reset `F0`, program `A0`, sector erase `80` then `30`. E-mu's Flash Prep
accepts device codes 0x58, 0x20, 0x52, 0xA4 and 0xAB; the 2 MB part (0x58) is bottom-boot: 32K, 16K, 16K, 64K, then
15 × 128K sectors [code: Flash Prep].

**How builds are distributed.** E-mu shipped each OS as a DOS program that writes a 1.44 MB floppy. The program is a
5,668-byte stub with the raw floppy image appended byte for byte; the floppy image is the OS image [code]. The
Classic image format:

| ID | Offset | Field | Tag |
|---|---|---|---|
| M1 | 0x00 | magic `0x12345678` (big-endian) | code |
| M2 | 0x04 | build name (text) | code |
| M3 | 0x1C | payload length in 512-byte blocks (4.62: 0x97E) | code |
| M4 | 0x20 | checksum: 32-bit sum of the payload's big-endian longs from 0x400 | code; checked against the 4.62 image |
| M5 | 0x400 | the 68020 vector table (1 KB), then code. **Uncompressed**; loads at 0x10000 (file offset = address − 0x10000) | code |

**Ultra builds are different** and don't run on a Classic: ColdFire code, magic `0x76543211`, LZ77-compressed (an
MSB-first bit stream: a flag bit, then an 8-bit literal or an 8-bit distance and 8-bit length into a 256-byte window)
[code: EOS 4.61 and the Ultra Flash Prep]. 4.6x is the newest Classic OS; 4.7 is Ultra-only [documented].

**At reset** the OS's vector (0x10404 → 0x12E408) sets the cache, copies 0x8000 bytes of initialised data from flash
0x138000 to RAM 0xF00400, and starts the OS at 0x104FDE [code].

**What EOS is built with** [code; inferred]: C++ of the cfront era (about 1,500 virtual calls through tables with
cfront's 8-byte entry layout: a 16-bit `this` adjustment then the function pointer) compiled with the GNU toolchain
for m68k: the double-precision soft-float is libgcc's `lb1sf68.S` instruction for instruction. The calling convention
is GCC's (arguments on the stack, result in d0, d0–d1/a0–a1 scratch), so modern `m68k-elf-gcc -m68020` code can call
EOS and be called by it.

## Boot sequence

The boot block v2.0a was read in full: 305 functions, of which a conservative walk from reset reaches 190; the
unreached 133 are all accounted for (unused library code, unused floppy write and format routines, stubs, a dropped
self-test). Interrupts stay masked throughout boot. EOS 4.62 never calls into the boot block. The boot never writes
or formats a floppy [code].

| ID | Step | What happens | Tag |
|---|---|---|---|
| B1 | Power on | latches, MFP and LCD set up; "E-mu boot v2.0a" | code; measured (seen on the unit's power-on screen, by 15 Dec 2026) |
| B2 | Keys held at power-on | read once from the scanner. Only the debug-monitor combinations below count; **anything else, ENTER included, is ignored** | code |
| B3 | Self-tests | Scanner (a K-chip register reads back), Serial (the MIDI SCC answers: reset, write and read back 0xAA), Jack Detect and Floppy (both always pass). Each pass lights another LED. A failure asks to continue: **ENTER continues, EXIT hangs**. In every boot prompt only ENTER and EXIT count | code |
| B4 | Floppy check | reads sector 0. Only magic `0x12345678` counts; no disk, or a DOS or bank floppy, is ignored. If found: shows the image's name and asks to update the flash (see [Firmware update](#firmware-update)) | code |
| B5 | Boot from flash | checks the magic at 0x10000, then the checksum (M3, M4). If good: copies the image's 1 KB vector table from 0x10400 to RAM 0xFFC000 and jumps to its reset address | code |
| B6 | Bad or missing OS | waits 8 s and goes back to B4 ("Checking floppy…"), forever | code |
| B7 | After a failed update | "Try to boot from FLASH?": ENTER → B5; EXIT → "Boot Failed", hang | code |

**Power-on keys for the debug monitor** [code]:

| ID | Held | Monitor port speed | Crystal assumed |
|---|---|---|---|
| K1 | Previous Page + Next Page | 38.4 kbaud | 16 MHz |
| K2 | cursor left | 38.4 kbaud | 14.86 MHz |
| K3 | cursor up | 76.8 kbaud | 14.86 MHz |
| K4 | cursor down | 115.2 kbaud | 14.86 MHz |
| K5 | cursor right | 153.6 kbaud | 14.86 MHz |

The screen shows "[debugging @NN.Nkb...]" and, after the keys are released, waits for the monitor's serial chip.
**On a production unit it should hang there; power off to recover** [inferred from the code; not tried]. The monitor needs a Z8530-type SCC at
0x54FF00 on a development board plugged into the processor breakout connectors, which production boards don't carry
(on SK524 rev C the MFP's serial pins are tied off) [code; documented: schematic].

**The debug monitor** (unreachable on production units, read from the code): it programs that SCC (×16 clock, 8N1),
prints the clock and time constant, moves the vector base to 0xFFC000, and runs a command loop:

| ID | Command | Function |
|---|---|---|
| D1 | `t1` | **GDB remote protocol**: `$…#cs` packets; `?` → `S05`; `g`/`G` registers; `m`/`M` memory; `c`/`s` continue/step; `k` |
| D2 | `t0` | standalone mode, `*` prompt: `r REG[=v]`, `m[bwla] addr[..addr]`, `m[bwl] addr=data`, `c`/`s [addr]`, `x n` / `y n` (H-chip / G-chip registers), `z a..b` (sound memory), `h` help |
| D3 | `i` | route bus/address errors, trace and other exceptions into the monitor |
| D4 | `b addr,len:` + raw bytes | binary download with a 16-bit sum reply. Into 0x10000–0x13FFFF it erases the OS region on the first segment, programs each segment, and rebuilds the image header on the header segment. So E-mu flashed development builds over this port |

**Once EOS is running** [code]:

| ID | Item | Detail |
|---|---|---|
| E1 | CPU RAM size | probed by writing patterns at 0xC4428A, 0xD4428A, 0xE4428A and 0xF4428A (1, 3 or 4 MB) |
| E2 | Sound chips | the second G-chip window answering means 128 voices ("128 Channel Card Installed"); the EMU8000 probe (ID 0x50) sets "Effects Installed" |
| E3 | **Disk held at power-on** | checked during OS start (0x105366): "Skipping mount step". EOS doesn't mount the SCSI drives and doesn't load the Auto Load bank, leaving the floppy current. An escape from a hanging SCSI device or a bad auto-load bank. Not in the EOS 4.0 manual |
| E4 | Auto Load bank | otherwise loaded after the mount (drive/folder/bank at 0xF06256/58/5A); with no bank loaded and flash sound memory fitted, the first flash preset not named "Empty" or "Untitled" is selected |

## Firmware update

| ID | Topic | Detail | Tag |
|---|---|---|---|
| U1 | Route | **floppy only** on the Classic: power on with the OS floppy in the drive; the boot block finds it (B4) and asks "Update FLASH from floppy?". EXIT skips, ENTER updates | code; documented (EOS manual) |
| U2 | What it writes | erases and programs **0x10000 up to min(flash size, 0x140000)** in 256 KB chunks through a buffer at RAM 0xE00000 ("Erasing FLASH…", "Updating FLASH…"). The boot sectors and Resident Flash are never touched | code |
| U3 | Checks | the update itself doesn't check the floppy image's checksum; B5 does, at the next boot, so a bad image is found only after the old OS is gone, and the unit then waits in B6 for a good disk | code |
| U4 | Recovery | because the boot block is never rewritten and loops on B4/B6, **any good OS floppy recovers a unit whose OS is broken**, as long as the boot block itself is intact | code; measured 17 Dec 2026 (after U10) |
| U5 | Errors | "Prog err", "Erase error", "Floppy read err" → B7 | code |
| U6 | Afterwards | initialise the EEPROM and recalibrate (Master → Utils → Tests) | documented (technical documents) |
| U7 | Flash Prep (Classic v1.0) | a separate floppy in the 4.62 package: offers to save the current system to floppy, prepares the auxiliary flash, then installs the new OS disk. May not leave Resident Flash alone: save anything stored there first | code; inferred |
| U8 | Backing up the installed OS | a stock soft key **CpySys** on a disk screen ("Saving System to Floppy") writes the flash from 0x10000 (header + payload) to a floppy **in the update-disk format**, offering to format it first. It gave no error on a disk with bad sectors, so read the disk back on a computer before relying on it | code; measured 17 Dec 2026 (the bad disk) |
| U9 | Over MIDI | **not on the Classic.** Boot v2.0a has no MIDI download, and EOS 4.62 drops MIDI File Dump. E-mu's E-Loader manual describes OS-over-MIDI for "EOS samplers" (hold ENTER at power-on, MIDI File Dump of a `.dli`), but the code for it ("Download OS from MIDI?", "Searching for OS…", File Dump of type `CEXE`/`EXE`) exists only in the **Ultra** loader that Ultra Flash Prep installs | code; documented (E-Loader manual) |
| U10 | **A disk with bad sectors** | leaves the unit without a working OS: the boot block found the OS on it, erased the flash, then hit a read error during "Updating FLASH…" and asked "Try to boot from FLASH?" (not taken). Updating again from a good 4.62 disk restored the unit. Use only a disk that reads back without errors, and have a second good one ready | measured 17 Dec 2026 |
| U10 | Size limit | the OS region ends where Resident Flash starts (0x140000); 4.62 is about 1.24 MB | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | The boot block was read from a community dump labelled v2.0a whose OS half is byte-identical to the official 4.62; the unit studied shows v2.0a at power-on (seen on the unit), but its own boot block hasn't been read out, so the two are known to share a version, not proven byte-identical |
| Q2 | Other boot block versions (earlier Classic units) haven't been compared |
| Q3 | What Flash Prep's "auxiliary flash" step writes, exactly |
| Q4 | The EOS 4.10a image studied ends about 84 KB short of its header's length |


# E6400: file and filesystem formats

Where the E6400 keeps user data, and the byte layout of each stored item. Everything is read from EOS 4.62 (Classic)
unless the tag says otherwise; firmware addresses are 4.62 CPU addresses. **measured** here means our own reading
of real bank files: E-mu's downloadable banks `GRUNGEFX`, `RFX` and `Vocoder&` (saved by Ultras) and two banks shared
by owners, read on 9 and 16 Dec 2026. **reported** means another project's finding, linked
where it is cited (all are listed in [sources.md](sources.md)). No file written to these layouts has been loaded on a unit for this page yet.

The OS-update floppy image is in [boot-and-firmware.md](boot-and-firmware.md) (M1–M5, U8); the remote-disk and
preset-dump commands that move data over MIDI or SCSI are in [midi-undocumented.md](midi-undocumented.md).

## Storage

| ID | Medium | Holds | Format | Tag |
|---|---|---|---|---|
| M1 | 2 MB flash SIMM | boot block (0x000000), the OS (0x010000), and **Resident Flash** (0x140000–0x1FFFFF): user presets and sequences, untouched by OS updates | Resident Flash's record layout is not decoded | code |
| M2 | SCSI hard disks, removable disks, CD-ROMs, SD-card images in SCSI emulators | banks in folders | the **EMU3** filesystem (below); no FAT on the Classic | code; reported ([mpc2emu](https://github.com/lentferj/mpc2emu), [emu3fs](https://github.com/dagargo/emu3fs)) |
| M3 | 1.44 MB floppy, EOS format | **one bank**, spread over as many disks as it needs | no filesystem: a 76-byte header on block 0, then the bank file as a raw stream | code |
| M4 | 1.44 MB floppy, DOS (FAT12) | banks, EIIIX exports, MIDI files, WAV/AIFF | a PC filesystem, 8.3 names | code |
| M5 | MIDI and SCSI | the same objects, moved by SysEx, Sample Dump or SMDI. The remote-disk listing shows the hierarchy drive → folder → bank → items, each item with a type letter (D/F/B/P/S), a three-digit number and a 16-character name | [midi-documented.md](midi-documented.md), [midi-undocumented.md](midi-undocumented.md) (L1–L14) | code |

**Byte order.** A bank file is big-endian throughout except the sample chunk (`E3S1`), whose header is always
little-endian and whose **PCM data is little-endian on SCSI disks and big-endian on floppies**, EOS or DOS [code;
untested on a unit]. The bank code writes samples straight from sound memory (0xD8990 reads the window at
`0x40000000 + address`), so the drive's transfer loop sets the byte order:

| ID | Path | Read | Write | Result |
|---|---|---|---|---|
| W1 | SCSI disk block transfer (0xA0BF8) | 0x9FA90 builds each word as `b1<<8 \| b0` | 0x9FD34 sends the low byte first | **little-endian** on disk |
| W2 | Floppy sector transfer (0xBEFE2, which picks the sound-memory loops when address bit 30 is set) | 0xBE954 builds `b0<<8 \| b1` | 0xBEA56 sends the high byte first; part-sectors use a plain copy (0x10E17C) | **big-endian** on floppy |

So a bank file copied unchanged between a disk and a floppy loads and plays noise. To convert, swap the bytes of each
`E3S1`'s data, from the start offset of its first channel to the chunk end [code]. A floppy tool ([E-mu-systems-Floppy-Image-Tool](https://github.com/covert-skunkworks/E-mu-systems-Floppy-Image-Tool)) and E-mu's own
advice (W10: some banks on DOS floppies are byte-swapped and load when renamed `.b4e`) agree [reported; documented].
The other SCSI loops, which don't swap (0x9F75E, 0x9F932, 0xA02C4, 0xA06C2; called from 0xB0914 and 0xB0AAC), are
probably SMDI's, which is big-endian [inferred].

## Formats

### Bank file (`.E4B`): the container

| ID | Item | Layout | Tag |
|---|---|---|---|
| B1 | File | `FORM`, u32 size, form type[4], then chunks; no padding between chunks | code; measured |
| B2 | Chunk | tag[4], u32 size, **u16 index**, body. The size counts the index, so the next chunk is at +8+size. `TOC1` has no index | code (0xDF974); measured |
| B3 | FORM size | file length − 12 in EOS-saved banks; length − 10 in the `RPIW` files; two of E-mu's downloads declare more than their length (their tables of contents still check out) | measured |
| B4 | Chunk order on save (0xE07F0) | `TOC1` (when it fits), `E4Ma`, presets (`E4P1`, or `E3P1` kept as it came), samples (`E3S1`), sequences 0–49 (`E4s1`) | code |
| B5 | Load | if a `TOC1` is read, **the loader trusts it** and stops walking the chunks: only listed chunks load (0xDFBB8). Otherwise it walks every chunk (0xDF974) | code |

**Form types**

| ID | Form | Meaning | 4.62 | Tag |
|---|---|---|---|---|
| G1 | `E4B0` | an EOS 4 bank | reads, writes | code |
| G2 | `E4Br` | a bank that refers to ROM or SIMM content: written when any preset uses a sample or linked preset numbered 1000 or more, or a channel uses such a preset (0x11E43C, 0x11E38C). DOS extension `E4R` | reads, writes | code |
| G3 | `ExB0` | an EIIIX bank (`E3P1` presets + `E3S1` samples), written by "save as EIIIx" (0xD5DB4) | reads, writes | code |
| G4 | `E3B0`, `EiB0`, `E2B0` | EIII, ESi and EII banks | reads only (converted on load) | code |

**Chunk tags**

| ID | Tag | What it is | 4.62 | Tag |
|---|---|---|---|---|
| C1 | `TOC1` | table of contents (below) | reads, writes | code; measured |
| C2 | `E4Ma` | the multimap: MIDI channel → preset, volume, pan, submix (below) | reads, writes | code |
| C3 | `E4P1` | an EOS 4 preset; index = preset number 0–999 (below) | reads, writes | code |
| C4 | `E3S1` | a sample; index = sample number (below) | reads, writes | code |
| C5 | `E4s1` | a sequence; index = sequence number (below) | reads, writes | code |
| C6 | `E3P1` | an EIII/EIIIX preset kept as it is; bank save writes it back after converting (0xD80AC) | reads, writes | code |
| C7 | `EiP0` | an ESi preset | reads, doesn't write | code |
| C8 | `EMSt`, `EMS0` | master setup / multisetup (below) | **neither reads nor writes** | code; measured |
| C9 | `RFs0`, `RFp0`, `RPIW` | RFX-32 effects card (an Ultra option): setup; effect preset (wraps a `RIFX`/`FXPR` form); whole-file program (wraps `RIFX`/`FXPG`) | names only; bank load skips them | code; measured |

### `TOC1`: table of contents

No u16 index after the chunk size; then 32-byte entries, one per chunk, in file order. Written by 0xE15A2: `E4Ma`
first, then presets, samples, sequences. The master setup is never listed.

| ID | Entry offset | Field | Tag |
|---|---|---|---|
| T1 | +0x00 | tag[4] | code; measured |
| T2 | +0x04 | u32 body length, **not** counting the chunk's u16 index (= chunk size − 2) | code; measured (498 entries in 5 banks, all right) |
| T3 | +0x08 | u32 file offset of the chunk header (its data is at offset + 10) | code; measured |
| T4 | +0x0C | u16 index | code; measured |
| T5 | +0x0E | name, 16 characters, then a NUL at +0x1E. `E4Ma`'s entry holds "Multimap" | code |
| T6 | +0x1F | **never written**: whatever was left in the buffer (some readers take it for a MIDI program number) | code |

4.62 rejects a table whose length + 8 is more than 0x9D08 bytes, or which has 1,257 or more entries, and then walks
the chunks instead; the writer leaves the table out when it would be that big [code]. **A bank written by another
tool must either list every chunk in its `TOC1` or have no `TOC1`.**

### `E4Ma`: the multimap

Reader 0xE1FF4, writer 0xE2074. 0x100 bytes: 32 channels (A1–16, B1–16) × 8 bytes [code].

| ID | Offset | Field | Tag |
|---|---|---|---|
| A1 | +0 | s16 preset (−1 = none) | code |
| A2 | +2 | volume, signed (EOS keeps it × 32 internally) | code |
| A3 | +3 | pan, signed (× 32 internally) | code |
| A4 | +4 | submix (below) | code |
| A5 | +5–7 | always 0; ignored | code |

**Submix** in Multi mode (0xFC2FE): any negative value = the voice's own routing, so −2 (seen in an Ultra-saved
bank) acts as −1 on 4.62; 0 = Main; 1–3 = Sub 1–3 when that output is enabled, otherwise Main; 4–7 are kept only
with an output-expansion flag set, otherwise Main [code].

### `E4P1`: preset

Offsets are from the start of the body, after the chunk's u16 index (projects that count from the index give these
+ 2). The table at 0xECE38 maps every SysEx parameter ID to a descriptor (class, min, max, offset, bit offset, width,
getter, setter), which is how most fields here were named [code].

**Preset header** (0x52 bytes; new-preset init 0xE5886):

| ID | Offset | Field | Tag |
|---|---|---|---|
| P1 | +0x00 | name, 16 bytes | code |
| P2 | +0x10 | u16 offset of the first element (0x52) | code |
| P3 | +0x12 | u16 element count | code |
| P4 | +0x18 / +0x19 | transpose / volume (dB, signed) | code |
| P5 | +0x1A–0x31 | **never read by 4.62**, only carried through load and save (no reader among the functions that take a preset pointer). New presets get +0x1A = 0x78, +0x27 = 4, +0x29 = 1, the rest 0; the EIII import zeroes +0x1A..+0x2D. Seen: +0x27/+0x29 = 5/0 on a two-voice preset, +0x31 = 0/1/2, +0x1E = 0x0B once | code; measured |
| P6 | +0x32 / +0x34 | **validity stamp for the 4.x fields** (P7, P8): valid when +0x32 holds 0x5223 and the u16 at +0x34 is under 1000 (126 in every preset seen); the value is not otherwise used (compared only at 0xFAA76, 0xFAB4A, 0x114654, 0x114804). On preset select a bad stamp is reset to 126, the FX to 0 and the controllers to 0xFF | code; measured |
| P7 | +0x36–0x39 | initial values of controllers A–D (0xFF = off) | code; measured |
| P8 | +0x3A–0x49 | FX A and B | code |
| P9 | after the last element | 2 zero bytes | reported ([ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss)) |

**Elements** (voices and links) follow, chained: each starts with a u16 size, the distance to the next. A new voice
or link is 0x132 bytes; a voice is **0x11C + 22 × zones** bytes, with at least one zone slot. At most 255 elements
per preset (0xE5B40); new link 0xE73E8, copy 0xE7498. A new preset is 0x184 bytes: the header plus one voice [code].

| ID | Element offset | Field | Tag |
|---|---|---|---|
| L1 | +0x00 | u16 size | code |
| L2 | +0x02 | number of zones (voices) | code |
| L3 | +0x0C–0x0F | key low, low fade, high fade, high | code |
| L4 | +0x10–0x13 | velocity low, low fade, high fade, high | code |
| L5 | +0x14–0x17 | real-time range | code |
| L6 | +0x18 | kind: 0 = voice, 1 = link | code |
| L7 | +0x19 | a link's MIDI channel; non-zero = an external link | code; reported ([sampler_doc](https://github.com/FireNX70/sampler_doc)) |
| L8 | +0x1C | u16 linked preset; for an external link, 7-bit program + 4-bit bank | code; reported ([sampler_doc](https://github.com/FireNX70/sampler_doc)) |
| L9 | +0x20 / +0x21 / +0x22 | transpose / coarse tune / fine tune | code |
| L10 | +0x34 / +0x35 | volume / pan | code |
| L11 | +0xBC–0x11B | **24 patch cords** × 4 bytes: source, destination, amount, unused (below) | code |
| L12 | +0x11C | zones, 22 bytes each (voices) | code |

Selecting a preset sends MIDI for its external links: [midi-undocumented.md](midi-undocumented.md), X8.

**Voice parameters** between +0x19 and +0xBB (filter, envelopes, LFOs) are reached through the SysEx parameter
descriptors [code]. Another project's map of them [reported, [sampler_doc](https://github.com/FireNX70/sampler_doc); tested on an E4 with EOS 4.10a]:

| ID | Offset | Field |
|---|---|---|
| V1 | +0x1A | u16 delay |
| V2 | +0x2D | a link's MIDI filter bits |
| V3 | +0x38 | filter type |
| V4 | +0x6C / +0x7A / +0x88 | the three envelopes |
| V5 | +0x96 / +0x9E | LFO 1 / 2 |
| V6 | +0xA5 / +0xA7 | lag 1 / 2 |

A single-zone voice keeps fine tune, volume and pan in the voice; a multi-zone voice keeps them in each zone
[reported, [ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss); on an E4XT]. Each zone-capable parameter has both a voice and a zone descriptor (0xF455C) [code].

**Cords:** all 24 slots are live [code]. New-voice init (0xE559C) clears the 0x60 bytes and fills slots 0–7 with the
default routing (`0c401e00 10300800 60300000 11aa1000 0c380000 50380000 08380000 16087f00`, also seen in E-mu's own
banks); the engine's cord setup (0xFC87C) loops over all 24; the EIII import fills up to slot 23. The voice pages
include "Cords 18 to 23" (0x45F63), so all 24 should be editable on the panel [inferred]. **The SysEx parameters
reach only slots 0–17.**

**Zones** (22 bytes; new-zone init 0xE51D2, 0xE52CA):

| ID | Zone offset | Field | Tag |
|---|---|---|---|
| Z1 | +0–3 | key low, low fade, high fade, high | code |
| Z2 | +4–7 | velocity low, low fade, high fade, high | code |
| Z3 | +8 | s16 sample number | code |
| Z4 | +10 | s16 fine tune | code |
| Z5 | +12 | original key | code |
| Z6 | +13 | volume | code |
| Z7 | +14 | pan | code |
| Z8 | +15 | **stereo side**, read at note-on (0xFC1B8): for a stereo sample 0 plays both sides, 1 the left only, 2 the right only. Only the EIII import sets it (from EIII zone byte 0x2F bits 0–1); Expand Voice copies +15..+17 | code; inferred (which value is which side, from the sample's channel bits) |
| Z9 | +16–21 | bytes +16, +17, s16 +18, s16 +20, all 0 on init. The EIII import sets +16 from bit 2 of the same EIII byte. 4.62 never reads them | code |

### `E3S1`: sample

Written by 0xD8990: a 0x5C-byte header (0xD8A8C), then the left data, then the right. Offsets are from the body,
after the chunk's u16 index. **The header is little-endian** (every 32-bit field and the rate), unlike the rest of
the bank [code; measured].

| ID | Offset | Field | Tag |
|---|---|---|---|
| S1 | 0x00 | name, 16 characters, space-padded, no NULs | code |
| S2 | 0x14 / 0x18 | start, left / right | code |
| S3 | 0x1C / 0x20 | end, left / right | code |
| S4 | 0x24 / 0x28 | loop start, left / right | code |
| S5 | 0x2C / 0x30 | loop end, left / right | code |
| S6 | 0x34 | sample rate in Hz (informational) | code; reported ([ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss)) |
| S7 | 0x38 | s16 pitch offset in 1/64 semitones (= 768 × log2(rate / 44,100)); this is what sets the pitch | code; reported ([mpc2emu](https://github.com/lentferj/mpc2emu), [ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss)) |
| S8 | 0x3A | flags: bits 5–6 = channels (01 mono/left, 11 stereo); bit 0 + bit 4 = loop on; bit 3 = loop in release | code (channels, loop); reported ([ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss), [emu3bm](https://github.com/dagargo/emu3bm): bit 3); measured (bit 3 set in E-mu's own samples) |
| S9 | 0x5C | sample data, 16-bit PCM: little-endian on disk, **big-endian on floppy** (see Storage) | code |

Start, end and loop positions are **byte offsets from the start of the header**, so mono data starts at 0x5C [code;
measured]. Load checks (0x1217D6): the name has no NULs; loop start ≥ start + 4 bytes; loop end ≤ end − 4 bytes; the
two stereo halves are the same length [code]. For an unlooped sample, loop end = length − 1; 0 freezes the panel
[reported, [EMU3-Editor](https://github.com/Mistahbrock/EMU3-Editor)].

### `E4s1`: sequence

| ID | Item | Layout | Tag |
|---|---|---|---|
| N1 | Chunk | `E4s1`, u32 size = 2 + 16 + SMF length, u16 sequence number, name[16], then a Standard MIDI File | code (save 0xE07F0; load takes SMF length = size − 18) |
| N2 | Numbers | bank load reads sequences 0–49 | code |
| N3 | The SMF | written by 0x87476; read by 0x871FA (format 0 or 1, at most 49 tracks, the file's PPQ kept, SMPTE timing refused) | code |
| N4 | Not stored | the sequencer's loop region | code |

### `EMSt` / `EMS0`: master setup

**EOS 4.62 neither reads nor writes it.** Bank load skips it and bank save never writes it; `EMSt` appears nowhere
in the image, and `EMS0` only as "MultiSetup" in a table of object types used for names and checks [code]. The
Multisetup is an Ultra feature (EOS 4.6 and later) [documented, W11]. Layout as seen in four Ultra-saved banks, all
with 1,364-byte bodies [measured]:

| ID | Body offset | Field |
|---|---|---|
| E1 | 0 | name[16] |
| E2 | 16 | 4 bytes, `00 00 02 00` in all seen |
| E3 | 20 | **32 records of 32 bytes**, one per MIDI channel: +0..+3 equal that channel's `E4Ma` preset, volume and pan, +7 its submix (32 of 32 channels in all four banks); +0x1C = 0x7F everywhere; the rest unknown |
| E4 | 1044 | 320 bytes, unknown |

Another project's structure puts the records 2 bytes later [reported, [OpenSoundbankConverter](https://github.com/Strikelesss/OpenSoundbankConverter)].

### Exports

None of the exports has a `TOC1` or an `E4Ma` [code].

| ID | Export | File | Tag |
|---|---|---|---|
| X1 | Preset (0xE0E56) | `FORM E4B0`, one `E4P1` (or `E3P1`; index = preset number, 0 if 1000+), then one `E3S1` per distinct sample used. A preset that uses ROM content gets directory type `E4Br` and **no samples** (its FORM still says `E4B0`) | code |
| X2 | Sequence (0xE13DA) | `FORM E4B0` + one `E4s1` | code |
| X3 | Sample (0xE1230) | `FORM E4B0` + one `E3S1` | code |
| X4 | WAV / AIFF | DOS floppies only (below) | code |
| X5 | Multisetup | **no such export in 4.62** | code |

### EMU3 disk filesystem (SCSI disks, CD-ROMs)

E-mu's own filesystem, of the same family as the EIII/ESi one. 512-byte blocks; every multi-byte field
little-endian [code (format, 0x26F4E); reported ([mpc2emu](https://github.com/lentferj/mpc2emu), [emu3fs](https://github.com/dagargo/emu3fs))].

| ID | Where | Layout | Tag |
|---|---|---|---|
| D1 | Block 0 (superblock) | `EMU3`, then u32 fields: total blocks; root directory start and size; directory-content start and size; cluster table start and size; data start; cluster count. 0x28: cluster size = 2^(15 + n) bytes; 0x29 = 1; 0x2A–0x49: 32 bytes from a drive-parameter table chosen by the SCSI vendor name (0x9EAA6: generic, MINSCRIB, RODIME, CONNER, SEAGATE, CDC, SyQuest, QUME), its first word replaced by 8; 0x1FE: checksum = sum of the 255 little-endian words before it | code |
| D2 | Block 1 | u32 next free directory-content block | code |
| D3 | Cluster table | u16 per cluster, chaining each file's clusters; 0x7FFF = last, 0 = free. Entry 0 and entries past the last cluster = 0x8000 | code |
| D4 | Root directory | the folders: 32-byte entries of name[16], a byte, an id byte (0x40 or 0x80), 7 block numbers of directory content. A new disk has one folder, "Default Folder" | code; reported ([sampler_doc](https://github.com/FireNX70/sampler_doc): 0x40 = last folder, 0x80 = normal; EOS doesn't keep "last" up to date) |
| D5 | Directory content | the files: 32-byte entries of name[16], a byte, **the bank number**, start cluster, cluster count, block count, u16 bytes in the last block, type (0x81 normal, 0x80 system, 0x83 after a deleted file, 0 deleted), then 5 property bytes: `00 'E' '4' 'B' '0'` for an EOS 4 bank, `00 'E' 'x' 'B' '0'` for an EIIIX export. Unused bytes are 0x42 | code; reported ([sampler_doc](https://github.com/FireNX70/sampler_doc)) |
| D6 | Limits and special entries | 100 files per folder, 100 folders; bank numbers 0x6B/0x6D = EIIIX/EIII "Main Code" (type 0x80), 0x6E/0x6F "Backup Bank" | reported ([EMU3-Editor](https://github.com/Mistahbrock/EMU3-Editor), [sampler_doc](https://github.com/FireNX70/sampler_doc), [samplerdisc](https://github.com/bmxcode/samplerdisc)) |

**How 4.62 sizes a new hard disk** (0x26F4E), with C = the last block number [code]:
- folders = C/2048/10 + 15, rounded down to a multiple of 16 and kept within 16–112; root blocks = folders/16;
- cluster size code n starts at 1 and grows while (64 KB × 2^(n−1) / 512) × 1792 < C, so there are at most about
  1,800 clusters;
- clusters = C / blocks per cluster, one fewer if the remainder can't hold the root + 9 blocks;
- directory-content blocks = folders + (clusters − folders)/16 + 1; cluster-table blocks = clusters/256 + 1, from
  block 2; then the root, the directory content and the data, in that order.

For 1, 2 and 4 GB disks this gives exactly the geometry of disks EOS 4.7 formats (root 6+7, directory content
13+169, data from 182, 1023 clusters of 1/2/4 MB), so the two versions format alike [code; reported ([mpc2emu](https://github.com/lentferj/mpc2emu))].

A CD image is a raw EMU3 image; EOS reads no ISO 9660. CD images with 1 MB clusters failed part-way through a load
where 512 KB clusters worked, and the last-block counts must round up and never be 0 [reported, [mpc2emu](https://github.com/lentferj/mpc2emu), on an E4XT].
No authoritative maximum disk size is known for 4.62.

### EOS bank floppies

Not a filesystem: a bank goes onto floppies as a raw stream (writer 0xBFBE6; 0xC0042, 0xC01FE). **Block 0 of each
disk is a 76-byte header**; blocks 1–2879 carry the next 1,474,048 bytes of the bank file, so one bank spans as many
disks as it needs ("Insert Disk n of m") [code]. The sample data is big-endian (see Storage).

| ID | Offset | Field (big-endian) | Read on load | Tag |
|---|---|---|---|---|
| H1 | 0x00 | "Emulator 4 Fdisk" | **checked** (first disk only) | code |
| H2 | 0x10 | bank name[16] | shown, not checked | code |
| H3 | 0x20 | destination bank number, from the drive context (0x126A32) | never | code |
| H4 | 0x24 | version = 1 | **checked** (first disk only) | code |
| H5 | 0x28 | disk number, from 1 | **checked**: 1 on the first disk, the expected number on later ones | code |
| H6 | 0x2C | disk count = (2880 + blocks − 2) / 2879 | only for the "Insert Disk n of m" prompt | code |
| H7 | 0x30 | size of the bank file in bytes | bounds the read | code |
| H8 | 0x34 | type: `E4B0` (or `E4Br`) | returned to bank queries | code; reported ([E-mu-systems-Floppy-Image-Tool](https://github.com/covert-skunkworks/E-mu-systems-Floppy-Image-Tool)) |
| H9 | 0x38–0x4B | 0, blocks (= size/512 rounded up), 0, 0, blocks again | never | code |

The rest of the header sector holds stale buffer bytes; the reader copies only the 76 bytes. A wrong first disk
prompts once, then fails; a wrong later disk re-prompts until it is right or EXIT is pressed [code].

**Track format** (FORMAT at 0xBF4D0; transfers at 0xBEFE2) [code]:

| ID | Item | Value |
|---|---|---|
| K1 | Geometry | 80 cylinders × 2 heads × 18 sectors of 512 bytes (N = 2), sectors numbered 1–18, no interleave or skew; 500 kbit/s MFM |
| K2 | Format gap | **0x54** (a PC's 1.44 MB format uses 0x6C; 0x54 is the PC's 1.2 MB 5.25" value) |
| K3 | Fill byte | **0x55** |
| K4 | Read/write | gap 0x1B (as a PC), DTL 0xFF, up to 3 tries; a transfer counts as good only when every byte moved |
| K5 | Media table (0xBE77A) | type 2 = 18 sectors (the default); types 0/1/3 = 9/10/20 sectors, 1 and 3 tried only by the Ensoniq importer (0x1D4BE) |
| K6 | Controller setup | SPECIFY `03 88 11` (no DMA); CONFIGURE `13 00 58 00` |

A newly formatted EOS floppy holds nothing but 0x55, with no header, and browses as "Empty Bank". A bank save offers
to format only when writing the header fails with a CRC or missing-mark error (0xBE84A → 0xC04EA). EOS never formats
a DOS floppy [code]. The non-PC format gap is why a Gotek with stock firmware reads EOS floppy images slowly; the HxC
firmware has an "E-mu ESI/EOS" interface mode for them [reported, [HxC](https://hxc2001.com/)]. PC-formatted floppies work for OS updates and
DOS imports.

### DOS floppies

| ID | Item | Value | Tag |
|---|---|---|---|
| O1 | Recognised by | byte 0 of sector 0 = 0xE9 or 0xEB (0xBD592); an ERTFS-based FAT driver on the same sector routine | code |
| O2 | Extensions (0xBDB7C) | `MID`, `E4B`, `E4R`, `E3X`, `WAV`, `AIF` | code |
| O3 | Banks, EIIIX exports | save to any drive, a DOS floppy included. **Sample data big-endian**, as on EOS floppies, so a disk-saved `.E4B` copied onto a DOS floppy loads byte-swapped | code; inferred |
| O4 | WAV, AIFF export | **to a DOS floppy only** | code |
| O5 | Names | 8.3, upper case; a clash becomes `~!`…`~~`; one disk only (no spanning) | code |
| O6 | `.MID` | a Standard MIDI File, merged into the first empty sequence | documented (W2) |

FAT hard disks (`T.BBB-NAME.EXT` names, folders F000–F999) are EOS 4.7, Ultra only [documented, W13].

## Open questions

| ID | Question |
|---|---|
| Q1 | What preset header bytes +0x1A..+0x31 mean (4.62 carries them but never reads them; the 0x78 at +0x1A may be a tempo) |
| Q2 | What zone bytes +16..+21 are for (no reader in 4.62) |
| Q3 | The master-setup record bytes other than preset, volume, pan, submix and +0x1C, and its 320-byte tail |
| Q4 | Resident Flash's record layout |
| Q5 | The floppy byte order, the track format and the bank-floppy header are read from the code only; no floppy written to this layout has been loaded on a unit |
| Q6 | The largest SCSI disk 4.62 accepts |


# E-mu E6400: menu map

Every screen, soft-key row and dialog we know of on the E-mu E6400 Classic, for **EOS 4.62**, the last Classic OS. The
first two levels (about 100 screens) were walked on a unit by remote key presses on 17 Dec 2026; that unit ran the
patched build [EOS 4.63](eos-4.63.md). Its menus show no difference: the labels seen agree with 4.62's own menu table
wherever that has them, and only the version number and the free preset memory differ. Rows dated 11, 12 or 16 Dec are
from the same unit on 4.62 itself. Deeper pages are from E-mu's EOS 4.0 manual and its 4.01 and 4.6 addenda (tag
`documented`) and from 4.62's menu table (tag `code`); **those have not been pressed**. The Ultra models have more:
effects pages, Beat Munger, MIDI triggers.

The format is explained in [the template](../TEMPLATE/menu-map.md); `python3 menumap.py route e6400 STATE` prints a
route with the bytes to send. Sources: [sources.md](sources.md).

## Panel

Codes are decimal, for the press message in N3 of [Remote navigation](#remote-navigation). Every key there can be
pressed by SysEx; nothing in stock EOS stops a remote key from doing what the real one does, erasing included.

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Preset Manage, Sample Manage, Preset Edit, Sample Edit, Master, Disk | the six modules. The key lights; the same key again leaves | codes 88, 89, 90, 91, 92, 93 | measured 17 Dec 2026 (leaving: Master only); documented |
| C2 | F1–F6 | the soft keys: what the bottom line of the screen says. They **change when a ▲ key is pressed**. On a settings page with no labels they jump to its fields | codes 98, 100, 102, 104, 106, 108 | measured 17 Dec 2026; documented (the fields) |
| C3 | Exit | back one level, or out of a dialog without acting. On the main screen it does nothing | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026; documented |
| C4 | Enter | in the disk browser one level down; confirms a typed number; held while turning the wheel: fine steps on waveform pages | `F0 18 7F 00 00 40 6D 00 01 F7 F0 18 7F 00 00 40 6D 00 00 F7` | documented |
| C5 | Previous Page, Next Page | the pages of a group; their LEDs show whether there is one. On the single-preset screen ten presets back or on | codes 105, 107 | documented |
| C6 | cursor keys | from field to field. In a name: up adds a space, down deletes one. On waveform pages left and right find the next zero crossing | codes 110 up, 111 left, 112 right, 113 down | measured 11 Dec 2026; documented |
| C7 | data wheel | the field's value, or the preset or sample shown | one step up `F0 18 7F 00 00 41 00 00 01 00 F7`, one down `F0 18 7F 00 00 41 00 00 7F 01 F7` | documented; code (remote) |
| C8 | DEC/No, INC/Yes | the same, one step; values stop at their ends | codes 114, 115 | measured 11 Dec 2026; documented |
| C9 | keypad 0–9 | a number for the field, or letters in a name. A preset number needs three digits or Enter | codes 126, 116–124 | measured 17 Dec 2026 (1, 3, 5 and 8); documented |
| C10 | +/− (Lock) | on the preset screen: fixes the first digits, so that two or one are enough | code 125 | documented |
| C11 | decimal point (Set/Shift) | held: the second function of the Assignable Keys, of Save, of some keypad keys; picks a voice with a played key in Preset Edit | code 127 | documented |
| C12 | Assignable Keys 1–3 | each opens one screen of your choice, another with the decimal point held. **Held alone for 2 s: takes the screen showing.** From the factory, with the point: Sequencer, Effects, SoundSprint | codes 95, 96, 99 | documented |
| C13 | Audition | plays the Audition Key with the preset, or the raw sample on a sample screen | code 101 | documented |
| C14 | Volume | analogue outputs | none | documented |
| C15 | floppy drive | banks, MIDI, WAVE and AIFF files, OS updates | none | documented |

### How the soft keys work

The bottom line holds six labels, F1 to F6. In the labels below, `–` is a blank key and `·` only separates.

- **▲ changes the row and nothing else.** The page above stays the same. Exit brings the old row back.
- **… opens a dialog**, as a rule. Three exceptions: Dump… in Preset Manage acts at once, with no dialog [measured 17 Dec 2026], and
  New… for a voice and NewSZ… for a zone add one at once [documented].
- **No dots**: a page, or an action at once. Nothing on the screen says which.
- **Dialogs** have Cancel on F1 and OK, Save, Load or Dump on F6; questions with three answers have Yes on F6, No on F5 and
  Cancel on F1 [documented; code]. Exit is Cancel [measured 17 Dec 2026].
- **The EOS 4.0 manual's text gives wrong F numbers in places** (its pictures of the screens agree with the code), so read the
  label on the screen before you press [documented; code].
- **The main mixer shows no row** until F6, the left arrow, is pressed. F2 did nothing before that
  [measured 17 Dec 2026].

In 4.62's menu table (0x46032, 219 records of 18 bytes) the items of a row stand in the order of the screen, F1 first.
But a row can start anywhere in the table's counting by sixes: in Master, Preset Manage, Sample Manage, Sample Edit
and the two sequencer screens Utils▲ falls on the fourth to sixth place, yet it is F1 on the screen [code; measured 17
Dec 2026, but for Sequence Manage]. So count from the module's first item, not in sixes. The main screen's rows,
SZone▲ and the Disk rows aren't in the table at all [code].

## Overview

```mermaid
stateDiagram-v2
    off --> main_multi: power on
    off --> power_update: OS floppy in the drive
    main_multi --> main_row: F6 arrow
    main_row --> main_mode: F6 Mode
    main_mode --> main_single: F1 Whole
    main_mode --> main_arp: F5 Arp
    main_row --> bank_load: F4 Load
    main_row --> bank_save: F5 Save
    main_multi --> master: Master
    main_multi --> preset_manage: Preset Manage
    main_multi --> sample_manage: Sample Manage
    main_multi --> preset_edit: Preset Edit
    main_multi --> sample_edit: Sample Edit
    main_multi --> disk: Disk
    master --> setup: F3 Setup
    master --> midi: F6 MIDI
    master --> flash: F2 Bank then F6 Flash
    master --> tests: F1 Utils then F5 Tests
    tests --> running_test: a test key
    master --> seq: F5 Seq
    seq --> main_multi: Exit
    seq --> seq_setup: F3 Setup
    sample_manage --> sampling: F3 New
    preset_edit --> voice_edit: F6 EditVce
    sample_edit --> sample_tool: a tool key
    disk --> bank_load: F4 Load
    disk --> bank_save: F5 Save
```

Exit leads back from each module to the main screen, and pressing the module's key again does too. `main.single` takes
the place of `main.multi` in Omni and Poly mode.

## States

`main.multi` is the main screen of a unit in Multi mode, as walked. In the paths, `F1 Utils▲` means press F1, which
then reads Utils▲. A path that begins with Sample Edit needs one Exit more if the notice comes up. `Next Page to
page`: press it until the page shows.

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `main.multi` | the mixer: channels 1–16 with submix, pan and volume; bottom line: the channel's preset (`Disabled` if none), `V:`, `P:`, `M:` and a left arrow in the F6 box | (home) | preset, volume, pan and submix of the channel | measured 17 Dec 2026; documented |
| S2 | `main.row` | the mixer with `Seq · SetBCh · View · Load… · Save… · Mode▲` instead of the bottom line | F6 arrow | – | measured 17 Dec 2026 |
| S3 | `main.mode` | `Whole · Layer · Split · – · Arp · Multi`; F4 blank | F6 arrow, F6 Mode▲ | how the keyboard and MIDI channels are used | measured 17 Dec 2026 |
| S4 | `main.mode-split` | the same row with SetSplit on F4 | F6 arrow, F6 Mode▲, F3 Split, F6 Mode▲ | as `main.mode` | documented; inferred (that it shows only in Split mode) |
| S5 | `main.single` | one preset, number and name large, its neighbours in the top corners. F4 Load, F5 Save, F6 Mode; Sprint on F2 or F3 (the manual gives both) | F6 arrow, F6 Mode▲, F1 Whole | the preset. This is the main screen in Omni and Poly mode, after power-on too | documented |
| S6 | `main.layer` | two presets, the one being edited in bold | F6 arrow, F6 Mode▲, F2 Layer | both presets and their transposition (left and right cursor) | documented |
| S7 | `main.split` | two presets, upper above lower, the one being edited in bold | F6 arrow, F6 Mode▲, F3 Split | as Layer | documented |
| S8 | `main.split-key` | a request to play a key | F6 arrow, F6 Mode▲, F3 Split, F6 Mode▲, F4 SetSplit | the lowest key of the upper preset | documented; inferred (the second F6) |
| S9 | `main.arp` | the arpeggiator's soft keys: off, octaves, direction, division, tempo, go back; in Multi mode a window with the same functions | F6 arrow, F6 Mode▲, F5 Arp | octaves 0–3, direction, note division; triplets in Multi mode only | documented |
| S10 | `main.arp-tempo` | the tempo, with Done, tap, resync and OK | F6 arrow, F6 Mode▲, F5 Arp, F5 Tempo… | tempo, Key Sync or Free Run. The clock is the sequencer's | documented |
| S11 | `mix-list.main` | `Multimode`, the mixer as a list of channels; `Seq · SetBCh · View · Load… · Save… · Mode▲` always shows | F6 arrow, F3 View | preset, volume, pan, submix; the wheels and controllers further right | measured 17 Dec 2026; documented |
| S12 | `mix-list.second` | controllers A–L of each channel. On the RFX models, by the code, the effects mixer | F6 arrow, F3 View, Next Page | – | measured 17 Dec 2026; code; inferred (the RFX models) |
| S13 | `mix-list.third` | by the code, on the RFX models only: controllers A–L of each channel | F6 arrow, F3 View, Next Page x2 | – | code (the page exists); inferred (the content) |
| S14 | `bank-load.choose` | `Drive`, `Folder`, `Bank`; `Cancel · – · – · Merge · – · Load` | Disk, F2 Browse, F1 Drives, F4 Load… | what to load | measured 17 Dec 2026 |
| S15 | `bank-load.confirm` | `Destroys current RAM bank… continue?` `Cancel`, `OK` | Disk, F2 Browse, F1 Drives, F4 Load…, F6 Load | – | measured 17 Dec 2026 |
| S234 | `bank-load.browser-confirm` | `Destroys current RAM bank… continue?` `Cancel · – · – · Merge · – · Load` | Disk, F2 Browse, F3 Banks, F4 Load… | – | documented; code |
| S16 | `bank-save.choose` | drive, folder and bank; starts on the bank last loaded | Disk, F2 Browse, F1 Drives, F5 Save… | where to save | documented |
| S17 | `bank-save.formats` | as `bank-save.choose` with a choice of sample formats | Disk, F2 Browse, F1 Drives, .+F5 Save… | EIIIx, WAVE or AIFF: samples only, no presets | documented |
| S18 | `master.memory` | `Memory`: total and used of Resident, Preset and Sample; `Utils▲ · Bank▲ · Setup▲ · FX▲ · Seq · MIDI▲`. F4 is grey without an effects card | Master | – | measured 17 Dec 2026; documented |
| S19 | `master.utils` | `AsnKy… · ChVol… · Tones… · Recal… · Tests▲ · About…` | Master, F1 Utils▲ | – | measured 17 Dec 2026; documented |
| S20 | `master.assignable-keys` | `Assignable Keys`: `Key#1`–`3`, `SKey#1`–`3`; `Cancel`, `Save` | Master, F1 Utils▲, F1 AsnKy… | the screen each Assignable Key opens, alone and with the decimal point held | measured 17 Dec 2026; documented |
| S21 | `master.channel-volume` | `Channel Volume`: a bar for every voice channel; no soft keys | Master, F1 Utils▲, F2 ChVol… | – | measured 17 Dec 2026; documented |
| S22 | `master.tones` | `Reference Tones`; `Cancel`, `Save`. **The tone sounds all the time this is open** | Master, F1 Utils▲, F3 Tones… | Frequency, Gain, Waveform, Submix. The volume knob has no effect on it | measured 17 Dec 2026; documented |
| S23 | `master.recalibrate` | requests to move the volume control, then the wheel; `Cancel`, `OK` | Master, F1 Utils▲, F4 Recal… | the limits of the two controls; needs hands | documented |
| S24 | `master.about` | `Emulator Operating System`, `SW version:`; `Cancel · – · – · Config · Sounds · Credits` | Master, F1 Utils▲, F6 About… | – | measured 17 Dec 2026; documented |
| S25 | `master.about-config` | the hardware fitted: voice channels, memory, options | Master, F1 Utils▲, F6 About…, F4 Config | – | measured 11 Dec 2026; documented |
| S26 | `master.about-sounds` | how to order sounds | Master, F1 Utils▲, F6 About…, F5 Sounds | – | documented |
| S27 | `master.about-credits` | names | Master, F1 Utils▲, F6 About…, F6 Credits | – | documented |
| S28 | `master.bank` | `Erase… · Name… · Auto… · – · – · Flash▲` | Master, F2 Bank▲ | – | measured 17 Dec 2026 |
| S29 | `master.bank-erase` | a question: erase all presets and samples | Master, F2 Bank▲, F1 Erase… | – | documented |
| S30 | `master.bank-name` | `Enter bank name:`; `Cancel`, `OK` | Master, F2 Bank▲, F2 Name… | the RAM bank's name | measured 17 Dec 2026; documented |
| S31 | `master.bank-auto` | `Bank Auto-Load`; `Cancel`, `Save` | Master, F2 Bank▲, F3 Auto… | Drive, Folder and Bank to load at power-on, or off | measured 17 Dec 2026; documented |
| S32 | `flash.menu` | `Erase… · Compact · RAM->F · F->RAM` | Master, F2 Bank▲, F6 Flash▲ | – | code; documented |
| S33 | `flash.erase` | a question; `Cancel`, `OK` | Master, F2 Bank▲, F6 Flash▲, F1 Erase… | – | documented |
| S34 | `flash.compact` | a question; `Cancel`, `OK` | Master, F2 Bank▲, F6 Flash▲, F2 Compact | – | documented |
| S35 | `flash.ram-to-flash` | a warning; `Cancel`, `OK` | Master, F2 Bank▲, F6 Flash▲, F3 RAM->F | – | documented |
| S36 | `flash.flash-to-ram` | a warning; `Cancel`, `OK` | Master, F2 Bank▲, F6 Flash▲, F4 F->RAM | – | documented |
| S37 | `master.setup` | `Tune · Output · Misc · SCSI · Import · Memory` | Master, F3 Setup▲ | – | measured 17 Dec 2026 |
| S38 | `setup.tuning` | `Tuning` | Master, F3 Setup▲, F1 Tune | Tuning Offset, Transposition, Audition Key, Synth Attack | measured 17 Dec 2026; documented |
| S39 | `setup.output` | `Output` | Master, F3 Setup▲, F2 Output | Headroom, Output Boost, Output Format, Output clock. AES Boost and a second format are grey without the hardware | measured 17 Dec 2026; documented |
| S40 | `setup.misc` | `Miscellaneous` | Master, F3 Setup▲, F3 Misc | Contrast, Wrap field selection, Screen Saver, Zero X threshold, Undo/Redo enabled; Enable Sound ROM (grey) | measured 17 Dec 2026; documented |
| S41 | `setup.scsi` | `SCSI / Disk` | Master, F3 Setup▲, F4 SCSI | SCSI ID, SCSI termination, Avoid Host on ID, Drive Saver, Disk Button goes to (Last or Sprint) | measured 17 Dec 2026; documented |
| S42 | `setup.import` | `Import Options` | Master, F3 Setup▲, F5 Import | Combine L/R into stereo, Akai/Ensoniq conversion, Adjust Akai/Ensoniq fractional loops, Foreign sampler SCSI ID | measured 17 Dec 2026; documented |
| S43 | `setup.memory` | `Memory Configuration`, the only one of the six with `Cancel` and `Save` | Master, F3 Setup▲, F6 Memory | Preset Memory, Sequence Memory | measured 17 Dec 2026; documented |
| S44 | `master.midi` | `Mode · Cntrls1 · Cntrls2 · Prefs1 · Prefs2` | Master, F6 MIDI▲ | – | measured 17 Dec 2026 |
| S45 | `midi.mode` | `MIDI Mode` | Master, F6 MIDI▲, F1 Mode | Basic Channel, MIDI mode (Omni, Poly, Multi), MIDI Device ID | measured 17 Dec 2026; documented |
| S46 | `midi.controllers1` | `MIDI Controllers 1` | Master, F6 MIDI▲, F2 Cntrls1 | the controller for Pitch, Mod, Pressure, Pedal and Switch 1–3 | measured 17 Dec 2026; documented |
| S47 | `midi.controllers2` | `MIDI Controllers 2` | Master, F6 MIDI▲, F3 Cntrls2 | the controllers for MidiA–MidiL | measured 17 Dec 2026; documented |
| S48 | `midi.preferences1` | `MIDI Preferences` | Master, F6 MIDI▲, F4 Prefs1 | Velocity Curve, Ctrl#7 Sensitivity, Ctrl#7 Curve, Global pedal override | measured 17 Dec 2026; documented |
| S49 | `midi.preferences2` | `MIDI Preferences 2` | Master, F6 MIDI▲, F5 Prefs2 | Rcv Program Change, Send Program Change, Magic load preset | measured 17 Dec 2026; documented |
| S50 | `master.fx` | `FxA · FxB · Setup`; **effects card only** | Master, F4 FX▲ | – | code; documented |
| S51 | `fx.a` | master effect A | Master, F4 FX▲, F1 FxA | type, decay, damping, amounts per output | documented; code |
| S52 | `fx.b` | master effect B | Master, F4 FX▲, F2 FxB | type and its settings | documented; code |
| S53 | `fx.setup` | effects setup | Master, F4 FX▲, F3 Setup | effects on or bypassed; what controls them in Multi mode | documented; code |
| S54 | `tests.password` | `Diagnostics password:`; `Cancel`, `OK` | Master, F1 Utils▲, F5 Tests▲ | – | measured 17 Dec 2026; documented |
| S55 | `tests.password-typed` | the same with `1 3 5 8` | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8 | – | measured 17 Dec 2026; documented |
| S56 | `tests.menu` | `More▲ · Panel · RAM · Jacks · Auto · Serial` | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK | – | measured 17 Dec 2026 |
| S57 | `tests.more` | `HD▲ · Flop▲ · – · FX RAM · S.Simm · InitEE…` | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F1 More▲ | – | measured 17 Dec 2026 |
| S58 | `tests.hard-disk` | `HDsel · HDread · HDwrite · HDmedia · HDres · HDcsum` | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F1 More▲, F1 HD▲ | – | code |
| S59 | `tests.floppy` | `Read · Write` | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F1 More▲, F2 Flop▲ | – | measured 17 Dec 2026 |
| S60 | `tests.floppy-read` | `VERIFY FLOPPY`, `Insert Test Floppy`; `Cancel`, `OK` | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F1 More▲, F2 Flop▲, F1 Read | – | measured 17 Dec 2026 |
| S61 | `tests.init-eeprom` | a question: initialise the EEPROM | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F1 More▲, F6 InitEE… | – | documented |
| S62 | `running-test.panel` | all pixels, the backlight, then the name of each button and the value of each control | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F2 Panel | –; it leaves the contrast at zero | documented |
| S238 | `tests.ram-question` | a warning that the RAM bank will be lost; `Cancel`, `OK` | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F3 RAM | – | documented; code |
| S239 | `tests.auto-question` | a warning; `Cancel`, `OK` | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F5 Auto | – | documented; code |
| S240 | `tests.hd-write-question` | a warning; `Cancel`, `OK` | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F1 More▲, F1 HD▲, F3 HDwrite | – | documented; code |
| S241 | `tests.hd-write-question-2` | a second warning; `Cancel`, `OK` | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F1 More▲, F1 HD▲, F3 HDwrite, F6 OK | – | code |
| S63 | `running-test.ram` | `cRAM` passes, then `gRAM` passes | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F3 RAM, F6 OK | – | documented |
| S64 | `running-test.jacks` | a letter for each Sub jack, capital with a plug in | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F4 Jacks | – | documented |
| S65 | `running-test.auto` | a cycle of CPU RAM, sound RAM, SCSI disk and floppy | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F5 Auto, F6 OK | – | documented |
| S66 | `running-test.serial` | MIDI OUT to MIDI IN loop, with an RS-232 part that has no connector | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F6 Serial | – | measured 17 Dec 2026; documented |
| S67 | `running-test.floppy-read` | pass, hard and soft error counts; pass after pass | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F1 More▲, F2 Flop▲, F1 Read, F6 OK | – | measured 17 Dec 2026; documented |
| S237 | `tests.floppy-write` | `Insert Test Floppy`; `Cancel`, `OK` | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F1 More▲, F2 Flop▲, F2 Write | – | code |
| S68 | `running-test.floppy-write` | the same, writing | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F1 More▲, F2 Flop▲, F2 Write, F6 OK | – | documented; code |
| S69 | `running-test.fx-ram` | a test of the effects memory | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F1 More▲, F4 FX RAM | – | documented |
| S70 | `running-test.sound-simm` | flash sound SIMM: duplicate, compare, two checksums | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F1 More▲, F5 S.Simm | – | documented |
| S71 | `running-test.hd-select` | choice of the drive to test | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F1 More▲, F1 HD▲, F1 HDsel | the drive | documented |
| S72 | `running-test.hd-read` | reads the whole disk over and over | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F1 More▲, F1 HD▲, F2 HDread | – | documented |
| S73 | `running-test.hd-write` | writes, reads back and compares the whole disk | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F1 More▲, F1 HD▲, F3 HDwrite, F6 OK, F6 OK | – | documented |
| S74 | `running-test.hd-media` | the disk's defect list | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F1 More▲, F1 HD▲, F4 HDmedia | – | documented |
| S75 | `running-test.hd-result` | the last operation's sense key, sense code and sector | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F1 More▲, F1 HD▲, F5 HDres | – | documented |
| S76 | `running-test.hd-checksum` | a checksum of the disk, against a stored one | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F1 More▲, F1 HD▲, F6 HDcsum | – | documented |
| S77 | `preset-manage.main` | `Preset Manage`: preset, size; `Utils▲ · Name… · New… · Copy… · Export… · Info…` | Preset Manage | the current preset | measured 17 Dec 2026; documented |
| S78 | `preset-manage.utils` | `Erase… · Dump…` | Preset Manage, F1 Utils▲ | – | measured 17 Dec 2026 |
| S79 | `preset-manage.erase` | a question; `Cancel`, `OK` | Preset Manage, F1 Utils▲, F1 Erase… | – | documented |
| S236 | `preset-manage.erase-samples` | `Erase samples also?`; `Cancel · – · – · – · No · Yes` | Preset Manage, F1 Utils▲, F1 Erase…, F6 OK | – | code |
| S80 | `preset-manage.name` | `Enter preset name:`; `Cancel`, `OK` | Preset Manage, F2 Name… | the name | measured 17 Dec 2026; documented |
| S81 | `preset-manage.new` | `Select destination preset…`; `Cancel`, `OK` | Preset Manage, F3 New… | the number | measured 17 Dec 2026; documented |
| S82 | `preset-manage.copy` | `Select destination preset…`; `Cancel`, `OK`: **the same text as New…** | Preset Manage, F4 Copy… | the number | measured 17 Dec 2026; documented |
| S83 | `preset-manage.export` | `Drive`, `Folder`, `Bank`; `Cancel`, `OK` | Preset Manage, F5 Export… | where to | measured 17 Dec 2026; documented |
| S84 | `preset-manage.info` | type, size, samples, links; `OK` | Preset Manage, F6 Info… | – | measured 17 Dec 2026; documented |
| S85 | `sample-manage.main` | `Sample Manage`: sample, length, side, rate; `Utils▲ · Name… · New · Place · Export… · Info…` | Sample Manage | the current sample | measured 17 Dec 2026; documented |
| S86 | `sample-manage.utils` | `Erase… · Copy… · Dump… · Defrag…` | Sample Manage, F1 Utils▲ | – | measured 17 Dec 2026 |
| S87 | `sample-manage.erase` | a question; `Cancel`, `OK` | Sample Manage, F1 Utils▲, F1 Erase… | – | documented |
| S88 | `sample-manage.erase-defrag` | `De-fragment after erase?`; `Cancel · – · – · – · No · Yes` | Sample Manage, F1 Utils▲, F1 Erase…, F6 OK | – | documented; code |
| S89 | `sample-manage.copy` | `Select destination sample…`; `Cancel`, `OK` | Sample Manage, F1 Utils▲, F2 Copy… | the number | measured 17 Dec 2026; documented |
| S90 | `sample-manage.dump` | `MIDI Sample Dump`; `Cancel`, `Dump` | Sample Manage, F1 Utils▲, F3 Dump… | Direction (Receive, Transmit), Side, Sample | measured 17 Dec 2026; documented |
| S243 | `sample-manage.waiting` | `Waiting to receive…`, with Abort | Sample Manage, F1 Utils▲, F3 Dump…, F6 Dump | – | code |
| S91 | `sample-manage.defrag` | `De-fragment sample memory?` `Cancel`, `OK` | Sample Manage, F1 Utils▲, F4 Defrag… | – | measured 17 Dec 2026; documented |
| S92 | `sample-manage.name` | `Enter sample name:`; `Cancel`, `OK` | Sample Manage, F2 Name… | the name | measured 17 Dec 2026; documented |
| S93 | `sample-manage.place` | group, original, low and high key; `Place` on F6. The PAGE keys lead on to Create New Sample and Export | Sample Manage, F4 Place | where the sample goes in the preset | documented |
| S94 | `sample-manage.export` | `Drive`, `Folder`, `Bank`; `Cancel · as EIIIx · as EIV · as WAVE · as AIFF · OK` | Sample Manage, F5 Export… | where to and which format (WAVE and AIFF: floppy only) | measured 17 Dec 2026; documented |
| S95 | `sample-manage.info` | length, rate, loop, size; `OK` | Sample Manage, F6 Info… | – | measured 17 Dec 2026; documented |
| S96 | `sampling.create` | `Create Sample` with two live input meters; F4 Key, F5 Arm, F6 Force | Sample Manage, F3 New | Thresh, Input, Monitor, ADC Gain, Source, Length, Trig Key and channel; Dither | measured 11 Dec 2026; documented (Dither) |
| S97 | `sampling.key-armed` | `Armed on MIDI…` with the channel and note | Sample Manage, F3 New, F4 Key | – | measured 12 Dec 2026 |
| S98 | `sampling.armed` | armed, waiting for a sound | Sample Manage, F3 New, F5 Arm | – | measured 11 Dec 2026 |
| S99 | `sampling.recording` | recording until Length runs out | Sample Manage, F3 New, F6 Force | – | measured 11 Dec 2026 |
| S100 | `sampling.take` | the take: F1 Dispose, F4 Keep, F6 Place | Sample Manage, F3 New, F6 Force, Length runs out | Truncate, Normalize, Loop, Orig (key), Target (preset), group and range | measured 11 Dec 2026; documented (group, range) |
| S101 | `preset-edit.global.parms` | the preset's globals; F6 is Edit All | Preset Edit, F3 Global | Transpose, Volume, initial controllers A–D | documented |
| S102 | `preset-edit.global.effect-a` | preset effect A | Preset Edit, F3 Global, Next Page | type and amounts | documented; code |
| S103 | `preset-edit.global.effect-b` | preset effect B | Preset Edit, F3 Global, Next Page x2 | type and amounts | documented; code |
| S104 | `preset-edit.links.main` | list of links | Preset Edit, F4 Links | linked preset or MIDI channel, volume, pan, transposition, fine tuning | documented; code |
| S105 | `preset-edit.links.key` | key ranges of the links | Preset Edit, F4 Links, Next Page | low, high, fades | documented; code |
| S106 | `preset-edit.links.velocity` | velocity ranges of the links | Preset Edit, F4 Links, Next Page x2 | low, high, fades | documented; code |
| S107 | `preset-edit.links.midi-filters` | which controllers each link ignores | Preset Edit, F4 Links, Next Page x3 | an X per controller | documented; code |
| S108 | `preset-edit.voices.main` | `Voices-Main`: voices and samples; `Utils▲ · SZone▲ · Global · Links · Voices · EditVce` | Preset Edit, F5 Voices | sample, group, volume, pan, coarse and fine tuning, transposition, original key | measured 17 Dec 2026; documented |
| S109 | `preset-edit.voices.key` | key ranges of the voices | Preset Edit, F5 Voices, Next Page | low, high, fades | measured 17 Dec 2026; documented |
| S110 | `preset-edit.voices.velocity` | velocity ranges | Preset Edit, F5 Voices, Next Page x2 | low, high, fades | measured 17 Dec 2026; documented |
| S111 | `preset-edit.voices.realtime` | ranges for a realtime controller | Preset Edit, F5 Voices, Next Page x3 | low, high, fades | measured 17 Dec 2026; documented |
| S112 | `preset-rows.voice-utils` | `New… · Replace · Delete… · Copy… · Split… · SoloVce` | Preset Edit, F5 Voices, F1 Utils▲ | – | measured 17 Dec 2026 |
| S113 | `preset-rows.sample-zones` | `NewSZ… · GetMS… · Delete… · Copy… · Combine… · Expand…`, greyed where they don't apply, Copy… always so far | Preset Edit, F5 Voices, F2 SZone▲ | – | measured 17 Dec 2026; documented |
| S114 | `preset-rows.link-utils` | New…, Delete, Copy, Subsume | Preset Edit, F4 Links, F1 Utils▲ | – | documented |
| S115 | `preset-dialog.delete-voice` | a question | Preset Edit, F5 Voices, F1 Utils▲, F3 Delete… | – | documented |
| S116 | `preset-dialog.copy-voice` | `Copy Voice`; `Cancel`, `OK` | Preset Edit, F5 Voices, F1 Utils▲, F4 Copy… | Source Preset, Source Voice, Dest Preset | measured 17 Dec 2026; documented |
| S117 | `preset-dialog.split-voice` | `Split Voice`; `Cancel`, `OK` | Preset Edit, F5 Voices, F1 Utils▲, F5 Split… | Split key | measured 17 Dec 2026; documented |
| S118 | `preset-dialog.get-multisample` | source preset and multisample | Preset Edit, F5 Voices, F2 SZone▲, F2 GetMS… | where the samples come from | documented |
| S119 | `preset-dialog.delete-zone` | a question | Preset Edit, F5 Voices, F2 SZone▲, F3 Delete | – | documented |
| S120 | `preset-dialog.combine` | the group, then a warning | Preset Edit, F5 Voices, F2 SZone▲, F5 Combine | the group | documented |
| S121 | `preset-dialog.expand` | the group | Preset Edit, F5 Voices, F2 SZone▲, F6 Expand… | the group | documented |
| S122 | `preset-dialog.delete-link` | a question | Preset Edit, F4 Links, F1 Utils▲, F3 Delete | – | documented; inferred (the F key) |
| S123 | `preset-dialog.copy-link` | source and destination | Preset Edit, F4 Links, F1 Utils▲, F4 Copy | presets and link | documented |
| S124 | `voice-edit.tuning.parameters` | voice tuning | Preset Edit, F5 Voices, F6 EditVce, F2 Tuning | transposition, coarse and fine tuning, non-transpose | documented; code |
| S125 | `voice-edit.tuning.modifiers` | voice modifiers | Preset Edit, F5 Voices, F6 EditVce, F2 Tuning, Next Page to page | chorus, delay, start offset | documented; code |
| S126 | `voice-edit.tuning.setup` | voice setup | Preset Edit, F5 Voices, F6 EditVce, F2 Tuning, Next Page to page | glide, solo mode, assign group, latch | documented; code |
| S127 | `voice-edit.amp.amplifier` | `Amplifier`, the voices selected at the top right; `Utils▲ · Tuning · Amp/Filt · Lfo/Aux · Cords` | Preset Edit, F5 Voices, F6 EditVce, F3 Amp/Filt | Volume, Pan, Amp Env Depth, Submix | measured 17 Dec 2026; documented |
| S128 | `voice-edit.amp.envelope` | amplitude envelope | Preset Edit, F5 Voices, F6 EditVce, F3 Amp/Filt, Next Page to page | six stages | documented; code |
| S129 | `voice-edit.amp.filter` | filter | Preset Edit, F5 Voices, F6 EditVce, F3 Amp/Filt, Next Page to page | type, frequency or morph, resonance | documented; code |
| S130 | `voice-edit.amp.filter-envelope` | filter envelope | Preset Edit, F5 Voices, F6 EditVce, F3 Amp/Filt, Next Page to page | six stages | documented; code |
| S131 | `voice-edit.lfo.lfo1` | LFO 1 | Preset Edit, F5 Voices, F6 EditVce, F4 Lfo/Aux | shape, rate, delay, variation, sync | documented; code |
| S132 | `voice-edit.lfo.lfo2` | LFO 2 and the two lag processors | Preset Edit, F5 Voices, F6 EditVce, F4 Lfo/Aux, Next Page to page | the same; two lag times | documented; code |
| S133 | `voice-edit.lfo.aux-envelope` | auxiliary envelope | Preset Edit, F5 Voices, F6 EditVce, F4 Lfo/Aux, Next Page to page | six stages | documented; code |
| S134 | `voice-edit.cords.00-05` | patch cords 00–05 | Preset Edit, F5 Voices, F6 EditVce, F5 Cords | source, destination, amount of each | documented; code |
| S135 | `voice-edit.cords.06-11` | patch cords 06–11 | Preset Edit, F5 Voices, F6 EditVce, F5 Cords, Next Page to page | source, destination, amount of each | documented; code |
| S136 | `voice-edit.cords.12-17` | patch cords 12–17 | Preset Edit, F5 Voices, F6 EditVce, F5 Cords, Next Page to page | source, destination, amount of each | documented; code |
| S137 | `voice-edit.cords.18-23` | patch cords 18–23 | Preset Edit, F5 Voices, F6 EditVce, F5 Cords, Next Page to page | source, destination, amount of each | documented; code |
| S138 | `voice-dialog.utils` | `VSelect · Copy… · Delete · *Auto* · *Set* · SoloVce`; F4 also reads `*Manual*`, F6 `SoloOff` | Preset Edit, F5 Voices, F6 EditVce, F1 Utils▲ | – | documented; code |
| S139 | `voice-dialog.select` | a keyboard with the voices; Cancel, Isolate, Auto or Manual, All, OK | Preset Edit, F5 Voices, F6 EditVce, F1 Utils▲, F1 VSelect | the group and the voices to edit, or a key range | documented |
| S140 | `voice-dialog.copy` | destination preset; then the starting key and a group offset | Preset Edit, F5 Voices, F6 EditVce, F1 Utils▲, F2 Copy… | where the voices go | documented |
| S242 | `preset-dialog.subsume` | `Subsume Link into Voices`: `Starting Group`; `Cancel`, `OK` | Preset Edit, F4 Links, F1 Utils▲, F5 Subsume… | the first group for the voices | documented |
| S235 | `voice-dialog.delete` | a question; `Cancel`, `OK` | Preset Edit, F5 Voices, F6 EditVce, F1 Utils▲, F3 Delete | – | documented; code |
| S141 | `sample-edit.main` | `Sample Edit`: sample, length, side, rate; `Utils▲ · Tools1▲ · Tools2▲ · Tools3▲ · Tools4▲ · UNDO!`. F6 is grey until an edit, then `UNDO!` or `REDO!` | Sample Edit | the current sample | measured 17 Dec 2026; documented |
| S142 | `sample-edit.notice` | a box with the first faulty sample **of the whole bank** and its fault, such as `Mono Start Zero!!`, and `OK`. Also comes before the sample tools; Exit then goes on into the module or tool | Sample Edit | – | measured 17 Dec 2026; code (the whole bank, the tools) |
| S143 | `sample-edit.utils` | `Cut · Copy · Paste · Trunc · Taper` | Sample Edit, F1 Utils▲ | – | measured 17 Dec 2026 |
| S144 | `sample-edit.tools1` | `Loop · LpType · DigTune · SrCnv · – · Calc` | Sample Edit, F2 Tools1▲ | – | measured 17 Dec 2026 |
| S145 | `sample-edit.tools2` | `DCFilter · SwapLR · S<->M · Rvrse · – · Integrty` | Sample Edit, F3 Tools2▲ | – | measured 17 Dec 2026 |
| S146 | `sample-edit.tools3` | `Gain · Comprsr · ParEQ · FIR · AX` | Sample Edit, F4 Tools3▲ | – | measured 17 Dec 2026 |
| S147 | `sample-edit.tools4` | `XMult · Doppler · TimeX · PitchX · BitCnv` | Sample Edit, F5 Tools4▲ | – | measured 17 Dec 2026 |
| S148 | `sample-edit.calculator` | the sample calculator; `OK`, `Cancel` | Sample Edit, F2 Tools1▲, F6 Calc | pitch, tempo, length and rate sums; changes nothing | documented |
| S149 | `sample-tool.cut` | not looked at | Sample Edit, F1 Utils▲, F1 Cut | side → start and end → OK: the part goes to the clipboard | documented |
| S150 | `sample-tool.copy` | not looked at | Sample Edit, F1 Utils▲, F2 Copy | side → start and end → OK | documented |
| S151 | `sample-tool.paste` | not looked at | Sample Edit, F1 Utils▲, F3 Paste | side → start → OK → insert or mix, crossfade → OK | documented |
| S152 | `sample-tool.truncate` | not looked at | Sample Edit, F1 Utils▲, F4 Trunc | side → start and end → OK | documented; code |
| S153 | `sample-tool.taper` | not looked at | Sample Edit, F1 Utils▲, F5 Taper | side → start and end → OK → curve → OK | documented; code |
| S154 | `sample-tool.loop` | not looked at | Sample Edit, F2 Tools1▲, F1 Loop | start, size (F2 locks it, F5 finds a match) → OK → compress, truncate, crossfade → OK | documented; code |
| S155 | `sample-tool.loop-type` | not looked at | Sample Edit, F2 Tools1▲, F2 LpType | loop on or off, loop in release, backwards → OK | documented; code |
| S156 | `sample-tool.digital-tuning` | not looked at | Sample Edit, F2 Tools1▲, F3 DigTune | side → amount → OK | documented; code |
| S157 | `sample-tool.rate-convert` | not looked at | Sample Edit, F2 Tools1▲, F4 SrCnv | new rate → OK | documented; code |
| S158 | `sample-tool.dc-filter` | not looked at | Sample Edit, F3 Tools2▲, F1 DCFilter | one page → OK | documented; code |
| S159 | `sample-tool.swap-sides` | not looked at | Sample Edit, F3 Tools2▲, F2 SwapLR | a question → OK | documented; code |
| S160 | `sample-tool.stereo-mono` | not looked at | Sample Edit, F3 Tools2▲, F3 S<->M | a question → OK | documented; code |
| S161 | `sample-tool.reverse` | not looked at | Sample Edit, F3 Tools2▲, F4 Rvrse | side → start and end → OK | documented; code |
| S162 | `sample-tool.integrity` | not looked at | Sample Edit, F3 Tools2▲, F6 Integrty | a question → OK: **every sample in the bank** | documented; code |
| S163 | `sample-tool.gain` | not looked at | Sample Edit, F4 Tools3▲, F1 Gain | side → start and end → OK → amounts and curve → OK | documented; code |
| S164 | `sample-tool.compressor` | not looked at | Sample Edit, F4 Tools3▲, F2 Comprsr | side → start and end → OK → settings → OK | documented; code |
| S165 | `sample-tool.parametric-eq` | not looked at | Sample Edit, F4 Tools3▲, F3 ParEQ | side → start and end → OK → settings → OK | documented; code |
| S166 | `sample-tool.fir` | not looked at | Sample Edit, F4 Tools3▲, F4 FIR | type, points, frequency → OK: the whole sample | documented; code |
| S167 | `sample-tool.aural-exciter` | not looked at | Sample Edit, F4 Tools3▲, F5 AX | side → start and end → OK → settings → OK | documented; code |
| S168 | `sample-tool.transform-multiply` | not looked at | Sample Edit, F5 Tools4▲, F1 XMult | the second sample → OK; can take long | documented; code |
| S169 | `sample-tool.doppler` | not looked at | Sample Edit, F5 Tools4▲, F2 Doppler | the path → OK; the result is stereo | documented; code |
| S170 | `sample-tool.time-compress` | not looked at | Sample Edit, F5 Tools4▲, F3 TimeX | side → length and kind of sound → OK | documented; code |
| S171 | `sample-tool.pitch-change` | not looked at | Sample Edit, F5 Tools4▲, F4 PitchX | pitch and kind of sound → OK | documented; code |
| S172 | `sample-tool.bit-convert` | not looked at | Sample Edit, F5 Tools4▲, F5 BitCnv | bits → OK | documented; code |
| S173 | `disk.drives` | the drives as icons or a list; `Utils▲ · Browse▲ · View · Load… · Save… · Info…` | Disk, F2 Browse, F1 Drives | the current drive | measured 17 Dec 2026; documented |
| S174 | `disk.folders` | the drive's folders; the same soft keys | Disk, F2 Browse, F2 Folders | the current folder | documented; code |
| S175 | `disk.banks` | the folder's banks; MIDI, WAVE and AIFF files on a DOS floppy show here too | Disk, F2 Browse, F3 Banks | the current bank | documented; code |
| S176 | `disk.presets` | the bank's presets; `Utils▲ · Browse▲ · View · Load… · Sprint · Info…` | Disk, F2 Browse, F4 Presets | the preset to load | documented; code |
| S177 | `disk.samples` | the bank's samples; F5 auditions | Disk, F2 Browse, F5 Samples | the sample to load or hear | documented; code |
| S178 | `disk.sequences` | the bank's sequences, or a box saying there are none | Disk, F2 Browse, F6 Seqs | the sequence to load | documented; code |
| S179 | `disk-rows.browse` | `Drives · Folders · Banks · Presets · Samples · Seqs` | Disk, F2 Browse | – | measured 17 Dec 2026 |
| S180 | `disk-rows.drive-utils` | `Mount · CpySys · Format… · FormatLL · Backup… · Find…`; F4 is `FormatLL`, the manual's LLFormat. F4 and F5 are grey on the floppy drive | Disk, F2 Browse, F1 Drives, F1 Utils▲ | – | measured 17 Dec 2026; documented; code (FormatLL) |
| S181 | `disk-rows.folder-utils` | New, Delete, Rename, Find… | Disk, F2 Browse, F2 Folders, F1 Utils▲ | – | documented |
| S182 | `disk-rows.bank-utils` | Delete, Name, Find… | Disk, F2 Browse, F3 Banks, F1 Utils▲ | – | documented |
| S183 | `disk-rows.preset-utils` | `Find…` on F6 | Disk, F2 Browse, F4 Presets, F1 Utils▲ | – | documented; code |
| S184 | `disk-dialog.info` | drive and type; `– · – · Unlock · Lock · – · OK`; F2 is Sleep on a hard disk, F5 Eject on a removable one | Disk, F2 Browse, F1 Drives, F6 Info… | write lock, sleep | measured 17 Dec 2026; documented (Sleep); code (Eject) |
| S185 | `disk-dialog.find` | `Search for`, `Drive`, `Folder`; `Cancel · – · – · String · – · Search` | Disk, F2 Browse, F1 Drives, F1 Utils▲, F6 Find… | what to look for and where | measured 17 Dec 2026; documented |
| S186 | `disk-dialog.copy-system` | `Insert floppy disk`; `OK` | Disk, F2 Browse, F1 Drives, F1 Utils▲, F2 CpySys | – | measured 16 Dec 2026; documented |
| S187 | `disk-dialog.format` | a question or warning; `Cancel`, `OK` | Disk, F2 Browse, F1 Drives, F1 Utils▲, F3 Format… | – | documented |
| S188 | `disk-dialog.low-level-format` | a warning; `Cancel`, `OK` | Disk, F2 Browse, F1 Drives, F1 Utils▲, F4 FormatLL | – | documented |
| S189 | `disk-dialog.backup` | a warning about the RAM bank, then destination, type, numbering | Disk, F2 Browse, F1 Drives, F1 Utils▲, F5 Backup | All, Range or Incremental; same numbers or empty ones | documented |
| S190 | `disk-dialog.folder-new` | the name | Disk, F2 Browse, F2 Folders, F1 Utils▲, F2 New | the name | documented |
| S191 | `disk-dialog.folder-delete` | a question; `Cancel`, `OK` | Disk, F2 Browse, F2 Folders, F1 Utils▲, F3 Delete | – | documented |
| S192 | `disk-dialog.folder-rename` | the name | Disk, F2 Browse, F2 Folders, F1 Utils▲, F4 Rename | the name | documented |
| S193 | `disk-dialog.bank-delete` | a question; `Cancel`, `OK` | Disk, F2 Browse, F3 Banks, F1 Utils▲, F3 Delete | – | documented |
| S194 | `disk-dialog.bank-name` | the name | Disk, F2 Browse, F3 Banks, F1 Utils▲, F4 Name | the name | documented |
| S195 | `disk-dialog.load-item` | where the preset, sample or sequence goes | Disk, F2 Browse, F4 Presets, F4 Load… | the number in the RAM bank | documented |
| S196 | `sprint.browser` | the presets of a folder's banks, next and previous in the top corners; <Bank and Bank> on F5 and F6 | Disk, F2 Browse, F4 Presets, F5 Sprint | **the preset shown is loaded at once**, into 990–999 | documented |
| S197 | `sprint.utils` | includes SprntOff | Disk, F2 Browse, F4 Presets, F5 Sprint, F1 Utils▲ | – | documented |
| S198 | `sprint.mark` | a bookmark number; Cancel, Set/Save, Set, Go | Disk, F2 Browse, F4 Presets, F5 Sprint, F3 Mark… | one of 100 bookmarks | documented |
| S199 | `seq.manage` | the current sequence, memory used, tracks; `Utils▲ · Name… · Export… · loop · Edit · MENU/TRNSPRT`. Its next page is the next sequence | Master, F5 Seq, F5 Manage | the current sequence; loop on or off | documented; code |
| S200 | `seq.edit` | counter, sequence, tempo, four of 48 tracks; `Utils▲ · Tools▲ · Setup▲ · Locate… · Manage · TRNSPRT` | Master, F5 Seq | track mode, channel, preset, volume, pan, submix | measured 17 Dec 2026; documented |
| S201 | `seq.initial-tracks` | the same columns at the start of the sequence; F1 `Tempo…` | Master, F5 Seq, Next Page | preset, volume, pan, submix of every recorded track | documented; code |
| S202 | `seq-rows.manage-utils` | `Erase… · Copy… · – · – · Memory · Jukebx` | Master, F5 Seq, F5 Manage, F1 Utils▲ | – | documented; code |
| S203 | `seq-rows.edit-utils` | `Cut/Cpy · Paste · TrkDel · TrkCopy · – · UNDO!` | Master, F5 Seq, F1 Utils▲ | – | documented; code |
| S204 | `seq-rows.edit-tools` | `Qntize · Trnspse · Velocty · Chnlize · Extract` | Master, F5 Seq, F2 Tools▲ | – | documented; code |
| S205 | `seq-rows.edit-setup` | `Metro… · Clock… · Input… · Record… · Loop… · Trnsprt` | Master, F5 Seq, F3 Setup▲ | – | documented; code |
| S206 | `seq-rows.transport` | F1 return to zero, F2 stop, F3 play, F4 record, F5 abort, F6 switches between the menu and transport rows | Master, F5 Seq, F6 TRNSPRT | runs the sequence. Recording is Record, then Play | documented |
| S207 | `seq-dialog.erase` | a question; `Cancel`, `OK` | Master, F5 Seq, F5 Manage, F1 Utils▲, F1 Erase… | – | documented |
| S208 | `seq-dialog.copy` | the destination; `Cancel`, `OK` | Master, F5 Seq, F5 Manage, F1 Utils▲, F2 Copy… | 00–49 RAM, 50–99 (`z`) flash | documented |
| S209 | `seq-dialog.memory` | memory used | Master, F5 Seq, F5 Manage, F1 Utils▲, F5 Memory | – | documented |
| S210 | `seq-dialog.jukebox` | seven slots; F5 Stop, F6 Play | Master, F5 Seq, F5 Manage, F1 Utils▲, F6 Jukebx | the order. It plays only while this is open | documented |
| S211 | `seq-dialog.name` | the name | Master, F5 Seq, F5 Manage, F2 Name… | the name | documented; code (the place) |
| S212 | `seq-dialog.export` | destination and type (MIDI or EIV) | Master, F5 Seq, F5 Manage, F3 Export… | where to | documented; code (the place) |
| S213 | `seq-dialog.locate` | eight locate points and their times | Master, F5 Seq, F4 Locate… | the points; F keys for the current time and to jump | documented; code |
| S214 | `seq-dialog.initial-tempo` | tempo and metre; Update, Cancel | Master, F5 Seq, Next Page, F1 Tempo… | both | documented; code |
| S215 | `seq-tool.cut-copy` | a dialog; `Cancel`, `OK` | Master, F5 Seq, F1 Utils▲, F1 Cut/Cpy | cut, copy, erase or delete; times, tracks, note-off truncation | documented; code |
| S216 | `seq-tool.paste` | a dialog; `Cancel`, `OK` | Master, F5 Seq, F1 Utils▲, F2 Paste | insert, replace or merge; time, tracks, repeats | documented; code |
| S217 | `seq-tool.track-delete` | a dialog; `Cancel`, `OK` | Master, F5 Seq, F1 Utils▲, F3 TrkDel | first and last track | documented; code |
| S218 | `seq-tool.track-copy` | a dialog; `Cancel`, `OK` | Master, F5 Seq, F1 Utils▲, F4 TrkCopy | source and destination | documented; code |
| S219 | `seq-tool.quantize` | a dialog; `Cancel`, `OK` | Master, F5 Seq, F2 Tools▲, F1 Qntize | times, tracks, amount, swing, duration | documented; code |
| S220 | `seq-tool.transpose` | a dialog; `Cancel`, `OK` | Master, F5 Seq, F2 Tools▲, F2 Trnspse | times, tracks, semitones | documented; code |
| S221 | `seq-tool.velocity` | a dialog; `Cancel`, `OK` | Master, F5 Seq, F2 Tools▲, F3 Velocty | times, tracks, percentage or offset | documented; code |
| S222 | `seq-tool.channelize` | a dialog; `Cancel`, `OK` | Master, F5 Seq, F2 Tools▲, F4 Chnlize | times, track, channel | documented; code |
| S223 | `seq-tool.extract` | a dialog; `Cancel`, `OK` | Master, F5 Seq, F2 Tools▲, F5 Extract | the track to split by channel | documented; code |
| S224 | `seq-setup.metronome` | a page of its name | Master, F5 Seq, F3 Setup▲, F1 Metro… | Internal or External, when it sounds, preset, note, channel, velocities, division | documented; code |
| S225 | `seq-setup.clock` | a page of its name | Master, F5 Seq, F3 Setup▲, F2 Clock… | Clock Source, Tempo Control, Tempo, Meter, MIDI Clock Out | measured 11 Dec 2026; documented |
| S226 | `seq-setup.input` | a page of its name | Master, F5 Seq, F3 Setup▲, F3 Input… | Quantize Input, Amount, Swing | measured 11 Dec 2026; documented |
| S227 | `seq-setup.record` | a page of its name | Master, F5 Seq, F3 Setup▲, F4 Record… | Start Record (Button Press or First Note), Count In | documented; code |
| S228 | `seq-setup.loop` | a page of its name | Master, F5 Seq, F3 Setup▲, F5 Loop… | Loop Region, Start, End; F1 Cancel, F3 all time, F6 Set | measured 11 Dec 2026; documented |
| S229 | `seq-setup.transport` | a page of its name | Master, F5 Seq, F3 Setup▲, F6 Trnsprt | Internal Sequencer or MMC, MMC ID, track states; `1->16 · 17->32 · 33->48` | documented; code |
| S230 | `power.update` | the name of the OS on the floppy, `Update FLASH from floppy?` | power-on: OS floppy in the drive | – | measured 17 Dec 2026; code; documented |
| S231 | `power.test-failed` | a question whether to go on after a failed self-test | power-on: a self-test fails | – | code |
| S232 | `power.no-system` | `Checking floppy…`, again and again | power-on: no good OS in flash | – | code |
| S233 | `power.debug-monitor` | `[debugging @…kb...]` | power-on: Previous Page+Next Page | – | code; inferred (that it hangs) |

## Moves

Each Remote cell is a complete press and release, for device ID 0, in a session opened as N2 says. The key messages
are measured; that a key leads where the row says has the row's own tag. `none` or words: can't be sent, or not known
to work.

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `main.multi` | to `main.single` if the unit was left in Omni or Poly mode | none | documented; inferred (the mode is kept) |
| M2 | `main.multi` | Master | `master.memory` | – | `F0 18 7F 00 00 40 5C 00 01 F7 F0 18 7F 00 00 40 5C 00 00 F7` | measured 17 Dec 2026; documented |
| M3 | `main.row`, `main.mode`, `main.single`, `main.layer`, `main.split` | Master | `master.memory` | – | `F0 18 7F 00 00 40 5C 00 01 F7 F0 18 7F 00 00 40 5C 00 00 F7` | documented; inferred (with a row showing) |
| M4 | `main.multi` | Preset Manage | `preset-manage.main` | – | `F0 18 7F 00 00 40 58 00 01 F7 F0 18 7F 00 00 40 58 00 00 F7` | measured 17 Dec 2026; documented |
| M5 | `main.row`, `main.mode`, `main.single`, `main.layer`, `main.split` | Preset Manage | `preset-manage.main` | – | `F0 18 7F 00 00 40 58 00 01 F7 F0 18 7F 00 00 40 58 00 00 F7` | documented; inferred (with a row showing) |
| M6 | `main.multi` | Sample Manage | `sample-manage.main` | – | `F0 18 7F 00 00 40 59 00 01 F7 F0 18 7F 00 00 40 59 00 00 F7` | measured 17 Dec 2026; documented |
| M7 | `main.row`, `main.mode`, `main.single`, `main.layer`, `main.split` | Sample Manage | `sample-manage.main` | – | `F0 18 7F 00 00 40 59 00 01 F7 F0 18 7F 00 00 40 59 00 00 F7` | documented; inferred (with a row showing) |
| M8 | `main.multi` | Preset Edit | `preset-edit.*` | opens on the page used last | `F0 18 7F 00 00 40 5A 00 01 F7 F0 18 7F 00 00 40 5A 00 00 F7` | measured 17 Dec 2026; documented |
| M9 | `main.row`, `main.mode`, `main.single`, `main.layer`, `main.split` | Preset Edit | `preset-edit.*` | opens on the page used last | `F0 18 7F 00 00 40 5A 00 01 F7 F0 18 7F 00 00 40 5A 00 00 F7` | documented; inferred (with a row showing) |
| M10 | `main.multi` | Sample Edit | `sample-edit.main` | **every sounding note stops** | `F0 18 7F 00 00 40 5B 00 01 F7 F0 18 7F 00 00 40 5B 00 00 F7` | measured 17 Dec 2026; documented |
| M11 | `main.row`, `main.mode`, `main.single`, `main.layer`, `main.split` | Sample Edit | `sample-edit.main` | **every sounding note stops** | `F0 18 7F 00 00 40 5B 00 01 F7 F0 18 7F 00 00 40 5B 00 00 F7` | documented; inferred (with a row showing) |
| M12 | `main.multi` | Disk | `disk.*` | opens on the browser page used last, or in SoundSprint if so set at `setup.scsi` | `F0 18 7F 00 00 40 5D 00 01 F7 F0 18 7F 00 00 40 5D 00 00 F7` | measured 17 Dec 2026; documented |
| M13 | `main.row`, `main.mode`, `main.single`, `main.layer`, `main.split` | Disk | `disk.*` | opens on the browser page used last, or in SoundSprint if so set at `setup.scsi` | `F0 18 7F 00 00 40 5D 00 01 F7 F0 18 7F 00 00 40 5D 00 00 F7` | documented; inferred (with a row showing) |
| M14 | `main.multi` | Sample Edit | `sample-edit.notice` | a sample in the bank has a fault | `F0 18 7F 00 00 40 5B 00 01 F7 F0 18 7F 00 00 40 5B 00 00 F7` | measured 17 Dec 2026 |
| M15 | `master.memory` | Master | `main.multi` | the key again leaves | `F0 18 7F 00 00 40 5C 00 01 F7 F0 18 7F 00 00 40 5C 00 00 F7` | measured 17 Dec 2026 |
| M16 | `preset-manage.main` | Preset Manage | `main.multi` | – | `F0 18 7F 00 00 40 58 00 01 F7 F0 18 7F 00 00 40 58 00 00 F7` | documented |
| M17 | `sample-manage.main` | Sample Manage | `main.multi` | – | `F0 18 7F 00 00 40 59 00 01 F7 F0 18 7F 00 00 40 59 00 00 F7` | documented |
| M18 | `preset-edit.*` | Preset Edit | `main.multi` | – | `F0 18 7F 00 00 40 5A 00 01 F7 F0 18 7F 00 00 40 5A 00 00 F7` | documented |
| M19 | `sample-edit.main` | Sample Edit | `main.multi` | – | `F0 18 7F 00 00 40 5B 00 01 F7 F0 18 7F 00 00 40 5B 00 00 F7` | documented |
| M20 | `disk.*` | Disk | `main.multi` | – | `F0 18 7F 00 00 40 5D 00 01 F7 F0 18 7F 00 00 40 5D 00 00 F7` | documented |
| M21 | `preset-manage.main` | Preset Edit | `preset-edit.*` | from one module straight to the next | `F0 18 7F 00 00 40 5A 00 01 F7 F0 18 7F 00 00 40 5A 00 00 F7` | documented |
| M22 | `tests.menu`, `tests.more` | Master | `main.multi` | – | `F0 18 7F 00 00 40 5C 00 01 F7 F0 18 7F 00 00 40 5C 00 00 F7` | documented |
| M23 | `main.multi` | F6 arrow | `main.row` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 17 Dec 2026; documented |
| M24 | `main.row`, `main.mode` | Exit | `main.multi` | to `main.single` in that mode | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026; inferred (Omni and Poly) |
| M25 | `main.row` | F1 Seq | `seq.*` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | measured 17 Dec 2026 (the label); inferred (where it goes) |
| M26 | `main.row` | F2 SetBCh | same | the selected channel becomes the Basic Channel, at once | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented |
| M27 | `main.row` | F3 View | `mix-list.main` | **kept**: Exit doesn't undo it, only View again | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | measured 17 Dec 2026; documented |
| M28 | `main.row`, `main.single` | F4 Load… | `bank-load.choose` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented |
| M29 | `main.row`, `main.single` | F5 Save… | `bank-save.choose` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented |
| M30 | `main.row` | F6 Mode▲ | `main.mode` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 17 Dec 2026 |
| M31 | `main.single`, `main.layer` | F6 Mode▲ | `main.mode` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M32 | `main.split` | F6 Mode▲ | `main.mode-split` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (which row) |
| M33 | `main.mode-split` | F6 Multi | `main.multi` | F1, F2, F3 and F5 as at `main.mode` | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M34 | `main.mode-split` | Exit | `main.split` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | inferred |
| M35 | `main.mode` | F1 Whole | `main.single` | Omni or Poly mode: channels stop having their own presets | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M36 | `main.mode` | F2 Layer | `main.layer` | plays the presets of the Basic Channel and the next one | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented |
| M37 | `main.mode` | F3 Split | `main.split` | the same two presets, one each side of the split key | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | measured 17 Dec 2026; documented |
| M38 | `main.mode-split` | F4 SetSplit | `main.split-key` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented |
| M39 | `main.split-key` | (play a key) | `main.split` | – | a MIDI note on the Basic Channel; untried | documented; inferred (where it goes) |
| M40 | `main.mode` | F5 Arp | `main.arp` | **switches the arpeggiator on**; it plays on after you leave | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented |
| M41 | `main.mode` | F6 Multi | `main.multi` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 17 Dec 2026; documented |
| M42 | `main.arp` | F1 Off | `main.mode` | the arpeggiator stops | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; inferred (where it goes) |
| M43 | `main.arp` | F2 octaves | same | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented |
| M44 | `main.arp` | F3 direction | same | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented |
| M45 | `main.arp` | F4 division | same | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented |
| M46 | `main.arp` | F5 Tempo… | `main.arp-tempo` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented |
| M47 | `main.arp` | F6 Main▲ | `main.mode` | the arpeggiator stays on | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M48 | `main.arp-tempo` | F4 tap | same | four times or more | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented |
| M49 | `main.arp-tempo` | F6 OK | `main.arp` | F1 Done does the same | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M50 | `mix-list.*` | Next Page | next | without an effects card it stops at the second page. The manual has channels 17–32 here, on units with the expander | `F0 18 7F 00 00 40 6B 00 01 F7 F0 18 7F 00 00 40 6B 00 00 F7` | measured 17 Dec 2026; code |
| M51 | `mix-list.*` | Previous Page | prev | – | `F0 18 7F 00 00 40 69 00 01 F7 F0 18 7F 00 00 40 69 00 00 F7` | code; inferred (the PAGE keys) |
| M52 | `mix-list.*` | F6 Mode▲ | `main.mode` | **not the arrow of the main mixer**: the next F key is already a mode key | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 17 Dec 2026 |
| M435 | `mix-list.*` | F3 View | `main.row` | back to the mixer; that the row still shows isn't checked | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | measured 17 Dec 2026; inferred (the row) |
| M436 | `mix-list.*` | F1 Seq | `seq.*` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | measured 17 Dec 2026 (the label); inferred (where it goes) |
| M437 | `mix-list.*` | F2 SetBCh | same | the selected channel becomes the Basic Channel, at once | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | measured 17 Dec 2026 (the label); documented |
| M438 | `mix-list.*` | F4 Load… | `bank-load.choose` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | measured 17 Dec 2026 (the label); documented |
| M439 | `mix-list.*` | F5 Save… | `bank-save.choose` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | measured 17 Dec 2026 (the label); documented |
| M53 | `disk.drives` | F4 Load… | `bank-load.choose` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | measured 17 Dec 2026 |
| M54 | `disk.folders` | F4 Load… | `bank-load.choose` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | code |
| M408 | `disk.banks` | F4 Load… | `bank-load.browser-confirm` | the RAM bank holds something. **No chooser: it is about the bank selected** | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented; code |
| M409 | `disk.banks` | F4 Load… | `main.multi` | the RAM bank is empty: the selected bank loads at once | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | code |
| M410 | `bank-load.browser-confirm` | F6 Load | `main.multi` | **the RAM bank is replaced** | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; code |
| M411 | `bank-load.browser-confirm` | F4 Merge | `main.multi` | adds to the RAM bank; asks for the first preset number | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented; code |
| M412 | `bank-load.browser-confirm` | F1 Cancel | `disk.banks` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; code |
| M55 | `bank-load.choose` | F6 Load | `bank-load.confirm` | the RAM bank holds something | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 17 Dec 2026 |
| M56 | `bank-load.choose` | F6 Load | `main.multi` | the RAM bank is empty: it loads at once | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 17 Dec 2026 |
| M57 | `bank-load.confirm` | F6 OK | `main.multi` | **the RAM bank is replaced** | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 17 Dec 2026; documented |
| M58 | `bank-load.confirm` | F1 Cancel | `bank-load.choose` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; inferred (where it goes) |
| M59 | `bank-load.choose` | F4 Merge | `main.multi` | adds to the RAM bank; asks for the first preset number | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented |
| M60 | `bank-load.choose`, `bank-save.choose`, `bank-save.formats` | F1 Cancel | back | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M61 | `disk.drives`, `disk.folders`, `disk.banks` | F5 Save… | `bank-save.choose` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented; inferred (folders) |
| M62 | `main.row`, `main.single`, `disk.drives`, `disk.folders`, `disk.banks` | .+F5 Save… | `bank-save.formats` | hold the decimal point, press F5 | untried, see N11 | documented; inferred (folders) |
| M63 | `bank-save.choose`, `bank-save.formats` | F6 OK | `main.multi` | a bank with that number is there: `Destroys bank … Continue?` first; with presets 990–999 in the bank it also asks whether to save the SoundSprint presets | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; code |
| M64 | `master.memory` | F1 Utils▲ | `master.utils` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | measured 17 Dec 2026 |
| M65 | `master.memory` | F2 Bank▲ | `master.bank` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | measured 17 Dec 2026 |
| M66 | `master.memory` | F3 Setup▲ | `master.setup` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | measured 17 Dec 2026 |
| M67 | `master.memory` | F4 FX▲ | `master.fx` | effects card only | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented |
| M68 | `master.memory` | F5 Seq | `seq.edit` | maybe the page used last: the manual has `seq.manage` here | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | measured 17 Dec 2026; documented (`seq.manage`) |
| M69 | `master.memory` | F6 MIDI▲ | `master.midi` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 17 Dec 2026 |
| M70 | `master.memory` | Exit | `main.multi` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026; documented |
| M71 | `master.utils`, `master.bank`, `master.setup`, `master.midi` | Exit | `master.memory` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026 |
| M72 | `master.fx`, `fx.*` | Exit | `master.memory` | from the pages the manual says twice | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | documented |
| M73 | `master.utils` | F1 AsnKy… | `master.assignable-keys` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | measured 17 Dec 2026 |
| M74 | `master.utils` | F2 ChVol… | `master.channel-volume` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | measured 17 Dec 2026 |
| M75 | `master.utils` | F3 Tones… | `master.tones` | the tone starts | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | measured 17 Dec 2026; documented |
| M76 | `master.utils` | F4 Recal… | `master.recalibrate` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented |
| M77 | `master.utils` | F5 Tests▲ | `tests.password` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | measured 17 Dec 2026 |
| M78 | `master.utils` | F6 About… | `master.about` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 17 Dec 2026 |
| M79 | `master.assignable-keys`, `master.channel-volume`, `master.tones` | Exit | `master.memory` | one press, past the ▲ row | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026 |
| M80 | `master.assignable-keys`, `master.tones` | F6 Save | `master.memory` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M81 | `master.recalibrate` | F6 OK | same | once for each control, then out. `Saving System` | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M82 | `master.recalibrate` | F1 Cancel | same | skips that control | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M83 | `master.about` | Exit | `master.utils` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026 |
| M84 | `master.about` | F4 Config | `master.about-config` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | measured 11 Dec 2026; documented |
| M85 | `master.about` | F5 Sounds | `master.about-sounds` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented |
| M86 | `master.about` | F6 Credits | `master.about-credits` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M87 | `master.about-config`, `master.about-sounds`, `master.about-credits` | Exit | `master.memory` | maybe by way of About | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | documented |
| M88 | `master.bank` | F1 Erase… | `master.bank-erase` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M89 | `master.bank-erase` | F6 OK | `master.memory` | **everything in RAM goes** | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M90 | `master.bank-erase` | F1 Cancel | `master.memory` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; inferred (where it goes) |
| M91 | `master.bank` | F2 Name… | `master.bank-name` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | measured 17 Dec 2026 |
| M92 | `master.bank` | F3 Auto… | `master.bank-auto` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | measured 17 Dec 2026 |
| M93 | `master.bank-name`, `master.bank-auto` | Exit | `master.memory` | nothing kept | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026; inferred (nothing kept) |
| M94 | `master.bank-name` | F6 OK | `master.memory` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M95 | `master.bank-auto` | F6 Save | `master.memory` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M96 | `master.bank` | F6 Flash▲ | `flash.menu` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M97 | `flash.menu` | F1 Erase… | `flash.erase` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; code |
| M98 | `flash.menu` | F2 Compact | `flash.compact` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented; code |
| M99 | `flash.menu` | F3 RAM->F | `flash.ram-to-flash` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented; code |
| M100 | `flash.menu` | F4 F->RAM | `flash.flash-to-ram` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented; code |
| M101 | `flash.erase`, `flash.compact`, `flash.ram-to-flash`, `flash.flash-to-ram` | F6 OK | `master.memory` | acts | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M102 | `flash.erase`, `flash.compact`, `flash.ram-to-flash`, `flash.flash-to-ram` | F1 Cancel | `master.memory` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; inferred (where it goes) |
| M103 | `flash.menu` | Exit | `master.memory` | or the row before | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | inferred |
| M104 | `master.setup` | F1 Tune | `setup.tuning` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | measured 17 Dec 2026 |
| M105 | `master.setup` | F2 Output | `setup.output` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | measured 17 Dec 2026 |
| M106 | `master.setup` | F3 Misc | `setup.misc` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | measured 17 Dec 2026 |
| M107 | `master.setup` | F4 SCSI | `setup.scsi` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | measured 17 Dec 2026 |
| M108 | `master.setup` | F5 Import | `setup.import` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | measured 17 Dec 2026 |
| M109 | `master.setup` | F6 Memory | `setup.memory` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 17 Dec 2026 |
| M110 | `setup.*` | Next Page | next | from Memory Configuration it does nothing | `F0 18 7F 00 00 40 6B 00 01 F7 F0 18 7F 00 00 40 6B 00 00 F7` | measured 17 Dec 2026 |
| M111 | `setup.*` | Previous Page | prev | from Memory Configuration it does nothing | `F0 18 7F 00 00 40 69 00 01 F7 F0 18 7F 00 00 40 69 00 00 F7` | measured 17 Dec 2026 (the titles; nothing at Memory Configuration); inferred (the press) |
| M112 | `setup.*` | Exit | `master.memory` | **one press**, past the ▲ row; the manual says two | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026 |
| M113 | `setup.memory` | F6 Save | `master.memory` | **sets the split of CPU RAM** | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M114 | `master.midi` | F1 Mode | `midi.mode` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | measured 17 Dec 2026 |
| M115 | `master.midi` | F2 Cntrls1 | `midi.controllers1` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | measured 17 Dec 2026 |
| M116 | `master.midi` | F3 Cntrls2 | `midi.controllers2` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | measured 17 Dec 2026 |
| M117 | `master.midi` | F4 Prefs1 | `midi.preferences1` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | measured 17 Dec 2026 |
| M118 | `master.midi` | F5 Prefs2 | `midi.preferences2` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | measured 17 Dec 2026 |
| M119 | `midi.*` | Next Page | next | – | `F0 18 7F 00 00 40 6B 00 01 F7 F0 18 7F 00 00 40 6B 00 00 F7` | measured 17 Dec 2026 |
| M434 | `midi.preferences2` | Next Page | `master.midi` | the last page: it leads back to the ▲ row | `F0 18 7F 00 00 40 6B 00 01 F7 F0 18 7F 00 00 40 6B 00 00 F7` | measured 17 Dec 2026 |
| M120 | `midi.*` | Previous Page | prev | – | `F0 18 7F 00 00 40 69 00 01 F7 F0 18 7F 00 00 40 69 00 00 F7` | measured 17 Dec 2026 (the titles); inferred (the press) |
| M121 | `midi.*` | Exit | `master.midi` | the ▲ row; a second press goes on to `master.memory` | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026; documented |
| M122 | `master.fx` | F1 FxA | `fx.a` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; code |
| M123 | `master.fx` | F2 FxB | `fx.b` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented; code |
| M124 | `master.fx` | F3 Setup | `fx.setup` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented; code |
| M125 | `tests.password` | 1-3-5-8 | `tests.password-typed` | – | `F0 18 7F 00 00 40 74 00 01 F7 F0 18 7F 00 00 40 74 00 00 F7 F0 18 7F 00 00 40 76 00 01 F7 F0 18 7F 00 00 40 76 00 00 F7 F0 18 7F 00 00 40 78 00 01 F7 F0 18 7F 00 00 40 78 00 00 F7 F0 18 7F 00 00 40 7B 00 01 F7 F0 18 7F 00 00 40 7B 00 00 F7` | measured 17 Dec 2026; documented |
| M126 | `tests.password-typed` | F6 OK | `tests.menu` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 17 Dec 2026 |
| M127 | `tests.password`, `tests.password-typed` | F1 Cancel | `master.memory` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; inferred (where it goes) |
| M128 | `tests.menu` | F1 More▲ | `tests.more` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | measured 17 Dec 2026 |
| M129 | `tests.more` | F1 HD▲ | `tests.hard-disk` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | code |
| M130 | `tests.more` | F2 Flop▲ | `tests.floppy` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | measured 17 Dec 2026 |
| M131 | `tests.floppy` | F1 Read | `tests.floppy-read` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | measured 17 Dec 2026 |
| M132 | `tests.floppy-read` | F6 OK | `running-test.floppy-read` | needs a disk written by Write | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 17 Dec 2026; documented |
| M133 | `tests.floppy` | F2 Write | `tests.floppy-write` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented; code |
| M424 | `tests.floppy-write` | F6 OK | `running-test.floppy-write` | **overwrites the floppy** | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; code |
| M425 | `tests.floppy-write` | F1 Cancel | `tests.floppy` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | code; inferred (where it goes) |
| M134 | `tests.more` | F6 InitEE… | `tests.init-eeprom` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M135 | `tests.init-eeprom` | F6 OK | `tests.more` | `Saving System` | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M136 | `tests.menu` | F2 Panel | `running-test.panel` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented |
| M137 | `tests.menu` | F3 RAM | `tests.ram-question` | the RAM bank holds something | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | measured 12 Dec 2026; documented; code |
| M426 | `tests.menu` | F3 RAM | `running-test.ram` | the RAM bank is empty: **it starts at once** | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | code |
| M427 | `tests.ram-question` | F6 OK | `running-test.ram` | **clears the RAM bank** | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 12 Dec 2026; documented |
| M428 | `tests.ram-question`, `tests.auto-question` | F1 Cancel | `tests.menu` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | code; inferred (where it goes) |
| M138 | `tests.menu` | F4 Jacks | `running-test.jacks` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented |
| M139 | `tests.menu` | F5 Auto | `tests.auto-question` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented; code |
| M429 | `tests.auto-question` | F6 OK | `running-test.auto` | **writes to the hard disk** | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; code |
| M140 | `tests.menu` | F6 Serial | `running-test.serial` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 17 Dec 2026; documented |
| M141 | `tests.more` | F4 FX RAM | `running-test.fx-ram` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented |
| M142 | `tests.more` | F5 S.Simm | `running-test.sound-simm` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented |
| M143 | `tests.hard-disk` | F1 HDsel | `running-test.hd-select` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; code |
| M144 | `tests.hard-disk` | F2 HDread | `running-test.hd-read` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented; code |
| M145 | `tests.hard-disk` | F3 HDwrite | `tests.hd-write-question` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented; code |
| M430 | `tests.hd-write-question` | F6 OK | `tests.hd-write-question-2` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | code |
| M431 | `tests.hd-write-question-2` | F6 OK | `running-test.hd-write` | **erases the hard disk** | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; code |
| M432 | `tests.hd-write-question`, `tests.hd-write-question-2` | F1 Cancel | `tests.hard-disk` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | code; inferred (where it goes) |
| M146 | `tests.hard-disk` | F4 HDmedia | `running-test.hd-media` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented; code |
| M147 | `tests.hard-disk` | F5 HDres | `running-test.hd-result` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented; code |
| M148 | `tests.hard-disk` | F6 HDcsum | `running-test.hd-checksum` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; code |
| M149 | `running-test.panel` | Enter x2 | `tests.menu` | Panel test only | the key on the unit: a message waits until the test ends | documented |
| M150 | `running-test.ram` | Exit | `tests.menu` | Enter goes from `cRAM` to `gRAM`, and from there ends it | the key on the unit: a message waits until the test ends | documented |
| M151 | `running-test.jacks`, `running-test.serial` | DONE | `tests.menu` | the soft key so named | the key on the unit: a message waits until the test ends | documented |
| M152 | `running-test.hd-read` | hold Enter | `tests.hard-disk` | – | the key on the unit: a message waits until the test ends | documented |
| M153 | `preset-manage.main` | Exit | `main.multi` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026; documented |
| M154 | `preset-manage.main` | F1 Utils▲ | `preset-manage.utils` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | measured 17 Dec 2026 |
| M155 | `preset-manage.main` | F2 Name… | `preset-manage.name` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | measured 17 Dec 2026 |
| M156 | `preset-manage.main` | F3 New… | `preset-manage.new` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | measured 17 Dec 2026 |
| M157 | `preset-manage.main` | F4 Copy… | `preset-manage.copy` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | measured 17 Dec 2026 |
| M158 | `preset-manage.main` | F5 Export… | `preset-manage.export` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | measured 17 Dec 2026 |
| M159 | `preset-manage.main` | F6 Info… | `preset-manage.info` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 17 Dec 2026 |
| M160 | `preset-manage.utils` | F1 Erase… | `preset-manage.erase` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M161 | `preset-manage.utils` | F2 Dump… | same | **no dialog: it sends the preset's dump at once**; the row stays | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | measured 17 Dec 2026 (no dialog); documented (what it sends); code |
| M162 | `preset-manage.utils`, `preset-manage.name`, `preset-manage.new`, `preset-manage.copy`, `preset-manage.export`, `preset-manage.info` | Exit | `preset-manage.main` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026 |
| M163 | `preset-manage.info`, `preset-manage.name` | F6 OK | `preset-manage.main` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M164 | `preset-manage.new` | F6 OK | `preset-manage.main` | then asks for a name | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M165 | `preset-manage.copy` | F6 OK | `preset-manage.main` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M166 | `preset-manage.export` | F6 OK | `preset-manage.main` | a bank with that number is there: `Destroys bank … Continue?` first | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes); code |
| M167 | `preset-manage.erase` | F6 OK | `preset-manage.main` | no sample is used by this preset alone: done | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M418 | `preset-manage.erase` | F6 OK | `preset-manage.erase-samples` | a sample is used by this preset alone | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | code |
| M419 | `preset-manage.erase-samples` | F6 Yes | `preset-manage.main` | **erases the preset and those samples** | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | code; inferred (where it goes) |
| M420 | `preset-manage.erase-samples` | F5 No | `preset-manage.main` | erases the preset, keeps the samples | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | code; inferred (where it goes) |
| M421 | `preset-manage.erase-samples` | F1 Cancel | `preset-manage.main` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | code; inferred (where it goes) |
| M168 | `sample-manage.main` | Exit | `main.multi` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026; documented |
| M169 | `sample-manage.main` | F1 Utils▲ | `sample-manage.utils` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | measured 17 Dec 2026 |
| M170 | `sample-manage.main` | F2 Name… | `sample-manage.name` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | measured 17 Dec 2026 |
| M171 | `sample-manage.main` | F3 New | `sampling.create` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | measured 11 Dec 2026; documented |
| M172 | `sample-manage.main` | F4 Place | `sample-manage.place` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented |
| M173 | `sample-manage.main` | F5 Export… | `sample-manage.export` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | measured 17 Dec 2026 |
| M174 | `sample-manage.main` | F6 Info… | `sample-manage.info` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 17 Dec 2026 |
| M175 | `sample-manage.utils` | F1 Erase… | `sample-manage.erase` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M176 | `sample-manage.utils` | F2 Copy… | `sample-manage.copy` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | measured 17 Dec 2026 |
| M177 | `sample-manage.utils` | F3 Dump… | `sample-manage.dump` | a dialog: nothing is sent yet | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | measured 17 Dec 2026 |
| M178 | `sample-manage.utils` | F4 Defrag… | `sample-manage.defrag` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | measured 17 Dec 2026 |
| M179 | `sample-manage.utils`, `sample-manage.copy`, `sample-manage.dump`, `sample-manage.defrag`, `sample-manage.name`, `sample-manage.export`, `sample-manage.info` | Exit | `sample-manage.main` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026 |
| M180 | `sample-manage.name`, `sample-manage.info` | F6 OK | `sample-manage.main` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M181 | `sample-manage.erase` | F6 OK | `sample-manage.erase-defrag` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M182 | `sample-manage.erase-defrag` | F6 Yes | `sample-manage.main` | erases, then closes the gap | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; code; inferred (where it goes) |
| M422 | `sample-manage.erase-defrag` | F5 No | `sample-manage.main` | erases | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented; code; inferred (where it goes) |
| M423 | `sample-manage.erase-defrag` | F1 Cancel | `sample-manage.main` | erases nothing | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; code; inferred (where it goes) |
| M183 | `sample-manage.copy` | F6 OK | `sample-manage.main` | asks first if the number is in use | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M184 | `sample-manage.dump` | F6 Dump | `sample-manage.main` | Direction on Transmit: sends it | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M433 | `sample-manage.dump` | F6 Dump | `sample-manage.waiting` | Direction on Receive; if the sample chosen exists it asks `Overwrite …?` first | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; code |
| M185 | `sample-manage.defrag` | F6 OK | `sample-manage.main` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M186 | `sample-manage.place` | F6 Place | `sample-manage.main` | adds a voice to the preset; can first ask about voices that overlap | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; code |
| M187 | `sample-manage.place` | Exit | `sample-manage.main` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | documented |
| M188 | `sample-manage.export` | F6 OK | `sample-manage.main` | a bank with that number is there: `Destroys bank … Continue?` first | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; code |
| M189 | `sampling.create` | Exit | `sample-manage.main` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | documented |
| M190 | `sampling.create` | F4 Key | `sampling.key-armed` | **remote control stops here** | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | measured 12 Dec 2026 |
| M191 | `sampling.create` | F5 Arm | `sampling.armed` | **remote control stops here** | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | measured 11 Dec 2026 |
| M192 | `sampling.create` | F6 Force | `sampling.recording` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 11 Dec 2026 |
| M193 | `sampling.armed` | (a sound passes Thresh) | `sampling.recording` | either input counts, whatever Input says | none needed: the sound does it | measured 11 Dec 2026 |
| M194 | `sampling.key-armed` | (the Trig Key note) | `sampling.recording` | note 72 on channel 1 unless Trig Key was changed; records while it is held | `90 48 64`, later `80 48 00` | measured 12 Dec 2026; documented (while held) |
| M195 | `sampling.armed`, `sampling.key-armed` | Exit | `sampling.create` | cancels; F1, F6 and Enter do too | the key on the unit: a message waits until the take ends | code; inferred (key-armed, and where it goes) |
| M196 | `sampling.recording` | Length runs out | `sampling.take` | or F1, F5, F6, Enter or Exit on the unit: it keeps what it has | none needed: it ends by itself | measured 11 Dec 2026; code (the keys) |
| M197 | `sampling.take` | F1 Dispose | `sampling.create` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | measured 12 Dec 2026; documented |
| M198 | `sampling.take` | F4 Keep | `sampling.create` | the next free sample number | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | measured 11 Dec 2026; documented |
| M199 | `sampling.take` | F6 Place | `sampling.create` | also puts it in the Target preset; asks for a name if that is empty | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M200 | `preset-edit.*` | F4 Links | `preset-edit.links.main` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented |
| M201 | `preset-edit.*` | F5 Voices | `preset-edit.voices.main` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented |
| M202 | `preset-edit.*` | F3 Global | `preset-edit.global.parms` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented |
| M203 | `preset-edit.*` | Exit | `main.multi` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026 (voices); documented |
| M204 | `preset-edit.global.*` | Next Page | next | the arrow LED by the key is lit if there is more | `F0 18 7F 00 00 40 6B 00 01 F7 F0 18 7F 00 00 40 6B 00 00 F7` | documented; inferred (that it stops) |
| M205 | `preset-edit.global.*` | Previous Page | prev | – | `F0 18 7F 00 00 40 69 00 01 F7 F0 18 7F 00 00 40 69 00 00 F7` | documented; inferred (that it stops) |
| M206 | `preset-edit.links.*` | Next Page | next | the arrow LED by the key is lit if there is more | `F0 18 7F 00 00 40 6B 00 01 F7 F0 18 7F 00 00 40 6B 00 00 F7` | documented; inferred (that it stops) |
| M207 | `preset-edit.links.*` | Previous Page | prev | – | `F0 18 7F 00 00 40 69 00 01 F7 F0 18 7F 00 00 40 69 00 00 F7` | documented; inferred (that it stops) |
| M208 | `preset-edit.voices.*` | Next Page | next | the arrow LED by the key is lit if there is more | `F0 18 7F 00 00 40 6B 00 01 F7 F0 18 7F 00 00 40 6B 00 00 F7` | measured 17 Dec 2026; documented |
| M209 | `preset-edit.voices.*` | Previous Page | prev | – | `F0 18 7F 00 00 40 69 00 01 F7 F0 18 7F 00 00 40 69 00 00 F7` | measured 17 Dec 2026; documented |
| M210 | `preset-edit.global.parms` | F6 Edit All | `voice-edit.*` | **every voice selected**: an edit changes them all | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M211 | `preset-edit.voices.*` | F6 EditVce | `voice-edit.*` | the page used last. The cursor decides: on a group number F6 is EditGrp | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 17 Dec 2026 (main); documented |
| M212 | `preset-edit.voices.*` | F6 (cursor on a sample name) | `sample-edit.main` | **another module, and the notes stop** | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M213 | `preset-edit.voices.*` | F1 Utils▲ | `preset-rows.voice-utils` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | measured 17 Dec 2026 (main); documented |
| M214 | `preset-edit.voices.*` | F2 SZone▲ | `preset-rows.sample-zones` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | measured 17 Dec 2026 (main); documented |
| M215 | `preset-edit.links.*` | F1 Utils▲ | `preset-rows.link-utils` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M216 | `preset-rows.voice-utils`, `preset-rows.sample-zones`, `preset-dialog.copy-voice`, `preset-dialog.split-voice` | Exit | `preset-edit.voices.main` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026 |
| M217 | `preset-rows.link-utils` | Exit | `preset-edit.links.main` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | documented |
| M218 | `preset-rows.voice-utils` | F1 New… | `preset-edit.voices.main` | **adds a voice at once**, in spite of the dots | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M219 | `preset-rows.voice-utils` | F3 Delete… | `preset-dialog.delete-voice` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented |
| M220 | `preset-rows.voice-utils` | F4 Copy… | `preset-dialog.copy-voice` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | measured 17 Dec 2026 |
| M221 | `preset-rows.voice-utils` | F5 Split… | `preset-dialog.split-voice` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | measured 17 Dec 2026 |
| M222 | `preset-rows.voice-utils` | F6 SoloVce | `preset-edit.voices.main` | solo on; the voice number flashes. F6 is then SoloOff | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M223 | `preset-rows.sample-zones` | F1 NewSZ… | `preset-edit.voices.main` | **adds a zone at once** | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M224 | `preset-rows.sample-zones` | F2 GetMS… | `preset-dialog.get-multisample` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented |
| M225 | `preset-rows.sample-zones` | F3 Delete | `preset-dialog.delete-zone` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented |
| M226 | `preset-rows.sample-zones` | F5 Combine | `preset-dialog.combine` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented |
| M227 | `preset-rows.sample-zones` | F6 Expand… | `preset-dialog.expand` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M228 | `preset-rows.link-utils` | F1 New… | `preset-edit.links.main` | **adds a link**. F2 is a greyed Replace | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M229 | `preset-rows.link-utils` | F3 Delete | `preset-dialog.delete-link` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented |
| M230 | `preset-rows.link-utils` | F4 Copy | `preset-dialog.copy-link` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented |
| M231 | `preset-rows.link-utils` | F5 Subsume… | `preset-dialog.subsume` | its OK copies the linked preset's voices into this one | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented; code |
| M232 | `preset-dialog.*` | F6 OK | `preset-edit.voices.main` | acts. Combine asks twice; the link dialogs go back to the links | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M233 | `preset-dialog.*` | F1 Cancel | `preset-edit.voices.main` | the link dialogs go back to the links | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; inferred (where it goes) |
| M234 | `voice-edit.*` | Exit | `preset-edit.*` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026 (amplifier); documented |
| M235 | `voice-edit.*` | F2 Tuning | `voice-edit.tuning.parameters` | or another page of the group: Previous Page until it stops | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented; inferred (which page) |
| M236 | `voice-edit.*` | F3 Amp/Filt | `voice-edit.amp.amplifier` | or another page of the group: Previous Page until it stops | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented; inferred (which page) |
| M237 | `voice-edit.*` | F4 Lfo/Aux | `voice-edit.lfo.lfo1` | or another page of the group: Previous Page until it stops | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented; inferred (which page) |
| M238 | `voice-edit.*` | F5 Cords | `voice-edit.cords.00-05` | or another page of the group: Previous Page until it stops | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented; inferred (which page) |
| M239 | `voice-edit.tuning.*` | Next Page | next | – | `F0 18 7F 00 00 40 6B 00 01 F7 F0 18 7F 00 00 40 6B 00 00 F7` | documented; inferred (that it stops at the group's end) |
| M240 | `voice-edit.tuning.*` | Previous Page | prev | – | `F0 18 7F 00 00 40 69 00 01 F7 F0 18 7F 00 00 40 69 00 00 F7` | documented; inferred (that it stops at the group's end) |
| M241 | `voice-edit.amp.*` | Next Page | next | – | `F0 18 7F 00 00 40 6B 00 01 F7 F0 18 7F 00 00 40 6B 00 00 F7` | documented; inferred (that it stops at the group's end) |
| M242 | `voice-edit.amp.*` | Previous Page | prev | – | `F0 18 7F 00 00 40 69 00 01 F7 F0 18 7F 00 00 40 69 00 00 F7` | documented; inferred (that it stops at the group's end) |
| M243 | `voice-edit.lfo.*` | Next Page | next | – | `F0 18 7F 00 00 40 6B 00 01 F7 F0 18 7F 00 00 40 6B 00 00 F7` | documented; inferred (that it stops at the group's end) |
| M244 | `voice-edit.lfo.*` | Previous Page | prev | – | `F0 18 7F 00 00 40 69 00 01 F7 F0 18 7F 00 00 40 69 00 00 F7` | documented; inferred (that it stops at the group's end) |
| M245 | `voice-edit.cords.*` | Next Page | next | – | `F0 18 7F 00 00 40 6B 00 01 F7 F0 18 7F 00 00 40 6B 00 00 F7` | documented; inferred (that it stops at the group's end) |
| M246 | `voice-edit.cords.*` | Previous Page | prev | – | `F0 18 7F 00 00 40 69 00 01 F7 F0 18 7F 00 00 40 69 00 00 F7` | documented; inferred (that it stops at the group's end) |
| M247 | `voice-edit.*` | F1 Utils▲ | `voice-dialog.utils` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M248 | `voice-dialog.utils` | F1 VSelect | `voice-dialog.select` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M249 | `voice-dialog.utils` | F2 Copy… | `voice-dialog.copy` | **not F3**, which the manual's text gives in one place: F3 is Delete | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented; code |
| M250 | `voice-dialog.utils` | F3 Delete | `voice-dialog.delete` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented; code |
| M413 | `voice-dialog.delete` | F6 OK | `voice-edit.*` | **deletes the selected voices** | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M414 | `voice-dialog.delete` | F1 Cancel | `voice-dialog.utils` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; inferred (where it goes) |
| M415 | `voice-dialog.utils` | F4 *Auto* | same | playing selects voices, or not | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented; code |
| M416 | `voice-dialog.utils` | F5 *Set* | same | **makes a new voice** from the key range set | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented; code |
| M417 | `voice-dialog.utils` | F6 SoloVce | same | only the current voice sounds; again to end it | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; code |
| M251 | `voice-dialog.select` | F2 Isolate | same | **makes a new voice at once** from the key range | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented |
| M252 | `voice-dialog.select` | F3 Auto | same | playing then selects voices | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented |
| M253 | `voice-dialog.select` | F6 OK | `voice-edit.*` | asks whether to make new voices if a range was set | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M254 | `voice-dialog.copy` | F6 OK | `voice-edit.*` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M255 | `voice-dialog.*` | Exit | `voice-edit.*` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | inferred |
| M256 | `sample-edit.main` | Exit | `main.multi` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026; documented |
| M257 | `sample-edit.notice` | Exit | `sample-edit.main` | F6 OK should do the same | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026; inferred (F6) |
| M258 | `sample-edit.main` | F1 Utils▲ | `sample-edit.utils` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | measured 17 Dec 2026 |
| M259 | `sample-edit.main` | F2 Tools1▲ | `sample-edit.tools1` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | measured 17 Dec 2026 |
| M260 | `sample-edit.main` | F3 Tools2▲ | `sample-edit.tools2` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | measured 17 Dec 2026 |
| M261 | `sample-edit.main` | F4 Tools3▲ | `sample-edit.tools3` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | measured 17 Dec 2026 |
| M262 | `sample-edit.main` | F5 Tools4▲ | `sample-edit.tools4` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | measured 17 Dec 2026 |
| M263 | `sample-edit.utils`, `sample-edit.tools1`, `sample-edit.tools2`, `sample-edit.tools3`, `sample-edit.tools4` | Exit | `sample-edit.main` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026 |
| M264 | `sample-edit.utils`, `sample-edit.tools1`, `sample-edit.tools2`, `sample-edit.tools3`, `sample-edit.tools4` | Exit | `sample-edit.notice` | a sample in the bank has a fault: one press more | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026 |
| M265 | `sample-edit.main` | F6 UNDO! | same | only when it shows; F6 is then `REDO!` | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M266 | `sample-edit.tools1` | F6 Calc | `sample-edit.calculator` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M267 | `sample-edit.calculator` | F6 OK | `sample-edit.main` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M268 | `sample-edit.utils` | F1 Cut | `sample-tool.cut` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M269 | `sample-edit.utils` | F2 Copy | `sample-tool.copy` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented |
| M270 | `sample-edit.utils` | F3 Paste | `sample-tool.paste` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented |
| M271 | `sample-edit.utils` | F4 Trunc | `sample-tool.truncate` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented; code |
| M272 | `sample-edit.utils` | F5 Taper | `sample-tool.taper` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented; code |
| M273 | `sample-edit.tools1` | F1 Loop | `sample-tool.loop` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; code |
| M274 | `sample-edit.tools1` | F2 LpType | `sample-tool.loop-type` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented; code |
| M275 | `sample-edit.tools1` | F3 DigTune | `sample-tool.digital-tuning` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented; code |
| M276 | `sample-edit.tools1` | F4 SrCnv | `sample-tool.rate-convert` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented; code |
| M277 | `sample-edit.tools2` | F1 DCFilter | `sample-tool.dc-filter` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; code |
| M278 | `sample-edit.tools2` | F2 SwapLR | `sample-tool.swap-sides` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented; code |
| M279 | `sample-edit.tools2` | F3 S<->M | `sample-tool.stereo-mono` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented; code |
| M280 | `sample-edit.tools2` | F4 Rvrse | `sample-tool.reverse` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented; code |
| M281 | `sample-edit.tools2` | F6 Integrty | `sample-tool.integrity` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; code |
| M282 | `sample-edit.tools3` | F1 Gain | `sample-tool.gain` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; code |
| M283 | `sample-edit.tools3` | F2 Comprsr | `sample-tool.compressor` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented; code |
| M284 | `sample-edit.tools3` | F3 ParEQ | `sample-tool.parametric-eq` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented; code |
| M285 | `sample-edit.tools3` | F4 FIR | `sample-tool.fir` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented; code |
| M286 | `sample-edit.tools3` | F5 AX | `sample-tool.aural-exciter` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented; code |
| M287 | `sample-edit.tools4` | F1 XMult | `sample-tool.transform-multiply` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; code |
| M288 | `sample-edit.tools4` | F2 Doppler | `sample-tool.doppler` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented; code |
| M289 | `sample-edit.tools4` | F3 TimeX | `sample-tool.time-compress` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented; code |
| M290 | `sample-edit.tools4` | F4 PitchX | `sample-tool.pitch-change` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented; code |
| M291 | `sample-edit.tools4` | F5 BitCnv | `sample-tool.bit-convert` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented; code |
| M292 | `sample-tool.*` | F6 OK | `sample-edit.main` | on the last page; before that it goes to the next page or question | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M293 | `sample-tool.*` | F1 Cancel | `sample-edit.main` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M294 | `disk.drives` | Exit | `main.multi` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026; documented |
| M295 | `disk.folders` | Exit | `disk.drives` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | documented |
| M296 | `disk.banks` | Exit | `disk.folders` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | inferred |
| M297 | `disk.presets` | Exit | `disk.folders` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | documented |
| M298 | `disk.samples` | Exit | `disk.presets` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | documented |
| M299 | `disk.sequences` | Exit | `disk.folders` | or the banks | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | inferred |
| M300 | `disk.drives` | Enter | `disk.folders` | wakes the drive if it sleeps | `F0 18 7F 00 00 40 6D 00 01 F7 F0 18 7F 00 00 40 6D 00 00 F7` | documented |
| M301 | `disk.folders` | Enter | `disk.banks` | – | `F0 18 7F 00 00 40 6D 00 01 F7 F0 18 7F 00 00 40 6D 00 00 F7` | documented |
| M302 | `disk.banks` | Enter | `disk.presets` | – | `F0 18 7F 00 00 40 6D 00 01 F7 F0 18 7F 00 00 40 6D 00 00 F7` | documented |
| M303 | `disk.presets` | Enter | `disk.samples` | – | `F0 18 7F 00 00 40 6D 00 01 F7 F0 18 7F 00 00 40 6D 00 00 F7` | documented |
| M304 | `disk.*` | F2 Browse | `disk-rows.browse` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | measured 17 Dec 2026 (drives); documented |
| M305 | `disk-rows.browse` | F1 Drives | `disk.drives` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M306 | `disk-rows.browse` | F2 Folders | `disk.folders` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented |
| M307 | `disk-rows.browse` | F3 Banks | `disk.banks` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented |
| M308 | `disk-rows.browse` | F4 Presets | `disk.presets` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented |
| M309 | `disk-rows.browse` | F5 Samples | `disk.samples` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented |
| M310 | `disk-rows.browse` | F6 Seqs | `disk.sequences` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M311 | `disk.*` | F3 View | same | icons or list; the unit remembers it | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | measured 17 Dec 2026 (drives); documented |
| M312 | `disk.drives` | F1 Utils▲ | `disk-rows.drive-utils` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | measured 17 Dec 2026 |
| M313 | `disk.folders` | F1 Utils▲ | `disk-rows.folder-utils` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M314 | `disk.banks` | F1 Utils▲ | `disk-rows.bank-utils` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M315 | `disk.presets` | F1 Utils▲ | `disk-rows.preset-utils` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M316 | `disk.drives` | F6 Info… | `disk-dialog.info` | folders, banks, presets and samples have their own | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 17 Dec 2026; documented (the others) |
| M317 | `disk.presets`, `disk.samples`, `disk.sequences` | F4 Load… | `disk-dialog.load-item` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented |
| M318 | `disk.samples` | F5 audition | same | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented |
| M319 | `disk-rows.drive-utils` | F1 Mount | `disk.drives` | looks for SCSI drives at once | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; inferred (where it goes) |
| M320 | `disk-rows.drive-utils` | F2 CpySys | `disk-dialog.copy-system` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | measured 16 Dec 2026 |
| M321 | `disk-rows.drive-utils` | F3 Format… | `disk-dialog.format` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented |
| M322 | `disk-rows.drive-utils` | F4 FormatLL | `disk-dialog.low-level-format` | SCSI disks only | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented |
| M323 | `disk-rows.drive-utils` | F5 Backup | `disk-dialog.backup` | SCSI disks only | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented |
| M324 | `disk-rows.drive-utils` | F6 Find… | `disk-dialog.find` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 17 Dec 2026 |
| M325 | `disk-rows.folder-utils` | F2 New | `disk-dialog.folder-new` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented |
| M326 | `disk-rows.folder-utils` | F3 Delete | `disk-dialog.folder-delete` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented |
| M327 | `disk-rows.folder-utils` | F4 Rename | `disk-dialog.folder-rename` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented |
| M328 | `disk-rows.folder-utils` | F6 Find… | `disk-dialog.find` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M329 | `disk-rows.bank-utils` | F3 Delete | `disk-dialog.bank-delete` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented |
| M330 | `disk-rows.bank-utils` | F4 Name | `disk-dialog.bank-name` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented |
| M331 | `disk-rows.bank-utils` | F6 Find… | `disk-dialog.find` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M332 | `disk.presets` | F5 Sprint | `sprint.browser` | **loads the preset shown** | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented; code |
| M333 | `disk-rows.preset-utils` | F6 Find… | `disk-dialog.find` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M334 | `disk-rows.browse`, `disk-rows.drive-utils`, `disk-dialog.info`, `disk-dialog.find` | Exit | `disk.drives` | from the other browsers, back to that browser | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026 (drives); inferred (the others) |
| M335 | `disk-dialog.copy-system` | F6 OK | `disk.drives` | `Saving System to Floppy` | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 16 Dec 2026; inferred (where it goes) |
| M336 | `disk-dialog.format` | F6 OK | `disk.drives` | about two minutes for a floppy; asks whether to do another | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M337 | `disk-dialog.low-level-format` | F6 OK | `disk.drives` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M338 | `disk-dialog.backup` | F6 OK | same | goes on to the next page, then copies | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M339 | `disk-dialog.folder-delete` | F6 OK | `disk.folders` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M340 | `disk-dialog.bank-delete` | F6 OK | `disk.banks` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M341 | `disk-dialog.folder-new`, `disk-dialog.folder-rename` | F6 OK | `disk.folders` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M342 | `disk-dialog.bank-name` | F6 OK | `disk.banks` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M343 | `disk-dialog.load-item` | F6 OK | `disk.presets` | replaces what has that number | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M344 | `disk-dialog.*` | F1 Cancel | `disk.*` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M345 | `sprint.browser` | F1 Utils▲ | `sprint.utils` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M346 | `sprint.utils` | F5 SprntOff | `disk.presets` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented |
| M347 | `sprint.browser` | F3 Mark… | `sprint.mark` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented |
| M348 | `sprint.mark` | F6 Go | `sprint.browser` | F4 sets the mark; F3 sets it and writes all marks to flash | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M349 | `sprint.mark` | F1 Cancel | `sprint.browser` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M350 | `sprint.browser` | Exit | `main.multi` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | inferred |
| M351 | `seq.edit` | Exit | `main.multi` | **not to Master** | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026 |
| M352 | `seq.manage` | Exit | `main.multi` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | inferred |
| M353 | `seq.edit` | F5 Manage | `seq.manage` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | measured 17 Dec 2026 (the label); documented |
| M354 | `seq.manage` | F5 Edit | `seq.edit` | the manual gives F5 and, elsewhere, F3 | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented; code |
| M355 | `seq.edit` | Next Page | `seq.initial-tracks` | needs a recorded sequence | `F0 18 7F 00 00 40 6B 00 01 F7 F0 18 7F 00 00 40 6B 00 00 F7` | documented |
| M356 | `seq.initial-tracks` | Previous Page | `seq.edit` | – | `F0 18 7F 00 00 40 69 00 01 F7 F0 18 7F 00 00 40 69 00 00 F7` | inferred |
| M357 | `seq.initial-tracks` | F1 Tempo… | `seq-dialog.initial-tempo` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; code |
| M358 | `seq.edit` | F1 Utils▲ | `seq-rows.edit-utils` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M359 | `seq.edit` | F2 Tools▲ | `seq-rows.edit-tools` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented |
| M360 | `seq.edit` | F3 Setup▲ | `seq-rows.edit-setup` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | measured 11 Dec 2026; documented |
| M361 | `seq.edit` | F4 Locate… | `seq-dialog.locate` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented |
| M362 | `seq.edit` | F6 TRNSPRT | `seq-rows.transport` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M363 | `seq.manage` | F1 Utils▲ | `seq-rows.manage-utils` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M364 | `seq.manage` | F2 Name… | `seq-dialog.name` | the manual's picture; its text says F3 | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented; code |
| M365 | `seq.manage` | F3 Export… | `seq-dialog.export` | the manual's picture; its text says F5 | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented; code |
| M366 | `seq.manage` | F4 Loop | same | loop on or off | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented; code |
| M367 | `seq.manage` | F6 TRNSPRT | `seq-rows.transport` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M368 | `seq-rows.manage-utils` | F1 Erase… | `seq-dialog.erase` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; code |
| M369 | `seq-rows.manage-utils` | F2 Copy… | `seq-dialog.copy` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented; code |
| M370 | `seq-rows.manage-utils` | F5 Memory | `seq-dialog.memory` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented; code |
| M371 | `seq-rows.manage-utils` | F6 Jukebx | `seq-dialog.jukebox` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; code |
| M372 | `seq-dialog.erase` | F6 OK | `seq.manage` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M373 | `seq-dialog.copy` | F6 OK | `seq.manage` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M374 | `seq-dialog.export` | F6 OK | `seq.manage` | a bank with that number is there: `Destroys bank … Continue?` first | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes); code |
| M375 | `seq-dialog.erase`, `seq-dialog.copy`, `seq-dialog.memory`, `seq-dialog.jukebox`, `seq-dialog.name`, `seq-dialog.export`, `seq-rows.manage-utils` | Exit | `seq.manage` | the jukebox stops | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | documented (jukebox); inferred (the others) |
| M376 | `seq-dialog.locate`, `seq-dialog.initial-tempo`, `seq-rows.edit-utils`, `seq-rows.edit-tools`, `seq-rows.edit-setup`, `seq-rows.transport`, `seq-tool.*` | Exit | `seq.edit` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | documented (locate); inferred (the others) |
| M377 | `seq-rows.edit-utils` | F1 Cut/Cpy | `seq-tool.cut-copy` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; code |
| M378 | `seq-rows.edit-utils` | F2 Paste | `seq-tool.paste` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented; code |
| M379 | `seq-rows.edit-utils` | F3 TrkDel | `seq-tool.track-delete` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented; code |
| M380 | `seq-rows.edit-utils` | F4 TrkCopy | `seq-tool.track-copy` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented; code |
| M381 | `seq-rows.edit-utils` | F6 UNDO! | `seq.edit` | then `REDO!` | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; code; inferred (where it goes) |
| M382 | `seq-rows.edit-tools` | F1 Qntize | `seq-tool.quantize` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; code |
| M383 | `seq-rows.edit-tools` | F2 Trnspse | `seq-tool.transpose` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented; code |
| M384 | `seq-rows.edit-tools` | F3 Velocty | `seq-tool.velocity` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented; code |
| M385 | `seq-rows.edit-tools` | F4 Chnlize | `seq-tool.channelize` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented; code |
| M386 | `seq-rows.edit-tools` | F5 Extract | `seq-tool.extract` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented; code |
| M387 | `seq-tool.*` | F6 OK | `seq.edit` | acts | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M388 | `seq-tool.*` | F1 Cancel | `seq.edit` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; inferred (where it goes) |
| M389 | `seq-rows.edit-setup` | F1 Metro… | `seq-setup.metronome` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M390 | `seq-rows.edit-setup` | F2 Clock… | `seq-setup.clock` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | measured 11 Dec 2026; documented |
| M391 | `seq-rows.edit-setup` | F3 Input… | `seq-setup.input` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | measured 11 Dec 2026; documented |
| M392 | `seq-rows.edit-setup` | F4 Record… | `seq-setup.record` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented |
| M393 | `seq-rows.edit-setup` | F5 Loop… | `seq-setup.loop` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | measured 11 Dec 2026; documented |
| M394 | `seq-rows.edit-setup` | F6 Trnsprt | `seq-setup.transport` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M395 | `seq-setup.*` | Next Page | next | – | `F0 18 7F 00 00 40 6B 00 01 F7 F0 18 7F 00 00 40 6B 00 00 F7` | documented; inferred (that it stops at the end) |
| M396 | `seq-setup.*` | Previous Page | prev | – | `F0 18 7F 00 00 40 69 00 01 F7 F0 18 7F 00 00 40 69 00 00 F7` | documented; inferred (that it stops at the end) |
| M397 | `seq-setup.*` | Exit | `seq.edit` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | documented |
| M398 | `seq-setup.loop` | F6 Set | `seq.edit` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 11 Dec 2026 (the key); documented; inferred (where it goes) |
| M399 | `off` | power-on: Disk | `main.multi` | no SCSI drives are looked for and no bank is auto-loaded | none | code |
| M400 | `off` | power-on: OS floppy in the drive | `power.update` | – | none | measured 17 Dec 2026; code; documented |
| M401 | `power.update` | Enter | `main.multi` | **writes the OS in flash**, then starts | none: SysEx isn't running yet | measured 17 Dec 2026; code; documented |
| M402 | `power.update` | Exit | `main.multi` | starts the OS in flash | none: SysEx isn't running yet | code; documented |
| M403 | `off` | power-on: a self-test fails | `power.test-failed` | – | none | code |
| M404 | `power.test-failed` | Enter | `main.multi` | Exit hangs the unit | none: SysEx isn't running yet | code |
| M405 | `off` | power-on: no good OS in flash | `power.no-system` | – | none | code |
| M406 | `power.no-system` | insert an OS floppy | `power.update` | – | none | code |
| M407 | `off` | power-on: Previous Page+Next Page | `power.debug-monitor` | a cursor key held alone does the same | none | code |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | load a bank | `bank-load.choose` | choose, F6; at the question F6 replaces the RAM bank. F4 Merge adds instead | measured 17 Dec 2026; documented |
| T2 | save the RAM bank | `bank-save.choose` | choose an empty bank, F6 | documented |
| T3 | give a MIDI channel a preset | `main.multi` | cursor to the channel and its preset, then the wheel or the keypad | documented |
| T4 | play one preset on all channels | `midi.mode` | MIDI mode Omni; or F1 Whole at `main.mode` | documented |
| T5 | find the device ID | `midi.mode` | read `MIDI Device ID`; 0 from the factory | documented; measured 11 Dec 2026 |
| T6 | see the OS version | `master.about` | – | measured 17 Dec 2026 |
| T7 | see what is fitted | `master.about-config` | – | measured 11 Dec 2026; documented |
| T8 | see free memory | `master.memory` | – | measured 17 Dec 2026 |
| T9 | check an output without a bank | `master.tones` | set Submix; it sounds until you leave | documented |
| T10 | stop hanging notes | `sample-edit.main` | opening it is enough | documented |
| T11 | load a bank at power-on | `master.bank-auto` | choose, F6 Save | documented |
| T12 | start up past a bad SCSI drive or auto-load bank | `off` | hold Disk while switching on | code |
| T13 | record a sample | `sampling.create` | Thresh, Input, Source, Length; F5 Arm or F6 Force; then Keep or Place | measured 11 Dec 2026 |
| T14 | undo a sample edit | `sample-edit.main` | F6 UNDO!, before the next edit; enable it first at `setup.misc` | documented |
| T15 | make a preset from a sample | `sample-manage.place` | set the keys, Place | documented |
| T16 | edit the filter | `voice-edit.amp.filter` | for all voices get there by Global, F6 Edit All | documented |
| T17 | edit the patch cords | `voice-edit.cords.00-05` | PAGE keys for the rest | documented |
| T18 | send a preset out | `preset-manage.utils` | F2 Dump… sends at once | measured 17 Dec 2026 (no dialog); documented (what it sends); code |
| T19 | send a sample out | `sample-manage.dump` | Direction to Transmit first, then F6 | documented |
| T20 | load a MIDI file, WAVE or AIFF | `disk.banks` | from a DOS floppy: each file shows as a bank. Pick it, then F2 Browse, F5 Samples or F6 Seqs, F4 Load… | documented |
| T21 | follow external clock | `seq-setup.clock` | Clock Source external. The arpeggiator follows too | documented |
| T22 | record a track | `seq.edit` | track mode R, then Record and Play on the transport keys | documented |
| T23 | keep a preset or sequence without a disk | `preset-manage.copy` | copy it to flash: a preset number with `I`, a sequence number with `z` | documented |
| T24 | copy the OS to a floppy | `disk-dialog.copy-system` | F6 | measured 16 Dec 2026; documented |
| T25 | protect a disk | `disk-dialog.info` | F4 Lock, F6 OK. It locks that SCSI ID on this unit, not the disk itself | documented |

## Take care

The route finder refuses the moves and states named here by ID or in backticks, unless told `--unsafe`. **No
diagnostics test should be started for curiosity**: E-mu's manual says some can destroy the data on a hard disk. The
password is in that manual.

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | M89 | the whole RAM bank is erased: presets, samples, sequences | documented |
| H2 | M57, M410 | the RAM bank is replaced by the one loaded | measured 17 Dec 2026 (from the chooser); documented; code |
| H3 | M56, M409 | with an empty RAM bank, loading starts with no question. From the bank browser F4 does it, from the chooser F6. Read the screen before the next key | measured 17 Dec 2026 (the chooser); code |
| H4 | M59, M411, M343 | loads into the RAM bank in use. A single preset, sample or sequence replaces what has the number chosen | documented |
| H5 | M63 | writes a bank to disk. It starts on the number last loaded, so F6 at once replaces the original; the unit asks first | documented |
| H6 | M167, M418, M419, M420, M181, M182, M422, M372 | erases the preset, sample or sequence. After a preset it can ask whether to erase the samples only that preset uses: **a second F6 erases them too**. After a sample it also offers to defragment. Only an erased sample could come back from disk; nothing here has an undo | documented; code; inferred (no undo) |
| H7 | M165, M183, M373 | replaces what is at the destination. It asks first: `Overwrite …?` | documented (sample); code (preset; sequence: the text is there, its use not traced) |
| H8 | M164 | writes an empty preset to the number chosen; on a number in use it asks `Insert a preset?` first | documented; code |
| H9 | M166, M188, M374 | writes to disk. An existing bank is erased first, whole, not added to | documented |
| H10 | M184, M433 | **with Direction on Receive** (as it stood on the unit walked) the next sample that comes in replaces the sample chosen, after a question. On Transmit it sends about 4 minutes for each second of 44.1 kHz audio, and the unit ignores all MIDI meanwhile | documented (Receive); measured 11 Dec 2026 (Transmit) |
| H11 | Dump… in Preset Manage | harmless to the unit (and refused for a flash preset): F2 sends the preset's SysEx at once, with no dialog. **A second E-mu on the line replaces its preset of that number** | measured 17 Dec 2026 (no dialog); documented (what it sends); code |
| H12 | M185 | moves all samples together in memory; also done at every save to disk. Contents aren't changed | documented |
| H13 | M101 | Erase clears all flash presets and sequences; RAM->F replaces flash presets with those in RAM; F->RAM replaces RAM; Compact reorders the flash, so don't switch off meanwhile | documented; inferred (switching off) |
| H14 | M336, M337 | everything on the disk is lost | documented |
| H15 | M335 | replaces what is on the floppy with a copy of the OS; offers to format it if it isn't formatted | measured 16 Dec 2026; documented |
| H16 | M338 | **the RAM bank is used as the buffer and lost**; banks with the same numbers on the destination are replaced | documented |
| H17 | M339, M340 | a folder goes with all its banks | documented |
| H18 | M145, M139, M429, M431, `running-test.hd-write`, `running-test.auto` | **destroys all data on the hard disk**. HDwrite asks twice, Auto once; HDread starts at once [code]. Auto also the RAM bank and, as it writes to the floppy drive, probably the floppy in it | documented; inferred (the floppy) |
| H19 | M146, `running-test.hd-media` | by the service notes it only lists the disk's defects. Kept off limits here: one wrong key on that row is HDwrite | documented; inferred (the caution) |
| H20 | M424, `running-test.floppy-write` | overwrites the whole floppy, again and again | documented |
| H21 | M426, M427, `running-test.ram` | **destroys every sample and preset in RAM.** It asks first only if the bank holds something [code]; with an empty bank it starts at once, and a script can't stop it. One full cycle over 72 MB took more than 10 minutes, and the unit answered no MIDI until it ended. Create Sample's settings were reset too | measured 12 Dec 2026; documented |
| H22 | M135 | all Master settings go back to the factory's: MIDI mode and channels, device ID, SCSI ID, and Avoid Host on ID to none, which matters with a computer on the SCSI bus. Recalibrate afterwards | documented; code (which settings are kept there) |
| H23 | M81 | stores new limits for the volume control and the wheel. OK without turning them stores wrong ones; needs hands | documented; inferred (wrong limits) |
| H24 | M113 | divides the CPU RAM again between presets and sequences. By the code the RAM bank stays, and a limit can't go below what is in use; untried, so save it first | documented; code |
| H25 | M186, M199, M218, M223, M228, M251, M416 | adds a voice, zone or link to the preset, some with no question. No undo: delete it by hand | documented; inferred (no undo) |
| H26 | M232, M254, M413 | edits the preset; M413 deletes its selected voices. Combine keeps only the first voice's settings; GetMS replaces the voice's samples | documented |
| H27 | M292 | nearly every tool changes the sample for good (not Copy, nor setting loop points or the loop type). Opening a tool changes nothing: first comes a page or a question, and the last OK processes. **Truncate and Reverse have only the start-and-end page, so their first OK processes**; DCFilter has a bare OK; SwapLR, S<->M and Integrty ask. Integrty repairs the whole bank. No tool has been opened on a unit | documented; code |
| H28 | M265, M381 | one step only, and it swaps: pressed twice you are back. Sample undo works only if it is enabled at Setup → Misc, keeps its copy on the system drive (needs room there), and doesn't cover loop points. Sequence redo doesn't cover recordings | documented |
| H29 | M387 | changes the sequence. Track Delete is for good | documented |
| H30 | M401 | replaces the OS. See [boot-and-firmware.md](boot-and-firmware.md#firmware-update) | measured 17 Dec 2026; documented; code |
| H31 | `power.debug-monitor` | the unit should hang until it is switched off and on | code; inferred |
| H32 | Switching off | **the RAM bank is gone**: presets, samples, sequences, edits and the mixer's map, unless saved. Kept: Master settings, flash presets and sequences. Never saved, even with the bank: the sequencer's loop and locate points. The ADC Gain goes back to 0 dB | documented; code (the mixer's map) |
| H33 | Sample Edit, its key | opening the module stops every note: good against a hanging note, bad in a show | documented |
| H34 | SoundSprint | each preset you scroll over is loaded into RAM; after ten, the oldest of them is dropped | documented |
| H35 | Assignable Keys | **held for two seconds they are reprogrammed** to the screen showing | documented |
| H36 | M52: the list view of the mixer | the main screen stays a list until View is pressed again, and there **F6 opens the Mode row at once**. A script that sends F6, F3 for View switches the unit to Split instead, until Multi is pressed. Read the bottom line first | measured 17 Dec 2026 |

## Remote navigation

Stock EOS has a whole remote panel over SysEx (product `7F`): every key, the wheel, the screen. The walk was done with
it. The full list is in [midi-undocumented.md](midi-undocumented.md).

| ID | Rule for a script | Tag |
|---|---|---|
| N1 | **The messages here are for device ID 0**, the default. For another ID change the fourth byte, in every message. `7F` there is not accepted. The fifth byte is free; the unit repeats it in its answers | measured 11 Dec 2026; code |
| N2 | Open a session first: `F0 18 7F 00 00 10 F7`. The unit answers `F0 18 7F 00 00 7F 11 00 08 F7` within 40 ms. Without it nothing below is accepted. Close with `F0 18 7F 00 00 11 F7` | measured 11 and 14 Dec 2026 |
| N3 | A press is two messages: press, with `01` before `F7`, then release, with `00`: `F0 18 7F 00 00 40 kk 00 01 F7`, `F0 18 7F 00 00 40 kk 00 00 F7`, kk = the key's code in hex. The Remote cells in Moves hold both. **Never send a code below 81** (`51` hex) | measured 11 Dec 2026; code (below 81) |
| N4 | Read the screen before every soft key: `F0 18 7F 00 00 51 F7` returns a 240×64 picture ([format](midi-undocumented.md)). The same F key does something else on the next row, and some of it erases | measured 11 Dec 2026 |
| N5 | The unit says nothing back about a remote press. Wait 0.25–0.4 s between presses that change the page, 0.12 s for DEC and INC, then read the screen. The picture comes only after the redraw: up to 2.4 s after Exit, longer after several presses | measured 11 and 14 Dec 2026 |
| N6 | If no picture comes within 8 s, empty the input and ask until two answers agree. Giving up sooner leaves you one picture behind | measured 14 Dec 2026 |
| N7 | Which state: first the bottom line (soft-key labels, a message line or nothing), then the title. A ▲ row keeps its module's title, so **only the labels tell `master.memory` from `master.utils`** | measured 17 Dec 2026 |
| N8 | To set a list field: DEC more often than it has values, then INC the number of steps. Values stop at the ends. A preset takes digits: three, or fewer and Enter | measured 11 Dec 2026; documented (digits) |
| N9 | Some settings need no panel: [midi-documented.md](midi-documented.md) has most parameters, and bank loading and saving have messages of their own ([midi-undocumented.md](midi-undocumented.md), untried) | measured 11 Dec 2026 (parameters); code (bank loading) |
| N10 | `F0 18 7F 00 00 7F 00 F7` makes the unit ignore its own panel, `F0 18 7F 00 00 7F 01 F7` gives it back. Don't leave it ignored: a person couldn't help any more | code |
| N11 | Holding one key while pressing another: send both presses, then both releases. Untried, so no Remote cell relies on it | inferred |

**When lost**: send Exit, read the screen, and repeat until the mixer with the arrow shows, the mixer as a list (H36), or the
single-preset screen. Five presses were enough from every page tried, and more do no harm: Exit does nothing there [measured 17 Dec 2026]. It also
cancels every dialog tried; at the sample fault notice it goes on into the module first. Not tried: the take, Recalibrate, a
running sequencer. It doesn't work in the traps below, and while a disk is being written, formatted or
scanned you have to wait.

### Traps for a script

| ID | Trap | Why | Can a script get in | Way out | Tag |
|---|---|---|---|---|---|
| X1 | `running-test.*`: any diagnostics test | EOS takes SysEx from its queue only in its main loop (0x1010A2) and while the sequencer locates (0x89CB0); a test runs outside both and reads only the panel's own keys. Floppy tests also switch the MIDI chip's interrupts off (0x101166) | **yes**: the password and every test key can be sent | on the panel: Exit, Enter or DONE, see the moves; Auto, and the rest if nothing helps: the power switch. If the E6400 still seems silent after that, restart the MIDI interface: once, the interface's input stayed deaf after the floppy test, through a power cycle of the E6400, until the interface itself was reset | code; measured 12 Dec 2026 (the RAM test answers nothing until it ends); 17 Dec 2026 (the floppy Read test: from OK on no screen, no panel session, no identity reply, and it ran on whatever was sent; the interface); untested for the others; inferred (the power switch) |
| X2 | `sampling.armed` | the arming loop reads the panel and the inputs, not SysEx. Keys sent meanwhile run afterwards, on whatever screen is there | **yes**: F5 Arm | a sound over Thresh on either input; or Exit on the panel | measured 11 Dec 2026; code |
| X3 | `sampling.key-armed` | the same, waiting for one note. **F4 is Key on Create Sample but Keep on the take**, so a Keep sent when the take hasn't happened lands here. F6 has the same problem: **Force on Create Sample, Place on the take**, which adds a voice to the preset | **yes**: F4 Key | the Trig Key note by MIDI: note 72 on channel 1 unless changed; or Exit on the panel | measured 12 Dec 2026; inferred (Exit) |
| X4 | `sampling.recording` | the same loop | **yes**: F6 Force | by itself when Length runs out, so set Length first; or Exit on the panel | measured 11 Dec 2026; code |
| X5 | MIDI Device ID changed, at MIDI Mode or by Initialize EEPROM | messages with the old ID are ignored, and `7F` isn't accepted for the panel | **yes** | use the new ID. Unknown ID: the identity request `F0 7E 7F 06 01 F7` answers with it | code; inferred (the recovery) |
| X6 | SCSI ID, termination or Avoid Host on ID changed while controlling over SCSI | the link to the computer goes | **yes** | over MIDI, or on the panel | inferred |
| X7 | a sample dump being sent | all MIDI is ignored until it has finished: about 4 minutes for each second of audio | **yes**: F6 Dump with Transmit | wait; Exit on the panel isn't known to stop it | measured 11 and 14 Dec 2026; inferred (Exit) |
| X8 | `power.update`, `power.test-failed`, `power.no-system`, `power.debug-monitor` | EOS isn't running, so nothing reads SysEx | no: power-on only | the panel, or the power switch | code; inferred |
| X9 | `sample-manage.waiting` | it waits for a sample dump from outside; whether it takes remote keys meanwhile isn't known | **yes**: F6 Dump with Direction on Receive | send it a sample dump, or Abort on the panel | code; inferred |

**Not traps**: disk operations (no answer until they are done, then all goes on), a playing sequencer (about a quarter
of the SysEx answers were lost, so ask again [measured 17 Dec 2026]), dialogs, ▲ rows and pages: a remote Exit left
every one tried [measured 17 Dec 2026].

## Open questions

| ID | Question |
|---|---|
| Q1 | Everything tagged documented without a date: is it so on the unit? Not pressed yet: Whole, Layer, Arp, SetBCh, Place, Erase, Flash, Format, Backup, Recal, InitEE, all 24 Sample Edit tools, and the pages under Sequence Manage, Links, Global and voice editing |
| Q2 | Do the PAGE keys stop at the ends of the groups in Global, Links, voice editing and the sequencer's setup, as they do in Voices? |
| Q3 | The Sample Edit tools are read from the code and the manual only: does each open its page first, as both say? |
| Q4 | Does the RAM bank really survive Save at Memory Configuration, as the code says? |
| Q5 | What do the list pages 2 and 3 show on a unit with the effects card? |
| Q7 | Does Seq in Master open the page used last, or Sequence Edit always? It opened Sequence Edit each time; the manual has Sequence Manage |
| Q8 | Does a remote Exit get out of the diagnostics tests other than floppy Read? By the code, no |
| Q10 | What Synth Attack (Tuning) and Drive Saver (SCSI / Disk) do; the manuals used here name neither |


# E6400: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| W1 | E-mu, *Remote Preset Editing via MIDI SysEx* | Draft #30, EOS 4.00, 17 Feb 1999, 61 pp. | [deepsonic.ch](https://www.deepsonic.ch/deep/docs_manuals/e-mu_eos_remote_sysex.pdf) | the documented SysEx protocol and parameter IDs |
| W2 | E-mu, *EOS 4.0 operation manual* | 422 pp.; covers the E6400, E4X, e-64 and the Ultras | [audiofanzine](https://medias.audiofanzine.com/files/e-mu-eos-4-manual-476441.pdf) (byte-identical at [deepsonic.ch](https://www.deepsonic.ch/deep/docs_manuals/e-mu_eos_4.0_manual.pdf)) | MIDI behaviour, MMC, Magic Load, sample dump, diagnostics, OS update |
| W3 | E-mu, *EOS 4.0 manual addendum* | May 1999, 22 pp. (E-mu's `eos401ma.zip`) | [E-mu's download page, via the Wayback Machine](http://web.archive.org/web/20000829141707id_/http://www.emu.com:80/download/eos401ma.zip) | Resident (CPU) Flash |
| W4 | E-mu, *EOS technical documents* | 318 pp.: service notes, OS version history, boot ROM and flash notes, parts lists, schematic SK524 "680x" rev C (1 Oct 1997, PDF pages 236–258) | [deepsonic.ch](https://www.deepsonic.ch/deep/docs_manuals/e-mu_eos_technical_documents.pdf) | the whole of [hardware.md](hardware.md); flash requirements; diagnostics |
| W5 | E-mu, *E-Loader Operation Manual* | Rev. A, 16 pp. | an owner's copy (no public link known) | the OS-over-MIDI procedure (Ultra) |
| W6 | E-mu, *SysEx specification for the Proteus 2000 family* | v2.2, 2003, 84 pp. | [archive.org](https://archive.org/details/synthmanual-e-mu-proteus-family-sysex-spec) | comparison: the remote front panel and LCD dump other E-mu products document |
| W7 | E-mu, *Emulator IV operation manual* (FI460) | 1994, 339 pp. | [audiofanzine](https://medias.audiofanzine.com/files/eiv-operation-manual-480432.pdf) | background (the earlier board's output spec) |
| W8 | MMA, *MIDI 1.0 Detailed Specification* | Sample Dump Standard, MIDI Machine Control, File Dump, Identity Request | MMA / MIDI Association | universal messages |
| W9 | Sonicstate, "E-mu ships EOS Link software" | 26 Oct 1999 | [sonicstate.com](https://sonicstate.com/news/1999/10/26/e-mu-ships-eos-link-software/) | what EOS Link was |
| W10 | E-mu, *Proteus X operation manual* | — | E-mu's software manual (no stable link recorded) | the byte-swapped `.b4e` banks on DOS floppies |
| W11 | E-mu, *EOS 4.6 addendum* | — | an owner's copy (no public link known) | what a Multisetup holds (Ultra) |
| W12 | HxC, *Gotek floppy emulator firmware manual*, settings page | 2026 | [hxc2001.com](https://hxc2001.com/) | the "E-mu ESI/EOS" interface mode (menu 0, setting 1B) |
| W13 | E-mu, *EOS 4.7 addendum* | Ultra only | [deepsonic.ch](https://www.deepsonic.ch/deep/docs_manuals/e-mu_eos_4.7_addendum.pdf) | FAT disks and their naming (not on the Classic) |
| W14 | E-mu / Ray Bellis, *SMDIPepTalk — Remote Control of the Emulator-IV Series via MIDI/SMDI* | v1.1 (E-mu, 24 Jun 1996) → v1.2a-rpb (Ray Bellis, 2024–2026) | Ray Bellis (his updated, reverse-engineered copy of E-mu's 1996 document — the same unpublished 1996 doc referenced by [eosed (Y2)](#prior-art) and [midimachines (Y16)](#prior-art); no public link) | the `0x30` graphics-command family, the firmware-grounded `0x7F` sub-commands, the LED (`0x42`/`0x60`) and transport-button (`0x51`–`0x57`/`0x67`) enumerations, the flow-control heartbeat, and corrections to the 1996 spec (message type at byte 5; `0x60` not `0x44`; `0x53` unused). The items we have confirmed on our own unit are marked as confirmed on the pages; the rest are Ray's reverse-engineering, noted as unverified on our hardware |

## Firmware builds read

None of these files are in this repo. Check your own copy against the SHA-256.

| ID | Build | File | Size (bytes) | SHA-256 | Where from |
|---|---|---|---|---|---|
| R1 | **EOS 4.62 Classic** (the main subject) | `Emu_EOS_v462_classic_update.zip` (OS floppy, Classic Flash Prep floppy, DOS writers) | 1,116,758 | `a23885962ef65423241ee5f1a24eae696b8f508acf31b7c8ac117ef1c86fb536` | community archive of E-mu's release |
| R2 | EOS 4.62 Classic OS floppy (inside R1) | `eos462update.img` | 1,474,560 | `cd9f2d925db36313fbe0498c12a6091523b7afbc73da47793bad4b35cc6e8d86` | R1 |
| R3 | Classic Flash Prep v1.0 floppy (inside R1) | `eos462flashprep.img` | 1,474,560 | `6a6a96f7d06ef8ff04c6f260285b0096c626c242b953ef7d823623d034067fa5` | R1 |
| R4 | **Full 2 MB Classic flash dump: boot v2.0a + EOS 4.62** (its OS half byte-identical to R2's) | raw SIMM image | 2,097,152 | `36e419044134c20b507c03976f5221aa06eddd9b6c328d4e0f5770224045291e` | an owner's dump, shared in an E-mu owners' group |
| R5 | EOS 4.10a Classic | `EOS410CL.EXE` | 1,048,331 | `7a8e1510d1f6f4a0d1fef9235a20e8c3ed1e315a3336e2fdd839e28b912f28e2` | [E-mu's download page, via the Wayback Machine](http://web.archive.org/web/20000829141657id_/http://www.emu.com:80/download/EOS410CL.EXE) |
| R6 | EOS 4.61 (**Ultra**, ColdFire; compared only) | `EOS_V461.EXE` | 1,480,228 | `d7bb4af91d5b15d25162412cdc1c3348042d99ba3d6523a0d5e8bf8f3055eb57` | [E-mu's download page, via the Wayback Machine](http://web.archive.org/web/20010723152804id_/http://www.emu.com:80/download/EOS_V461.EXE) |
| R7 | Ultra FLASH Prep v1.0 (Ultra boot loader inside; compared only) | `FLASHPRP.EXE` | 1,480,228 | `dafa55d80b9bb2031752d710c51bc07ba89fbb5ca6215c5745f2a5e9dd2ca47b` | [E-mu's download page, via the Wayback Machine](http://web.archive.org/web/20010622011552id_/http://www.emu.com:80/download/FLASHPRP.EXE) |
| R8 | Ultra "EOS Primary Loader" 01f05 (compared only) | raw loader image | 131,072 | `02003584c53810c3c164acfdd82947b299ce6a9b295ee256ace71865ac21a6b5` | an owner's dump, shared in an E-mu owners' group |

## Tools

| ID | Tool | Use |
|---|---|---|
| T1 | Ghidra 12.2, 68020 processor | EOS 4.62 loaded at 0x10000 with the hardware regions as memory blocks (7,056 functions); boot v2.0a loaded at 0 (305 functions) |
| T2 | Our own Python scripts | unpacking the DOS writers and the Ultra LZ77 format, the absolute-address sweep behind the memory map, the reachability walk of the boot block |
| T3 | A MIDI interface and a Python script | every "measured" row: messages sent to the unit and replies timed |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| Y1 | [lentferj/mpc2emu](https://github.com/lentferj/mpc2emu) | the `.E4B` bank format and the EMU3 disk filesystem, measured against E4XT hardware; builds disk and CD images |
| Y2 | [lentferj/eosed](https://github.com/lentferj/eosed) | a terminal editor for EOS samplers over the documented SysEx, with a front-panel mode for the remote panel ("PEPtalk", product `7F`): keys, wheel and the 240×64 screen, reverse-engineered on an E4XT Ultra (EOS 4.70); reports E-mu's name for the protocol and its 1996 document |
| Y3 | [dagargo/emu3fs](https://github.com/dagargo/emu3fs) | a Linux kernel module that mounts EIII and EIV disks |
| Y4 | [rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta) | an unofficial EOS 4.71 for the **Ultra**, distributed as a patch to your own 4.70 image; documents the Ultra image header, the LZ77 codec and the H-chip filter coefficients |
| Y5 | [nkrypth/eosflash](https://github.com/nkrypth/eosflash) | a CLI for Classic and Ultra firmware: unpacks E-mu's DOS writers, splits full flash images, writes floppies |
| Y6 | [emu.tools](https://emu.tools/) (Ray Bellis) | a web re-implementation of E-mu's E-Loader (OS over MIDI, Ultra), with the `.dli` OS-file header and its compression, and an EMU3/`.E4B` viewer; and [e-remote](https://www.emu.tools/#/e-remote), a browser front panel over the remote panel ("PEPtalk", product `7F`): keys, wheel, LEDs, full and run-length-coded screen reads. Ray also shared his updated **SMDIPepTalk** document ([W14](#documents)), the source for our `0x30` graphics-command decode, the firmware-grounded `0x7F` sub-commands, and the LED/transport enumerations |
| Y7 | [jake9050/emuCtrlr](https://github.com/jake9050/emuCtrlr) | a Ctrlr editor panel for EOS samplers |
| Y8 | [Dave Rossum, *AWE32/EMU8000 Programmer's Guide*](https://github.com/qb40/sound-blaster-awe32/blob/master/DOC/EMU8KPGM.PDF) | the effects chip (documented for the AWE32, not for EOS's use of it) |
| Y9 | [Mistahbrock/EMU3-Editor](https://github.com/Mistahbrock/EMU3-Editor) and [EMU3-Disk-Manager](https://github.com/Mistahbrock/EMU3-Disk-Manager) | `.E4B` read/write, EIII/ESi banks, EMU3 disk images, SMDI over SCSI; written against an E6400 on EOS 4.62 |
| Y10 | [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) (`format/emu/emulator4`) | `.E4B` read and write, EMU3 CD and disk images; some fields checked on an E4XT |
| Y11 | [FireNX70/sampler_doc](https://github.com/FireNX70/sampler_doc) (`E-MU/`) | field-by-field `.E4B` and EMU3 notes, an ImHex pattern, and the parameter enums (filter types, LFO shapes, cord sources and destinations); checked on an E4 with EOS 4.10a |
| Y12 | [covert-skunkworks/E-mu-systems-Floppy-Image-Tool](https://github.com/covert-skunkworks/E-mu-systems-Floppy-Image-Tool) | EOS bank floppies and DOS floppies, read and write, including the floppy byte swap |
| Y13 | [Strikelesss/OpenSoundbankConverter](https://github.com/Strikelesss/OpenSoundbankConverter) | `.E4B` including sequences and a master-setup structure |
| Y14 | [dagargo/emu3bm](https://github.com/dagargo/emu3bm) | EIII bank manager; the sample-flag bit definitions |
| Y15 | [bmxcode/samplerdisc](https://github.com/bmxcode/samplerdisc) (`docs/formats/emu3.md`) | EMU3 CD images in depth |
| Y16 | [midimachines, "Talking SysEx with E-MU Ultra" (30 Apr 2016)](https://midimachines.wordpress.com/2016/04/30/arduino-midi-and-sampler-ultra-series/) | the first public capture of the remote panel's session handshake and key messages, on an Ultra |
| Y17 | [chrispurusha/EmuUtility](https://github.com/chrispurusha/EmuUtility) | a macOS front-panel app over the remote panel (session, keys, wheel, full and delta screen reads); notes from an E5000 |
