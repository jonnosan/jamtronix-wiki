# Roland TR-909: documented MIDI implementation

What Roland documents for the TR-909, restated in our own words. The last section gives where the code read of the
firmware differs. Addresses are hexadecimal, for v4.0 unless marked v1; nothing here was tried on a unit.

## Sources

- The service notes, first edition, 15 Jun 1984: the MIDI implementation (p.14–15) and the SysEx bank dump (p.16);
  the power-up defaults are notes 1 and 6 on p.15.
- The owner's manual (Dec 1983): MIDI (p.38), external instruments (p.37), specifications (p.39), and the MIDI
  implementation chart (PDF p.41).

Details and links in [sources.md](https://wiki.jamtronix.com/tr-909/sources/index.md). Facts are paraphrased, not quoted.

## Conventions

- One MIDI IN, two MIDI OUTs [documented, OM p.39].
- Separate receive and transmit channels. Receive powers up on **10** with omni on and poly; transmit powers up on
  **11** [documented, SN p.15]. The channels, omni/mono and the sync mode are not kept in battery RAM: they reset at
  every power-on [code; agrees with SN p.15].
- SysEx frames are `F0 41 <op> … F7` with **no device or model ID** [documented, SN p.16].
- In a dump block each data byte travels as two nibbles, low nibble first; the checksum is (−sum of the nibbles)
  & 7F [code; the opcode set documented, SN p.16].
- All MIDI handling stops during tape SAVE/VERIFY/LOAD [documented].

## Messages

### Channel and mode messages

| ID | Item | Documented behaviour | Tag |
|---|---|---|---|
| D1 | Channels | receive on 10 (omni on, poly) at power-up; choosing a receive channel (SHUFFLE/FLAM + a step key) turns omni off. Transmit on 11; choosing a transmit channel (LAST STEP + a step key) also sends Omni Off and Poly On on it | documented (SN p.15, OM p.38) |
| D2 | Notes in | 35/36 BD, 37 RS, 38/40 SD, 39 HC, 41/43 LT, 42/44 closed HH, 45/47 MT, 46 open HH, 48/50 HT, 49 crash, 51 ride. Velocity 1–127 sets the accent; note off is ignored | documented |
| D3 | Notes out | external-instrument (EXT INST) mode: notes 36–51 on the transmit channel, velocity 64–96, note off sent as velocity 0 | documented (OM p.37) |
| D4 | Mode messages | received: 124–127 (omni off / omni on / mono with M channels / poly); sent: 124 and 127 when the transmit channel changes | documented |
| D8 | Not recognised | program change, control change (other than mode), pitch bend, aftertouch, active sensing, local control, all notes off | documented |

### System common and real time

| ID | Item | Documented behaviour | Tag |
|---|---|---|---|
| D5 | System common | Song Position Pointer sent and received in track play and stop. Song Select 0–7 = Bank I tracks 1–4 and Bank II tracks 1–4; receiving one enters track play | documented |
| D6 | Real time | sends clock, Start, Continue, Stop. Receives clock (MIDI tempo mode only), Start, Continue, Stop and **System Reset** | documented (chart, SN p.15) |
| D7 | Thru | MIDI OUT merges every valid message from MIDI IN **except clock and SysEx** with the 909's own output | documented (SN p.15) |
| D9 | During tape I/O | all MIDI handling stops | documented |

### SysEx: the bank dump

The only SysEx the documents describe is a handshaked dump of one 4 KB bank in 16 blocks
[documented, SN p.16]. The code implements the same message set (`1829`–`1993`, identical in v1.0 and v4.0) [code].

| ID | Direction | Message | Meaning | Tag |
|---|---|---|---|---|
| X1 | host → 909 | `F0 41 51 F7` | send me the bank. Accepted only in track play when not running; otherwise answered with abort `F0 41 70 F7` (`18A4`, `197F`) | documented; code ("not running" inferred) |
| X2 | 909 → host | `F0 41 52 01 4n <512 nibbles> <cs> F7` | data block n = 0–F: 256 bank bytes as 512 nibbles, low first; cs = (−sum of the nibbles) & 7F (`18C7`–`1905`) | documented; code |
| X3 | 909 → host | `F0 41 54 F7` / `F0 41 55 F7` | sent after each block / after the last block (`1906`–`190E`) | documented; code |
| X4 | host → 909 | `F0 41 53 F7` / `F0 41 71 F7` | next block / resend; the block counter runs 40 to 50 (`1851`–`186A`) | documented; code |
| X5 | host → 909 | `F0 41 50 F7` | I will send a bank. Accepted only stopped, in track play and **not** playing from the cartridge; answered `F0 41 51 F7`, else `70` (`1910`–`1926`) | documented; code |
| X6 | host → 909 | `F0 41 52 01 4n … F7` | data block, **written straight into page n of the current RAM bank as it arrives** (`1928`–`197C`) | documented; code |
| X7 | host → 909 | `F0 41 54 F7` / `F0 41 55 F7` | end of block; the 909 answers `53` if the checksum was good, `71` if not (`188E`–`189F`, `1981`–`1993`) | documented; code |
| X8 | either | `F0 41 70 F7` / `F0 41 71 F7` | abort / error | documented |
| D10 | — | anything else | no other SysEx is documented | documented |

A dump of the 16 data blocks is 16 × 519 = 8,304 bytes, the size of the `.syx` the
[DDV 909 Librarian](https://sites.google.com/ddv.com/ddv-909-librarian) writes; that tool uses the same opcodes
and checksum [reported]. The 8,368-byte files of AudioRealism's `sysex909`
([matrixsynth, 2009](https://www.matrixsynth.com/2009/11/roland-tr-909-sysex-data-patch-tool.html)) are
16 × (519 + 4), each block with its `54` [inferred].

## Where the unit differs from the documents

### Receive, as the code does it (serial interrupt `162F`; v1 `15DB`)

| ID | Message | What the code does | Against the documents | Tag |
|---|---|---|---|---|
| R1 | Status dispatch | bytes F8 and above are handled at once and do not disturb running status; system bytes go through one 16-entry table by low nibble (`1683`); channel data through a state machine (`FF6B`, table `165A`). Running status works | agrees | code |
| R2 | Note on `9n` | omni on: any channel. Omni off: channels rx to rx + M − 1. Velocity 0 is ignored; notes 35–51 accepted. Each note sets its trigger bit and writes its accent DAC from a table at **velocity >> 1** (one table for the drums and RS/HC, one for the hi-hats and cymbals). Note 46 selects the open hat, 42/44 the closed (`172A`–`177D`) | agrees with D2 | code |
| R3 | Mode CCs | **only a CC on exactly the receive channel** counts, not the mono range. 7C value 0 = omni off; 7D value 0 = omni on; 7E = mono with M = value (0 counts as 1); 7F value 0 = poly. Other values of 7C/7D/7F do nothing (`1787`–`17AE`) | agrees; **the value-0 and channel rules are undocumented** | code |
| R4 | Other CCs, program change, pitch bend, aftertouch | ignored | agrees with D8 | code |
| R5 | F8 clock | used only in MIDI sync; each F8 gives two internal ticks (48 ppqn inside) | agrees | code |
| R6 | FA / FB / FC | set request bits 3, 4, 5 of the transport event byte `FF21` (FB only when `FF70` ≠ FF. A song-position locate leaves in `FF70` the number of ticks to wait before the measure begins, when measure lengths put its start between two 16ths (`1AB0`, `0541`–`054B`). FF means the position was past the end of the track with cycle off (`1B37`), so there is nothing to continue from: STOP/CONT is refused too (`13B7`), and START clears it (`13CF`)). FC also clears bits 3–4 and records the stop phase. **v4.0, in MIDI sync**: FA and FB also restart the clock counter inside the interrupt (`17D0`–`17E2`) | agrees | code |
| R7 | F2 SPP, F3 Song Select | SPP (states 4/5) is accepted only when **not running and in track play** (`FF64` bit 6 = 0 and `FF63` bit 7 = 1); on accept it sets a locate-pending flag and the main loop runs the SPP locate (`16FE`, `1A6E`). Song Select (state 6) is stored only when **not running** — it does *not* also require track play, unlike SPP (`1719`). Identical in v1.0 and v4.0 | agrees; the SPP-vs-Song-Select gate asymmetry is undocumented | code |
| R8 | F1, F4, F5, F6, F7, F9, FD, FE | ignored (F6/F7 return to the thru state). Active sensing is ignored, as documented | agrees | code |
| R9 | **FF System Reset** | **v4.0: ignored, only echoed. v1.0: passes FF on, finishes any track edit and jumps to the cold reset `02CB`** (v1 `1783`–`178F`) | **v4.0 contradicts the chart and SN p.15** | code |
| R10 | **Thru** | **every channel message, accepted or not, and every SysEx except the 909's own dump opcodes is copied to MIDI OUT through the thru ring.** The gates (bit 1 of `FF69` for channel messages, bit 6 of `FF67` for SysEx) are set by no instruction in v1.0 or v4.0, and on-chip RAM is cleared at reset. Non-Roland SysEx, and Roland SysEx with an unknown opcode, are re-sent from F0. Real-time bytes are echoed through the real-time slots; F8 only in MIDI sync (`16C9`, `182F`–`188B`, `19D2`). For an unknown-opcode **Roland** SysEx the thru happens whenever no dump is in progress (gated by `FF67` bits 4/5, not bit 6); even the dump protocol's own handshake headers `F0 41 <op>` go out via the thru ring (only the bulk data blocks use the direct transmit register). An indirect write to the gate bits was not found, but is not fully excluded | **the SysEx thru contradicts SN p.15 (D7)** — a documentation error; the clock handling agrees. [lemus-dev/lemus](https://github.com/lemus-dev/lemus/blob/808eb8c4a17daa7f8b06089e2448f827dd687f2c/machines/tr909/docs/research.md) appears to disagree only because its host-side wrapper strips SysEx from the MIDI stream on both input and output; its emulator core runs the real firmware, which does forward | code |

### Transmit

| ID | What the code does | Where | Tag |
|---|---|---|---|
| T1 | F8 at every second tick (24 ppqn) **also while stopped**, from whichever tempo source is active; a DIN sync clock is also sent as F8 | `00EC`–`00FD`, `00BC` | code |
| T2 | FC is sent at the stop tick (internal and DIN tempo), gated to "not MIDI sync", in **both v1.0 (`12DB`) and v4.0 (`12CE`)**; only the stop-tick-phase handling and sending no F8 between a stop request and that tick are v4.0-specific | `12C8`–`12CE`, `00F7`–`00FB` | code |
| T3 | F2 Song Position is computed per measure and sent | `1A4C`, `1B4B` | code |
| T4 | EXT INST notes: note on at the step with velocity 64, or 64 + TA on a TOTAL ACCENT step, where TA is 0–31, so **the top velocity is 95, not the documented 96**. Only notes not already on are sent. Note off (velocity 0) goes out after half the step's ticks (5 ticks into a 12-tick 16th). **EXT notes on a step are skipped while a thru message is being forwarded** (undocumented) | `0B19`–`0BA3`, `0973`–`097C`, `134D`–`1354` | code; the 95 maximum inferred |
| T5 | after every tape operation the 909 sends one F8 | `1DCA`–`1DCC` | code |
| T6 | **FA/FB** (Start/Continue) go through the real-time transmit slot, FA-vs-FB chosen by the transport request bits, sent only when the 909 is **not** a MIDI slave (`1393`/`13A7`; v1 `1351`/`1364`). **F3** (Song Select) is a buffered 2-byte message sent on entering track play; song # = current track, +4 for Bank II (`1A03`; v1 `199D`). The **Omni Off (`Bn 7C 00`) + Poly On (`Bn 7F 00`)** burst on a transmit-channel change is at `0450`–`046F` (v1 `044E`–`046D`), skipped while a thru message is being forwarded | `0D08`, `1A03`, `0450`–`046F` | code |

### Summary of the differences

| ID | Document says | Code does | Tag |
|---|---|---|---|
| Z1 | System Reset is received (chart, SN p.15) | v4.0 ignores it; v1.0 reboots (R9) | code |
| Z2 | thru excludes SysEx (SN p.15) | SysEx is passed to MIDI OUT (R10), with the caveat in R10 | code |
| Z3 | EXT INST velocity up to 96 | 95 at most (T4) | code; inferred |
| Z4 | mode messages 124–127 received | only with value 0 (124/125/127) and only on exactly the receive channel (R3) | code |
| Z5 | power-on factory reload restores patterns | a no-op on v4.0 (see [boot-and-firmware.md](https://wiki.jamtronix.com/tr-909/boot-and-firmware/index.md#power-on-keys-and-other-entries)) | code |
