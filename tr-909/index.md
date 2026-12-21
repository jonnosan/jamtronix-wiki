# Roland TR-909 (Rhythm Composer)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Roland (owner's manual dated Dec 1983) |
| I2 | Model(s) covered | the TR-909: seven analog voices (BD, SD, three toms, RS, HC) and four 6-bit PCM voices (closed/open hi-hat, crash, ride), a 16-step sequencer with two battery-backed banks, an M-64C cartridge slot, tape sync, DIN sync in, MIDI IN and two MIDI OUTs |
| I3 | Firmware studied | the 8 KB program ROM in two builds: **v1.0** and **v4.0** (the bulletin-100236 update, Feb 1985). Addresses in this folder are hexadecimal and are for **v4.0** unless marked v1 |
| I4 | Units examined | **no unit examined.** The TR-909 was read for comparison with the TR-707; everything here is an off-line read of the two images, Roland's documents and other people's work. Nothing was sent to a unit, and **nothing here is "measured"** |
| I5 | Findings as of | 17 Dec 2026 |

Its voices are also modelled in software by the [TR-8](../tr-8/).

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | the service notes' MIDI implementation, the owner's manual and the chart restated; the code differs from them in five places | [midi-documented.md](midi-documented.md) |
| S2 | Undocumented MIDI | SysEx is the bank dump only; its undocumented details (cartridge dump, blocks in any order, load mode stays open); a software thru that passes SysEx; **no remote panel** | [midi-undocumented.md](midi-undocumented.md) |
| S3 | Hardware and memory map | CPU, chips, the whole address map, port roles, on-chip RAM variables, panel scan and voice timing | [hardware.md](hardware.md) |
| S4 | Boot and firmware update | the reset sequence, a **test-cartridge boot hook**, the power-on keys, the versions, and every v1.0 → v4.0 code difference; updates are ROM swaps | [boot-and-firmware.md](boot-and-firmware.md) |
| S5 | File and filesystem formats | the battery-RAM bank layout byte by byte, the M-64C cartridge, and the tape format | [file-formats.md](file-formats.md) |
| S6 | Menu map | complete for the panel, from the manual and the code; no remote navigation | [menu-map.md](menu-map.md) |

## How far it was checked

The firmware was read in two topics. The **boot, test-hook and MIDI-receive** findings were read twice: a second,
adversarial read checked each claim against the listings, the ROM bytes and the documents, and what is written
here is what survived it; one point stayed uncertain and is marked unverified. The **data model, cartridge,
SysEx bank-dump details, tape, sequencer timing and the v1.0 → v4.0 comparison** were read once: their tags are
the first read's, with no second opinion. The second read did rebuild v1.0's factory bank and decode a public
`.syx` independently, and both came out byte-identical to the first read's.

## Main findings

1. **A signed-ROM-cartridge boot hook.** At reset the firmware calls `6000` (the cartridge window) when a
   cartridge is sensed, its last two bytes read `96 69`, and a write of `FF` to `6000` does not read back, so the
   cartridge is ROM, not an M-64C's RAM. On return it resumes the boot past the voice-latch init. No Roland
   document mentions it; no MIDI path reaches it [code, `034A`–`0369`; that it is a factory test cartridge is
   inferred, and [lemus-dev/lemus](https://github.com/lemus-dev/lemus/blob/808eb8c4a17daa7f8b06089e2448f827dd687f2c/machines/tr909/docs/research.md)
   calls it one too, reported]. No such cartridge is known.
2. **Non-Roland SysEx is passed to MIDI OUT**, which the service notes (p.15) say does not happen. The software
   thru copies every channel message, and every SysEx except the 909's own dump opcodes, to MIDI OUT. The two gate
   bits that could stop it are set by no instruction in v1.0 or v4.0, and on-chip RAM is cleared at reset [code].
   *Caveat:* no indirect write to those bits was found, but one is not fully excluded; and it was not tried on a
   unit. [lemus-dev/lemus](https://github.com/lemus-dev/lemus/blob/808eb8c4a17daa7f8b06089e2448f827dd687f2c/machines/tr909/docs/research.md)
   repeats the service notes' line and did not test it.
3. **v4.0 ignores MIDI System Reset**, which the chart and the service notes list as received: it only echoes it.
   **v1.0 reboots on it**, a remote cold reset over MIDI [code].
4. **The documented factory-pattern reload (TRACK 1 + PATTERN 1 at power-on) does nothing on v4.0**: the loader is
   a bare return and its data area is erased. v1.0 has both [code].
5. **AN1 is read as the cartridge sense**, where the service notes list AN1 as unused [code].
6. **The SysEx bank dump does more than documented**: a dump includes the M-64C cartridge when the 909 is
   playing from it; blocks load singly and in any order; and the load mode stays open after one handshake
   [code, read once; that later blocks are accepted while running is inferred].
7. **No remote panel**: no message reads the display, LEDs or keys, and none injects a key [code].
8. **The bank byte layout, the cartridge handling and the tape format are decoded** (see
   [file-formats.md](file-formats.md)) [code, read once].
9. **v1.0 → v4.0**: 44 code regions differ, all in clock, transport and MIDI-out handling, plus the removed
   factory loader. Which change is bulletin 100236's fix for an F8 just after Start is **unverified**: two candidates
   fit [code; the effects inferred].

### Standing goals

| ID | Goal | State |
|---|---|---|
| G1 | Factory / test / service modes | **present, hardware only**: the test-cartridge hook (finding 1), two documented power-on keys (one a no-op on v4.0), and on v1.0 a reboot on System Reset. No self-test and no RAM check [code] |
| G2 | Remote panel: read the screen | **absent** [code] |
| G3 | Remote panel: inject a key | **absent**: received Start/Continue/Stop post transport requests only [code] |
| G4 | Anything else undocumented | **present**: the SysEx thru, the System Reset change, the AN1 cartridge sense, the dump details, the byte layouts, and the v1.0/v4.0 differences [code]. Details in [midi-undocumented.md](midi-undocumented.md#standing-goals) |

## Sources

[sources.md](sources.md). Provenance tags are explained in the [top-level README](../README.md#provenance).

## Compared with the TR-707 and TR-808

The three machines are compared row by row in
[compare-tr-707-808-909.md](../tr-707/compare-tr-707-808-909.md) (hardware generation, memory map, data model,
timing, MIDI, storage, service modes and remote panel). The other two folders are [TR-707](../tr-707/) and
[TR-808](../tr-808/).


# Roland TR-909: documented MIDI implementation

What Roland documents for the TR-909, restated in our own words. The last section gives where the code read of the
firmware differs. Addresses are hexadecimal, for v4.0 unless marked v1; nothing here was tried on a unit.

## Sources

- The service notes, first edition, 15 Jun 1984: the MIDI implementation (p.14–15) and the SysEx bank dump (p.16);
  the power-up defaults are notes 1 and 6 on p.15.
- The owner's manual (Dec 1983): MIDI (p.38), external instruments (p.37), specifications (p.39), and the MIDI
  implementation chart (PDF p.41).

Details and links in [sources.md](sources.md). Facts are paraphrased, not quoted.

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
| Z5 | power-on factory reload restores patterns | a no-op on v4.0 (see [boot-and-firmware.md](boot-and-firmware.md#power-on-keys-and-other-entries)) | code |


# Roland TR-909: undocumented MIDI

Everything the v1.0 and v4.0 firmware accepts or sends over MIDI that Roland's documents do not describe. All of it
was read from the code; **nothing here was tried on a unit**. Addresses are hexadecimal, for v4.0 unless marked v1.

## Summary

The 909's SysEx surface is small: the handshaked bank dump of the service notes and nothing else. There is no
device ID, no identity reply, and no parameter, panel or display access (opcodes `50`–`55` and `71` only;
`182F`–`18B3`) [code]. What is undocumented is how that dump and the MIDI thru behave:

- **Non-Roland SysEx passes through to MIDI OUT**, which the service notes say does not happen
  ([midi-documented.md](midi-documented.md#where-the-unit-differs-from-the-documents), R10) [code; an indirect write
  to the gate bits is not fully excluded].
- **An M-64C cartridge can be read out over MIDI**: start playing from it, then request a dump [code].
- **Blocks load singly, in any order or subset**, and **the load mode stays open** after one handshake, so later
  blocks can be written without another handshake [code; read once].
- **v1.0 reboots on MIDI System Reset**; v4.0 ignores it [code].

What it should let you do, untried [inferred]: back up an M-64C over MIDI, and patch single 256-byte pages of a
bank (a pattern group's steps, the track area, the pattern headers) without sending the whole bank. See
[file-formats.md](file-formats.md) for what each page holds.

## Messages

### The bank dump, beyond the documents

The documented message set is in [midi-documented.md](midi-documented.md#sysex-the-bank-dump). These are the
behaviours the documents leave out. They come from the read of the data model, which was not checked by a second
read.

| ID | Behaviour | Where | Tag |
|---|---|---|---|
| X9 | **The cartridge is dumped when the 909 plays from it.** The page sent is (`FF33` & F0) + n, and `FF33` keeps the cartridge bit (40), so a dump reads `6000`/`7000` instead of RAM | `18C7`–`18D0` | code |
| X10 | **Blocks load singly, in any order or subset**: the destination page comes from each block's own `4n` byte, and nothing counts the blocks | `193C`–`194A` | code |
| X11 | **The load mode stays open** after one `50`/`51` handshake (`FF67` bit 5 is cleared only by a later `51`). The `52` data handler (`1928`) has **no running/track-play/cartridge test at all** — those live only in the `50`/`51` handlers — so a block is written whatever the play state | `18AD`, `186D`–`1872`, `1928` | code; how easily a running state is reached mid-load is the open part (whether a block can arrive during playback) |
| X12 | After every received block the track-play loop re-selects the track and re-runs the track-end check, so track ends are repaired after each block | `1928`–`192F` → `0504` → `03D0` → `03D9` | code |
| X13 | A block is sent or received **entirely inside the serial interrupt, by polling**, with interrupts off, so the sequencer timer is deferred about 166 ms a block (519 bytes × 320 µs). The stall is **per block** — the sequencer runs between blocks — not one freeze for the whole bank. **Step key 1 (and only step key 1)** aborts the transfer and warm-restarts the firmware, polled on every byte in both directions (see [boot-and-firmware.md](boot-and-firmware.md#power-on-keys-and-other-entries), K6) | `199F`, `19B6`, `19C7`, `19E1`–`19FA` | code; the duration inferred |
| X14 | No identity request, no parameter or panel access, no display read: the dispatch knows opcodes `50`–`55` and `71` only, and everything else goes to the thru | `182F`–`18B3` | code |

### Thru and other receive details

| ID | Behaviour | Tag |
|---|---|---|
| U1 | **SysEx thru.** Every SysEx except the 909's own dump opcodes is re-sent to MIDI OUT from F0, including non-Roland SysEx; every channel message is merged too, accepted or not. The gate bits are set by no instruction and cleared at reset. Detail and addresses in [midi-documented.md](midi-documented.md#where-the-unit-differs-from-the-documents), R10 | code; an indirect write to the gate bits not fully excluded |
| U2 | **EXT INST notes are skipped while a thru message is being forwarded** (`134D`–`1354`) | code |
| U3 | **Mode CCs count only with value 0 and only on exactly the receive channel** (not the mono range); 7E with value 0 means M = 1 (`1787`–`17AE`) | code |
| U4 | **v1.0 only: System Reset (FF) is a remote cold reboot** (v1 `1783`–`178F` → `02CB`). v4.0 only echoes FF | code |
| U5 | A received DIN sync clock is also sent out as F8 (`00BC`) | code |

### Standing goals

| ID | Goal | State |
|---|---|---|
| G1 | Factory / self-test / service modes | **Present, hardware only.** The **test-cartridge hook** calls code in a ROM cartridge signed `96 69` at reset; it is undocumented and no MIDI path reaches it. Two documented power-on keys: TRACK 1 = version LED; TRACK 1 + PATTERN 1 = factory reload, **a no-op on v4.0**. **v1.0 only: MIDI System Reset reboots the unit** (U4). A key during a SysEx transfer warm-restarts it (X13). **No self-test, no RAM check, and no SysEx that sets a flag and reboots** [code]. Details in [boot-and-firmware.md](boot-and-firmware.md) |
| G2 | Remote panel: read the screen | **Absent.** No message returns display, LED or key state; the SysEx surface is the bank dump only (X14). The nearest thing is the dump itself, which reads the whole data model and even a cartridge (X9) [code] |
| G3 | Remote panel: inject a key | **Absent.** Keys are read only from `4000`. Received FA/FB/FC set request bits 3–5 of the event byte `FF21`, the same byte that carries the panel's START, STOP/CONT, SCALE and foot-switch edges, but on bits of their own: that is the ordinary transport, not key injection. No other route from MIDI to key events was seen in the serial interrupt (`162F`–`19C0`). Writing pattern data block by block (X10, X11) is the nearest thing to remote editing [code] |
| G4 | Anything else undocumented | **Present** [code]: the SysEx and channel-message thru (U1, contradicts SN p.15); v4.0 ignoring System Reset (contradicts the chart); AN1 as the cartridge sense (contradicts SN p.5, see [hardware.md](hardware.md#ports-and-analog-inputs)); the cartridge dump (X9); blocks in any order and the load mode left open (X10, X11); track ends re-checked after each block (X12); the bank byte layout and the tape format ([file-formats.md](file-formats.md)); SCALE clears the pattern's shuffle ([hardware.md](hardware.md#panel)); EXT notes skipped during thru (U2); the mode-CC rules (U3); the v1.0/v4.0 differences ([boot-and-firmware.md](boot-and-firmware.md#v10--v40-every-code-difference)). There is no USB |

## How it was found

- Both 8 KB images were disassembled as a µPD7810 (the CPU runs ROM-less in that mode) in Ghidra with the
  [aleph-void/Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare) UPD78XX processor module, and every
  instruction was cross-checked against a small independent µPD7810 disassembler written for this read from
  [MAME](https://github.com/mamedev/mame)'s opcode tables [code].
- The serial interrupt (`162F`; v1 `15DB`) was traced from its vector at `0028`: the status dispatch table at
  `1683`, the data-byte state table at `165A`, the mode-message handler, the real-time handlers, the thru ring
  (`FF80`–`FF9F`), and the SysEx opcode dispatch from `182F` [code].
- For the thru, every instruction in both images that writes bit 1 of `FF69` or bit 6 of `FF67` was searched for;
  none sets them, and on-chip RAM is cleared at reset (`02CD`–`02FB`). An indirect write (through a pointer) was
  not found, but is not fully excluded [code].
- The boot, test-hook and MIDI-receive findings, and the data-model read behind the dump details X9–X13, were each
  checked by a second, adversarial read against the listings, the ROM bytes and a render of the service notes' MIDI
  page.
- A small decoder written for this read decodes a bank, a `.syx` dump or a cartridge image into the layout in
  [file-formats.md](file-formats.md); run on the factory `.syx` shipped with the
  [DDV 909 Librarian](https://sites.google.com/ddv.com/ddv-909-librarian), all 16 block checksums come out good.
- µPD7810 pitfall, as general advice: most compare and bit-test instructions *skip the next instruction* when their
  condition holds, and a run of `MVI A` loads executes only the first; read every branch with that in mind.

## Open questions

| ID | Question | How to settle |
|---|---|---|
| Q1 | Confirm on a real 909 that SysEx is passed to MIDI OUT (U1). The firmware does (code), and that is all [lemus-dev/lemus](https://github.com/lemus-dev/lemus/blob/808eb8c4a17daa7f8b06089e2448f827dd687f2c/machines/tr909/docs/research.md) would show too if its host wrapper did not strip SysEx on both sides; only an untested step remains | send `F0 7D 00 F7` to a 909 and watch MIDI OUT, or feed SysEx straight to the emulator core, bypassing the wrapper |
| Q2 | A `52` data block has no play-state gate (X11), so it would be written during playback and stall it (X13) — but the `50` handshake that opens load mode requires the unit stopped, so a block can only arrive during playback if a Start lands between blocks. Does that happen? | emulator (it would stall a real unit's playback) |


# Roland TR-909: hardware

Addresses are hexadecimal, for v4.0 unless marked v1. "SN p.N" is a page of the service notes, "OM p.N" a printed
page of the owner's manual (details in [sources.md](sources.md)). No unit was examined.

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Voices | 11: BD, SD, LT, MT, HT, RS and HC are analog; closed/open hi-hat, crash and ride are 6-bit PCM | documented (SN p.4–5; OM p.39) |
| H2 | Sequencer | 2 banks × 3 pattern groups × 16 patterns, up to 16 steps, 4 scales; 4 tracks per bank sharing 896 measures | documented (OM p.12, p.15–17, p.24, p.39) |
| H3 | Outputs | mix L and R/mono, plus 10 individual outs; plugging one in takes that voice out of the mix | documented (OM p.32, p.39; SN p.12) |
| H4 | MIDI | 1 IN, 2 OUT | documented (OM p.39) |
| H5 | Sync | DIN sync **in only**; tape sync in and out (FSK); an RS trigger out (+14 V, 20 ms in the specifications, 18 ms in the OM text); a start/stop foot switch | documented (OM p.34–39; SN p.1, p.5) |
| H6 | Storage | battery RAM (2 × AA); tape SAVE/VERIFY/LOAD; the M-64C memory cartridge; the SysEx bank dump | documented (OM p.4, p.19–23, p.33; SN p.16) |
| H7 | Tempo | 37–290 BPM | documented (OM p.39, SN p.1) |
| H8 | Programmer | Atsushi Hoshiai wrote the program; the design team was Kikumoto, Oe and Hoshiai | reported ([Attack Magazine interview](https://www.attackmagazine.com/features/interview/atsushi-hoshiai-the-man-behind-the-tr-909/)) |

## Chips

| ID | Ref | Part | Role | Address | Tag |
|---|---|---|---|---|---|
| H9 | IC604 | NEC **µPD7811G** (`-033-036` in the parts list), 12.00 MHz crystal | main CPU. MODE0 and MODE1 are both pulled high, which selects external 64 KB with the internal ROM off, so it runs as a ROM-less µPD7810 | — | documented (SN p.2, p.8); mode table reported ([R-Massive RZ-1 article](https://zine.r-massive.com/?p=4597)); [MAME's driver](https://github.com/mamedev/mame/blob/782b0468f98d4a28175ad349afe0afdeeb1ff3d6/src/mame/roland/roland_tr909.cpp) models it as a µPD7810 |
| H10 | IC609 | M5M2764 EPROM or M5M2364 mask ROM, 8 KB | program | 0000–1FFF | documented (SN p.2, p.7, p.8) |
| H11 | IC608 | TC5565PL-15, 8 KB CMOS SRAM | pattern memory, battery-backed; its CE2 is on RESET | 2000–3FFF | documented (SN p.2, p.8) |
| H12 | IC606 | 74LS138 | decodes A13–A15 into 8 KB blocks: ROM, RAM, I/O, cartridge | — | documented (SN p.8) |
| H13 | IC610 / IC612, IC613 | 74LS244 / 2 × 74LS138 | key-matrix read / strobes for the voicing-board latches | 4000; 4001–400A | documented (SN p.4, p.8); addresses code |
| H14 | IC601 | HD14511 | driver for the 3-digit 7-segment display, latched by PB5 | port B | documented (SN p.5, p.8) |
| H15 | IC605 | PC-900 | MIDI IN opto-isolator | — | documented (SN p.2) |
| H16 | voicing IC1, IC10 | HD14174 | trigger latches | 4009, 400A | documented (SN p.4–5); addresses code |
| H17 | voicing IC2–IC9 | HD14174 + RM0621 resistor arrays | eight 6-bit accent DACs, each holding its level until next written (RS and HC share one, the cymbals share one) | 4001–4008 | documented (SN p.4–5, p.11); addresses code |
| H18 | voicing IC69, IC62, IC54 | HN61256P C43, C42, C44 (32 KB mask ROMs) | hi-hat, crash and ride PCM | (voice board, not on the CPU bus) | documented (SN p.2, p.11); ROM names as in [MAME's driver](https://github.com/mamedev/mame/blob/782b0468f98d4a28175ad349afe0afdeeb1ff3d6/src/mame/roland/roland_tr909.cpp) |
| H19 | M-64C | 4 × TC5517 (2 KB each) = 8 KB, lithium cell, protect switch | memory cartridge | 6000–7FFF | documented (SN p.13; M-16C/M-64C sheet); address code |

## Memory map

Found from the service notes' decoder (SN p.8) and the code's accesses; the I/O roles were cross-checked with
[MAME's driver](https://github.com/mamedev/mame/blob/782b0468f98d4a28175ad349afe0afdeeb1ff3d6/src/mame/roland/roland_tr909.cpp).

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | 0000–1FFF | program ROM (8 KB). Reset vector `JMP 02CD` (v1 `02CB`). The serial interrupt vector `0028` → `162F`; the A/D interrupt vector `0020` counts down to the panel scan | documented (SN p.8); code |
| A2 | 2000–2FFF, 3000–3FFF | battery SRAM: **Bank I and Bank II**, 4 KB each, the same layout (see [file-formats.md](file-formats.md)) | documented (SN p.8); the split code (`FF33`) |
| A3 | 4000 | read: the key row selected by PA0–PA4. The firmware reads keys only here | code; [MAME](https://github.com/mamedev/mame/blob/782b0468f98d4a28175ad349afe0afdeeb1ff3d6/src/mame/roland/roland_tr909.cpp) agrees |
| A4 | 4001–4008 | write: the eight accent-DAC latches | code (the firmware's writes); which DAC is which voice reported ([MAME](https://github.com/mamedev/mame/blob/782b0468f98d4a28175ad349afe0afdeeb1ff3d6/src/mame/roland/roland_tr909.cpp), [lemus-dev/lemus](https://github.com/lemus-dev/lemus/tree/808eb8c4a17daa7f8b06089e2448f827dd687f2c/machines/tr909)) |
| A5 | 4009, 400A | write: trigger latches 1 and 2 | code |
| A6 | 6000–6FFF, 7000–7FFF | M-64C cartridge Bank I and Bank II, each a byte-for-byte bank image | code (`11A5`–`11AA`, a block copy of 1000h bytes) |
| A7 | 8000–FEFF | not decoded (the decoder's outputs Y4–Y7 are unused) | inferred from SN p.8 |
| A8 | FF00–FFFF | on-chip RAM. Reset sets V = FF in both register banks, so every `V`-relative operand addresses FFxx | code (`02CD`–`02D0`) |

Every voice write goes through an image in on-chip RAM: once per panel scan one block move copies `FF00`–`FF09` to
`4001`–`400A` (`02B4`–`02BD`) [code].

### Ports and analog inputs

The port roles are from SN p.5 [documented]; the last column says what the firmware does with each [code].

| ID | Pin | Documented role | What the code does |
|---|---|---|---|
| P1 | PA0–PA4, PB0–PB4 | key rows; LED scan | panel scan `012B`; LED/digit phases `01B3`–`02CC` |
| P2 | PB5 | 7-segment latch | |
| P3 | PB6–PB7 | tape data out (a 2-bit DAC) | tape writer `1D5F` |
| P4 | PC0 / PC1 | MIDI TxD / RxD | serial interrupt `162F` |
| P5 | PC2 | foot switch | its edge goes into `FF21` bit 2 |
| P6 | PC3 | tape data in | the tape reader polls its edges |
| P7 | PC4 | tape sync out | timer tones (T1 below) |
| P8 | PC5 / PC6 | DIN Start/Stop / Continue | polled in DIN mode: PC5 = Start/Stop (low = run, high = stop), PC6 = Continue (`135E`, `1365`, `12E2`; v1 `131B`, `1322`, `12BD`) |
| P9 | INT1 | DIN clock | `00BC`: sends F8, then runs the clock tick `17F8` |
| P10 | INT2 | (not listed) | tape sync in, an edge timer at `00C5` |
| P11 | AN0 | TEMPO pot | filtered into the tempo value v (T2) |
| P12 | AN1 | **unused (SN p.5)** | **cartridge sense: CR1 < 40h means a cartridge is present** (`034A`, `04CE`, `116A`). **The code contradicts the document.** [MAME's driver](https://github.com/mamedev/mame/blob/782b0468f98d4a28175ad349afe0afdeeb1ff3d6/src/mame/roland/roland_tr909.cpp) also has AN1 as a cartridge-sense to-do |
| P13 | AN3 | TOTAL ACCENT pot | TA = CR3 >> 3 (V5) |
| P14 | AN2, AN4–AN7 | unused | CR2 is never read |

### On-chip RAM variables (selected)

All code. The names are ours, or follow [lemus-dev/lemus](https://github.com/lemus-dev/lemus/blob/808eb8c4a17daa7f8b06089e2448f827dd687f2c/machines/tr909/docs/firmware.md) (reported).

| ID | Address | Use |
|---|---|---|
| I1 | FF00–FF07, FF08/FF09 | DAC image; trigger images (`FF09` bit 3 = closed/open hi-hat select) |
| I2 | FF21 | key/transport event byte. Panel edges: bit 1 SCALE, bit 2 foot switch, bit 6 STOP/CONT, bit 7 START (suppressed while a modifier is held). MIDI requests: bit 3 FA, bit 4 FB, bit 5 FC |
| I3 | FF22 | raw key row 3 (TRACK 1 = bit 1, PATTERN 1 = bit 5; bit names as in [MAME](https://github.com/mamedev/mame/blob/782b0468f98d4a28175ad349afe0afdeeb1ff3d6/src/mame/roland/roland_tr909.cpp), reported) |
| I4 | FF33, FF34 | `bank_page`, the high address byte of every pattern/track access; the pattern group |
| I5 | FF3C, FF41, FF66 bit 2, FF74 | MIDI transmit channel, receive channel, omni-off bit, mono channel count |
| I6 | FF4B, FFD0 | slots for real-time bytes waiting for MIDI OUT (`FFD0` is v4.0 only) |
| I7 | FF4C–FF4E, FF80–FF9F | thru ring pointers and buffer. `FF4F`/`FF50` point at the transmit buffer |
| I8 | FF5A, FF5B, FF5C, FF60 | A/D-interrupt countdown (panel scan every 10th); clock phase; flam counter; ticks per step − 1 |
| I9 | FF63 | mode in the high nibble (80 track play, 40 track write, 20 pattern play, 10 pattern write); sync in the low bits (bit 0 MIDI, bit 1 DIN) |
| I10 | FF67 | bit 4 dump being sent, bit 5 load mode open, **bit 6 SysEx-thru bypass (nothing sets it)**, bit 7 tape-write cell wait |
| I11 | FF69 | bit 0 a thru message is being forwarded, **bit 1 thru gate (nothing sets it)**, bit 7 checksum of the received block good |
| I12 | FF6A, FF6B | LED scan phase; MIDI receive state |
| I13 | FF73, FF7D/FF7E | SysEx block counter; tape file number (BCD) |
| I14 | FFD1, FFD2 | v4.0 only: sequencer tick counter; tick phase at stop |

## Panel

- The panel has 16 main (step) keys with LEDs, mode, track, pattern-group, bank, shift and function keys, a
  3-digit 7-segment display and per-voice knobs [documented, OM p.8–10]. The keys are a 5-row matrix scanned on
  PA0–PA4 and read at `4000` [documented, SN p.5, p.8].
- The panel and voice scan runs on every 10th A/D interrupt (`FF5A` counts 9 to 0; `0020`–`0023`, `0131`), with
  the A/D interrupt masked during it (`01A9`–`02C8`) [code]. [lemus-dev/lemus](https://github.com/lemus-dev/lemus/tree/808eb8c4a17daa7f8b06089e2448f827dd687f2c/machines/tr909)
  and [MAME](https://github.com/mamedev/mame/blob/782b0468f98d4a28175ad349afe0afdeeb1ff3d6/src/mame/roland/roland_tr909.cpp)
  give the A/D interrupt period as 192 µs [reported], which makes a **1.92 ms scan** [inferred].
- The scan ends in a five-way dispatch on `FF6A`, one branch per LED-column/digit phase (`01B3`–`02CC`) [code].
- Pressing SCALE sets the last step to 16 (12 for the triplet scales) **and clears the pattern's shuffle**
  (`0AAD`–`0AC4`); the owner's manual does not mention the shuffle part [code].
- In SHUFFLE/FLAM, key 8 does nothing [code].
- SHIFT + keys 12–16 are INS, DEL, SAVE, VERIFY and LOAD (table `0FEA`) [code].

## Voices and timing

Read once (the data-model and timing read, no second reader).

### Sequencer and voice timing

| ID | Quantity | Fact | Where | Tag |
|---|---|---|---|---|
| V1 | Resolution | **48 ppqn**: a 16th is 12 ticks, a 32nd 6, an 8th triplet 16, a 16th triplet 8 | `0908`–`094B` | code |
| V2 | Scan | the panel and voice scan runs every 1.92 ms | `0020`–`0023`, `0131` | code; the A/D period reported (see Panel) |
| V3 | Trigger groups | group A (BD, SD, LT, MT) goes out on the scans after key rows 2/3 are read; group B (HT, RS, HC, HH, crash, ride) on the row-4 scans, alternately (`FF64` bit 7) | `013F`–`0176`, `0222`–`02B1` | code |
| V4 | Trigger pulse | triggers are latched by the scan's block move and cleared in the image at once, so **each lasts one scan (about 1.92 ms)**. The DACs hold their level, as does the closed/open hat select. Agrees with SN p.5 (a 2 ms trigger) | `02B4`–`02C1` | code; documented |
| V5 | Accent | TA = CR3 >> 3 (0–31) on TOTAL ACCENT steps, else 0. DAC byte = table[(base + TA) >> 1], with fixed bases per voice class: BD–HT 32h normal / 50h accent, RS and HC 50h, from the first table; closed hat 32h/50h and open hat, crash, ride 40h from the second. The first table has a dip, so **an accented BD–HT step with TA at 6–7 comes out softer than at TA 0** | `0962`–`096E`, `121D`–`1223`, `025E`–`02B1`; tables at `1F80`/`1FC0`, identical in v1.0 and v4.0 | code; the dip's effect computed from the tables (inferred) |
| V6 | Shuffle | 16th: even steps last 12 + s ticks, odd steps 12 − s. 32nd: (12 + s) >> 1 and 12 minus that, so settings 1/2, 3/4 and 5/6 give the same result. No shuffle on triplets. With an odd step count, the even-indexed last step is not lengthened. Agrees with OM p.26 | `0927`–`094B` | code |
| V7 | Flam | a step sets `FF5C` = f + 5, and only group-B scans count it down. The BD–MT main note fires on the first group-A scan after it reaches 0 (f + 4 or f + 5 group periods after the grace note, by phase); HT on the group-B scan where it passes below 0 (f + 5). The grace note is at normal level, the main note at accent level. **The interval does not depend on tempo.** With a two-scan group period (about 3.84 ms) that is about 15–50 ms. Agrees with OM p.26 | `0997`–`099B`, `0226`–`024C`, `09B1` | code; the ms range inferred. [lemus-dev/lemus](https://github.com/lemus-dev/lemus/blob/808eb8c4a17daa7f8b06089e2448f827dd687f2c/machines/tr909/docs/research.md) reports 20–49 ms on a real unit (reported) |

### Sync

| ID | Item | Fact | Tag |
|---|---|---|---|
| T1 | Tempo modes | INT → MIDI → DIN, cycled with SHIFT + TEMPO MODE; powers up in INT. The manual says that in MIDI or DIN mode only the external source starts and stops it. In the code the panel still works: in DIN mode, and in MIDI mode on v1.0, START arms the unit and it runs as soon as clocks come; in MIDI mode on v4.0 START waits for a received Start or Continue; STOP/CONT stops it in every mode | documented (OM p.34–35); code |
| T2 | Internal tempo | one tick lasts ETM1 = floor(1099138 / B) µs, where B = 32 + floor(225 v / 256) and v is the filtered TEMPO A/D value, 1–254. That gives **36.39–290.02 BPM**; the display shows v + 36 (37–290). A recalled tempo memory clamps 0 → 1 and FF → FE (`1432`–`144C`, `13FC`–`1431`, `146C`–`1476`, `03FE`–`0404`) | code; the BPM range computed from the formula (inferred); agrees with OM p.39 |
| T3 | MIDI clock in | each F8 gives **two sequencer ticks**: one at once and one half the measured clock interval later. The first clock after Start reuses the stored half-period; when behind, a quarter interval is used to catch up. So 24 ppqn in, 48 inside (`17F8`–`1827`, `010B`–`0129`) | code; [lemus-dev/lemus](https://github.com/lemus-dev/lemus/blob/808eb8c4a17daa7f8b06089e2448f827dd687f2c/machines/tr909/docs/research.md) describes the same (reported) |
| T4 | DIN sync | input only. The DIN clock (INT1) runs the same two-ticks-per-clock routine, so **24 ppqn**; the documents give no rate. (`00BC`–`00C0`). Start/Stop (PC5) and Continue (PC6) are polled by the main loop, not by an interrupt (`135E`, `1365`, `12E2`) | documented (OM p.39, SN p.5); code; the rate inferred |
| T5 | Tape sync out | alternates 1202 Hz and 2404 Hz at every tick while running; 1202 Hz when stopped (v4.0 resets it at the stop tick) (`12D4`–`12DA`, `12C4`). Agrees with SN p.6 (1200/2400 Hz, a change every 1/48 quarter note) | code; documented |
| T6 | Tape sync in | INT2 edge timer. State 0 waits for a period of 256–511 µs, state 1 for one over 680 µs; **each frequency change is one tick** (`00C5`–`00F4`). Agrees with SN p.6 | code; documented |
| T7 | Song position | each measure counts (last step + 1) × {6, 3, 8, 4} / 6 sixteenths by scale, with the remainder carried (`1B4B`–`1B79`, table `1B53`). A position inside a measure is located to the 16th (`1AD1`–`1AFA`) | code |

### Voice architecture

From the service notes (SN p.4–6, p.11) [documented].

| ID | Voice | How it is made |
|---|---|---|
| N1 | BD | VCO with a pitch-sweep CV, waveshaper, VCA; the click from a pulse plus low-passed noise |
| N2 | SD | two VCOs reset by the trigger with a short pitch bend; "snappy" is filtered noise through a VCA |
| N3 | LT / MT / HT | three synced VCOs each, waveshaping, a shared tom-noise VCA |
| N4 | RS, HC | RS: three band-pass filters and a clipper; HC: band-passed noise with a multi-hit envelope plus a tail |
| N5 | HH | PCM from C43 through a 6-bit DAC, then an analog VCA and low-pass. One ROM holds both sounds: open plays from 0000, closed from 6000 (the play lengths inferred from SN p.5's table) |
| N6 | Crash, ride | PCM from C42/C44 through a 6-bit DAC. The envelope is rebuilt from the ROM **address** through a second DAC and VCA. Tune changes the sample clock |
| N7 | Noise | one shared 32-stage shift-register source |

## Sources

The service notes (first edition, 15 Jun 1984) for the chips, decoder and port roles; the owner's manual for the
specifications; the code read of v4.0 and v1.0 for addresses and behaviour;
[MAME's TR-909 driver](https://github.com/mamedev/mame/blob/782b0468f98d4a28175ad349afe0afdeeb1ff3d6/src/mame/roland/roland_tr909.cpp)
and [lemus-dev/lemus](https://github.com/lemus-dev/lemus/tree/808eb8c4a17daa7f8b06089e2448f827dd687f2c/machines/tr909)
for cross-checks. See [sources.md](sources.md).


# Roland TR-909: boot and firmware

Addresses are hexadecimal, for v4.0 unless marked v1. No unit was examined.

## Firmware images

The program is one 8 KB ROM at IC609: an M5M2764 EPROM or an M5M2364 mask ROM, mapped at `0000`–`1FFF`
[documented, SN p.2, p.7, p.8]. A new version is a new chip (see [Firmware update](#firmware-update)).

### Versions

| ID | Version | Fact | Tag |
|---|---|---|---|
| E1 | group A, "Revision 0" | a 2764 EPROM with no version on the label, early serial numbers. Has a bug in track 4 that needs a key sequence to clear (K3) | documented (SN p.7) |
| E2 | group B, "Ver. 1" | a 2764 labelled Ver. 1, or the 2364 mask ROM, in later units; the same program in both | documented (SN p.7) |
| E3 | "Ver. 2" | SN p.7 describes a software revision 2 that cures falling behind after STOP then CONTINUE on MIDI clock, available from the factory. **No Ver. 2 image is known.** The SN's table calls group B "Ver. 1" while its text calls the fix Ver. 2 | documented (SN p.7) |
| E4 | **v1.0** | the image read here (8,192 bytes; hashes in [sources.md](sources.md)). Holds the factory-pattern loader and its data | code |
| E5 | **v4.0** | Roland Service Information **No. 100236** (6 Feb 1985): PROM Ver 1.0 → Ver 4.0, because the 909 occasionally misread an F8 arriving about 1 ms after Start (as an MPU-401 sends it). The image read here; two independent dumps are byte-identical | documented (bulletin 100236); code |
| E6 | "v5" (aftermarket) | the Revolution 909 replacement board (2024) carries new firmware and keeps v1/v4 selectable | reported ([Addictive Instruments](https://addictiveinstruments.fr/en/kits/1-revolution909.html)) |

## Boot sequence

### Reset sequence (v4.0 `02CD`; v1 `02CB`)

| ID | Step | Where | Tag |
|---|---|---|---|
| B1 | V = FF in both register banks, SP = FFFF, MM = 08; PA, PB, PF, MA, MB and ANM cleared; port C = FF; on-chip RAM `FF00`–`FFFF` cleared; **`2FFE`/`2FFF` and `3FFE`/`3FFF` zeroed** (nothing reads them) | `02CD`–`02FB` | code |
| B2 | about 0.6 s delay, then receive channel = 10, transmit channel = 11, mono count = 1; omni is on because the RAM clear left its bit at 0. These are the documented power-up defaults (SN p.15 notes 1 and 6) | `1509`, `02FF`–`0307` | code; documented |
| B3 | ring pointers, LED phase and other variables set up. **`0308` is also a warm-restart entry**, reached when a SysEx transfer is aborted by a key (K6) | `0308`–`031E` | code |
| B4 | timers, serial, A/D and interrupt masks set; the three display digits blanked | `0321`–`0345`, `0348` | code |
| B5 | **test-cartridge hook** (K4) | `034A`–`0369` (v1 `0348`–`0367`) | code |
| B6 | power-on keys (K1, K2) | `037F`–`038E` (v1 `037D`–`038C`) | code |
| B7 | **interrupted track edit**: one flag byte, `2FEF`, holds 5A (a Bank I edit was cut off) or A5 (Bank II). If set, the two edit pointers (`2FE6`, `2FF6`) are range-checked against the bank and the edit is finished (`108C`). `3FEF` is never read | `0395`–`03B8`; flag written `05DC`–`05E2`, cleared `10A1` | code |
| B8 | every track end of both banks is checked and clamped (`102F`), then the unit enters track play in **Bank I (`20`)**, the documented default (see the note below) | `03BB`–`03D9`, `0A10` | code; documented |

- **No checksum or signature of battery RAM** in the boot path `02CD`–`03D0` [code]. The rest of the image was not
  searched for one.
- **Reading the bank choice in the listing.** The cold path sets Bank II to clamp it, then does `CALF 0A10`. `0A10` holds two
  loads in a row, `MVI A,0x20` and `MVI A,0x30`, and the µPD7810 carries out only the first of a run of `MVI A`. So a call to
  `0A10` selects Bank I (`20`) and a call to `0A12` selects Bank II (`30`). Read without that rule, the listing looks as if it
  ended in Bank II. Both images also come up in Bank I when run in a simple CPU model [code].
- The MIDI channels, omni/mono, the sync mode, the selected bank and the mode are **not** kept in battery RAM;
  they reset at every power-on [code; agrees with SN p.15].

### Power-on keys and other entries

| ID | Entry | Documented | What the code does | Tag |
|---|---|---|---|---|
| K1 | hold **TRACK 1 + PATTERN 1** at power-on | reload the factory patterns into Bank I (SN p.7; Roland's [support article](https://support.roland.com/hc/en-us/articles/201937699-TR-909-How-to-Restore-the-Factory-Settings) says the same, reported) | fires only when the key row reads exactly those two keys, so any other key on that row (CLEAR, TRACK 2–4, PATTERN 2–3) defeats it. **v1.0 calls the factory loader (`1F2E`): it clears `2000`–`2FFF` and copies the factory bank from ROM. v4.0 calls `1DF4`, a bare `RET`, and its factory data area is erased (FF): the documented reload does nothing on v4.0** | documented; code |
| K2 | hold **TRACK 1** at power-on | version check: main key 2's LED blinks on a Ver. 2 ROM (SN p.7) | blinks a step LED, about once a beat, for as long as TRACK 1 is held: **step 1 on v1.0, step 4 on v4.0** (`0387`–`038E`, v1 `0388`). That key N means version N is inferred | documented; code; inferred |
| K3 | SHIFT + TRACK 4, ENTER, TRACK 4, SHIFT + BANK II, SHIFT + TRACK 4, ENTER | put a measure into track 4 of both banks: Roland's workaround for the Revision 0 bug, which needs an empty track 4 (SN p.7) | on v1.0 and v4.0, ENTER in track write stores the chosen pattern as the measure shown (`0DCF`); nothing else is initialised. The Revision 0 image has not been seen | documented; code |
| K4 | **test cartridge** (hardware) | **none**: neither document has a test, diagnostic or adjustment procedure | at reset the code runs `CALL 6000` before the rest of the init when three things hold: AN1 says a cartridge is present (CR1 < 40h); `7FFE`/`7FFF` read **`96 69`**; and FF written to `6000` does not read back, so the cartridge is ROM, not RAM. On return it resumes at `037F`, skipping the voice-latch init and a delay (`034A`–`0369`). An M-64C, being RAM, can never trigger it | code; the M-64C point inferred from the write test. [lemus-dev/lemus](https://github.com/lemus-dev/lemus/blob/808eb8c4a17daa7f8b06089e2448f827dd687f2c/machines/tr909/docs/research.md) also calls it a test cartridge (reported). No such cartridge is known |
| K5 | **MIDI System Reset `FF`, v1.0 only** | the chart and SN p.15 list System Reset as received | **v1.0** (`1783`–`178F`): passes FF on, finishes any track edit (`1079`) and jumps to the cold reset `02CB`: a remote reboot over MIDI. **v4.0: the dispatch entry only echoes FF** | documented; code |
| K6 | **step key 1** during a SysEx block transfer | — | the polling loop strobes the keys; during a transfer the key-matrix column is held to the step-1–8 row and `19F1` tests bit 0 only, so **only step key 1** aborts. It re-initialises from `0308` without clearing on-chip RAM (a warm restart), discarding the stacked context (`19E1`–`19FA`). Polled on every byte in both directions, so it aborts a dump-out as well as a load-in; it sends no abort/error message, so the host sees the transfer die mid-stream | code |

No SysEx sets a flag and reboots, and no MIDI path reaches K1, K2 or K4 [code: the whole SysEx dispatch].

### Test-cartridge hook, as a boot path

The hook runs code from outside the program ROM [code]. What it needs from a cartridge, from the code:

| ID | Condition | Tag |
|---|---|---|
| W1 | the cartridge-sense input AN1 reads below 40h (a cartridge is plugged in) | code |
| W2 | the bytes at `7FFE`, `7FFF` (the last two of the window) are `96`, `69` | code |
| W3 | `6000` is not writable (FF written, read back differs), i.e. ROM | code |
| W4 | code at `6000` is entered by `CALL` after the timer, serial and A/D setup (B4), and its return resumes the boot at `037F` | code |

Bytes `FFE`/`FFF` of both RAM banks are cleared at every reset and on tape entry, and a cartridge SAVE copies a RAM
bank into the window. One reading of the clear is that it keeps a cartridge saved from RAM from ever carrying the
`96 69` signature at `7FFE`; but that protection is redundant — the write-back test (W3) already rejects any
writable (RAM) cartridge whatever is at `7FFE`, and an M-64C SAVE target is necessarily RAM. So the clear looks
more like leftover or defensive zeroing than a signature defence [inferred; Q3].

## Firmware update

No update path was found in the firmware: Roland's updates (Ver. 2 ROMs from the factory, and bulletin 100236
for v1.0 → v4.0) replace the IC609 chip [documented]. Recovery is the same, fitting a known-good ROM [inferred].
The documented factory reload (K1) only works on images that keep the loader, which v4.0 does not [code].

### v1.0 → v4.0, every code difference

The images differ in 7,715 of 8,192 byte positions, mostly from relocation. At instruction level **44 regions
differ**. The panel scan, step/accent/flam/shuffle, the tempo formula, tape, cartridge, SysEx, track editing and all
tables are instruction-for-instruction the same, and **no constant changed inside matching code** (an
instruction-level diff written for this read). The changes are read from code; their effects are inferred unless a
row says otherwise. Each was given a second, adversarial read for this write-up.

| ID | Change (v1.0 → v4.0) | Effect | Tag |
|---|---|---|---|
| Y1 | **ticks counted, not flagged.** v1.0's tick sets a flag that the main loop consumes once a pass; v4.0 increments a counter (`FFD1`) that the main loop decrements (v1 `12B9`, `12F2`–`12F6` → v4 `12D1`, `1313`–`133A`) | v1.0 loses a tick whenever two arrive between passes, so it falls behind. This fits reports of v1.0 drifting when slaved ([lemus-dev/lemus research notes](https://github.com/lemus-dev/lemus/blob/808eb8c4a17daa7f8b06089e2448f827dd687f2c/machines/tr909/docs/research.md), reported) | code; inferred |
| Y2 | **FA/FB arm the clock inside the receive interrupt** in MIDI sync: v4.0 adds a new call site `17DA` (the arm block `17D3`–`17E2` restarts the external counter, ETM1 = FFFF, `FF5B` = FF), guarded by the external-sync flag. v1.0 has **no** arm call in its serial interrupt — it only posts a START request (v1 `1771`–`1778`) and arms later in the main loop | an F8 arriving about 1 ms after FA could reach the clock code before v1.0 had armed it — the bulletin-100236 window | code; inferred |
| Y3 | **a second real-time transmit slot** (`FFD0`). v1.0's single slot `FF4B` was overwritten by the next byte, and a received F8 in MIDI sync went straight into it (v1 `15EE`–`15F5` → v4 `0D08`, `15A7`–`15C5`, `1647`) | FA/FB/FC followed closely by F8 are no longer lost from MIDI OUT | code; inferred |
| Y4 | **stop rewritten.** v4.0 records the tick phase (`FFD2`), runs out the remaining ticks, keeps pending START/CONTINUE requests (v1.0 `12DF` wipes the whole request byte; v4.0 `131A` keeps bits 3:4), waits for the running flag to drop, returns tape sync to 1202 Hz and sends FC at the stop tick (`12BA`–`12DC`, `12F7`–`1334`, `131A`, `17E4`–`17F6`) | STOP then CONTINUE in quick succession is honoured, and the stop lands on the clock phase. This fits SN p.7's Ver. 2 fix (E3) | code; inferred |
| Y5 | the internal tempo tick queues F8 before the step, and sends none while a stop is pending (`00F4`–`00FE`) | F8 goes out ahead of the step it clocks | code; inferred |
| Y6 | a receive-channel change from the panel resets the mono channel count to 1 (`0488`) | after a received MONO M, v1.0 kept answering M channels from the new channel | code; inferred |
| Y7 | track write clears `FF67` bits 1:0 (`05AE`); track end posts a counted stop instead of STOP + START key flags (`13E3`, v1 `13A8`) | stale edit flags cleared | code; inferred |
| Y8 | version LED: step 1 → step 4 (`038A`) | K2 | code |
| Y9 | **factory loader and data removed** (`1DF4` is `RET`; `1DF5`–`1F7F` all FF) | K1 does nothing on v4.0 | code |
| Y10 | **System Reset handler removed** (dispatch entry F: v1 `1783` → v4 `16F1`) | K5 | code |

**Bulletin 100236's fix is Y2** (by static read; to confirm on an emulator). The bulletin's fault is receive-side
— the 909 misreading an F8 that arrives ~1 ms after Start. Y3 is transmit-only (its slots feed only MIDI OUT), so
it cannot change the 909's own clock locking and is ruled out. Y2 fits: v4.0 adds an arm call *inside* the FA/FB
receive interrupt (`17DA`) that v1.0 lacks entirely, closing the window between the FA interrupt and v1.0's later
main-loop arm. Tick counting (Y1) co-shipped as a general robustness change. It is a code-to-prose match, not
proof; running v1.0 and v4.0 on an emulator with FA then F8 at +1 ms would confirm it. The Ver. 2 STOP/CONTINUE
fix (E3) is Y4; with no Ver. 2 or Ver. 3 image, which change first shipped in which release cannot be told.

## Open questions

| ID | Question | How to settle |
|---|---|---|
| Q1 | Confirm the static read that bulletin 100236's fix is Y2 (not Y3) and the Ver. 2 fix is Y4 | run both ROMs on an emulator of the board in external MIDI sync with FA then F8 at +1 ms, and compare first-beat lock |
| Q3 | Why are `FFE`/`FFF` of both banks cleared at every reset when nothing reads them? The signature-defence reading is weak (W3 already blocks a RAM cartridge), so this leans leftover/defensive; deciding it needs the older "Revision 0" image to see whether it reads those bytes | read the Revision 0 (group A) image if one surfaces |
| Q4 | Confirm the inferred timing effects: lost ticks (Y1), the mono-count reset (Y6) | emulator, both ROMs |
| Q5 | The µPD7811 suffix: the service notes give `-033-036`, [MAME's driver](https://github.com/mamedev/mame/blob/782b0468f98d4a28175ad349afe0afdeeb1ff3d6/src/mame/roland/roland_tr909.cpp) `037` | board photos |
| Q6 | What a test cartridge ran (K4): none is known | a surviving factory cartridge, or a service contact |


# Roland TR-909: file and filesystem formats

The firmware image is in [boot-and-firmware.md](boot-and-firmware.md); how a bank travels over MIDI is in
[midi-documented.md](midi-documented.md#sysex-the-bank-dump) and [midi-undocumented.md](midi-undocumented.md). This
file is the data itself. Addresses are hexadecimal, for v4.0 unless marked v1.

Everything below comes from the data-model read, which was given a second, adversarial read for this write-up; no
layout was checked against a real unit's memory.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| S1 | battery SRAM, 8 KB (2 × AA) | two 4,096-byte banks: Bank I at `2000`, Bank II at `3000`, the same layout | the panel; the SysEx bank dump; tape | documented (SN p.8); code |
| S2 | M-64C cartridge, 8 KB RAM, lithium cell, protect switch | two banks: cartridge Bank I at `6000`, Bank II at `7000`, each a byte-for-byte image of a RAM bank; **played in place** | the panel (SAVE/LOAD); the SysEx dump when playing from it | documented (SN p.13; M-16C/M-64C sheet); code |
| S3 | cassette tape | one RAM bank per file | SAVE / VERIFY / LOAD | documented (OM p.19–23); code |
| S4 | SysEx | one bank as 16 blocks | [midi-documented.md](midi-documented.md#sysex-the-bank-dump) | documented (SN p.16); code |

## Formats

### Bank layout (battery RAM and cartridge)

A bank is 4,096 bytes. **`FF33` (`bank_page`) is the high address byte of every pattern and track access**: 20 for
Bank I, 30 for Bank II, plus 40 for the cartridge, plus 04 × group, plus 02 for the EXT INST rows
(`0A14`–`0A1A`, `0BBD`, `04D3`, `0C3F`) [code]. That is why the 909 can play a cartridge in place.
Offsets are within the bank; g = group 0–2, p = pattern 0–15, s = step 0–15, t = track 0–3.

| ID | Offset | Contents | Where | Tag |
|---|---|---|---|---|
| M1 | 000 + 400g + 10p + s | BD bits 1:0, SD 3:2, LT 5:4, MT 7:6. Per voice: the high bit is a normal hit, the low bit an accented hit, both set = flam | `1216`–`122C`, `09B1`–`09C2` | code |
| M2 | 100 + 400g + 10p + s | HT bits 1:0 (same coding, with flam); RS bit 2; HC bit 3; hi-hat bits 5:4 (20 closed, 10 closed accent, 30 open); crash bit 6; ride bit 7. Only BD–HT can flam | `025E`–`02A1`, `0989` | code |
| M3 | 200 / 300 + 400g + 10p + s | EXT INST 1–8 (MIDI notes 36–43) / 9–16 (notes 44–51), one bit each | `0B19`, `0B28` | code |
| M4 | C00 + 100g + 10p + s | bit 0 TOTAL ACCENT, bit 1 EXT INST accent | `0962`–`097C`, `076B`–`0773` | code |
| M5 | C00–F7F | **896 track measures, one byte each, sharing bytes with M4**: bits 7:4 pattern, bits 3:2 group, bits 1:0 the step's accent bits, which every track write and block move keeps. A stored group value of 3 is normalised to internal group 0 (`0DF9`: isolate the group field, and if it is 3 force it to 0) | `0DCF`–`0DDE`, `0DF9`, `0F25`, `0F00`–`0F09` | code |
| M6 | F80 + 8p + 2g | pattern header, 2 bytes. Byte 0: bit 7 chained to the next pattern, bits 5:4 scale (0 16th, 1 32nd, 2 8th triplet, 3 16th triplet), bits 3:0 last step − 1. Byte 1: bits 6:4 flam f (key 9 + f), bits 2:0 shuffle s (key 1 + s). CLEAR writes `0F 40` | `006C`–`007C`, `09E8`–`0A07`, `0CF0`–`0CF5`, `0D15` | code |
| M7 | F86 + 10t | track t's end: the 16-bit little-endian bank offset of its last measure (high nibble stored as 0) | `0DB9`–`0DCE`, `0DA4` | code |
| M8 | F8E + 10t | track t's tempo memory (v, 1–254; see [hardware.md](hardware.md#sync), T2) | `04B4`–`04BB`, `03F7`–`0414` | code |
| M9 | FE6/FE7, FF6/FF7, FEF | **Bank I only, global**: the current measure (absolute, e.g. 2C00); the second edit pointer; the interrupted-track-edit flag (5A / A5) | `101D`/`1026`, `05DC`, `10A1` | code |
| M10 | FFE/FFF | cleared at every reset in both banks and on tape entry; never read for any decision (only copied wholesale by a bank LOAD, a SysEx block-F or a tape save). Why they are cleared: see [boot-and-firmware.md](boot-and-firmware.md#open-questions) Q3 | `02F2`–`02FB`, `1B84` | code |
| M11 | other spares | no fixed-address access found: F8F, F9F, …, FC6–FDF, FEE, and FE6–FF7 in Bank II | a search of the image's fixed-address accesses | code |

- M7–M9 live in the two spare bytes of each 8-byte header record (F80 + 8p + 6/7) [code].
- **Tracks** are contiguous from C00. Track t + 1 starts after track t's end, and an empty track's end is its
  start − 1 (`0F2E`–`0F48`). Every track end is clamped at power-on and whenever track play is entered
  (`102F`–`1054`) [code].
- The boot path (`02CD`–`03D0`) checks **no checksum or signature** of the bank; the rest of the image was not
  searched for one [code].
- The owner's manual agrees in substance: 48 patterns per bank, 896 measures per bank, one tempo per track and EXT
  INST per pattern (OM p.12–17, p.32, p.37) [documented]. The byte layout is undocumented.
- [lemus-dev/lemus](https://github.com/lemus-dev/lemus/blob/808eb8c4a17daa7f8b06089e2448f827dd687f2c/machines/tr909/docs/firmware.md)
  has a bank-layout write-up too [reported]; the layout above was read again from the code.

In a SysEx dump, block n carries bank bytes n × 100 to n × 100 + FF, so blocks 0–3 hold the first pattern
group's steps, 4–7 the second's, 8–B the third's, and C–F the accents, track measures and pattern headers
[inferred from the dump code and the layout above].

### M-64C cartridge

| ID | Fact | Tag |
|---|---|---|
| C1 | 8 KB of RAM: cartridge Bank I at `6000`, Bank II at `7000`, each a byte-identical bank image (`11A5`–`11AA`) | code; documented (SN p.13, M-64C sheet) |
| C2 | present when AN1 reads below 40h (`034A`, `04CE`, `116A`); the service notes list AN1 as unused (see [hardware.md](hardware.md#ports-and-analog-inputs), P12) | code |
| C3 | **play from cartridge**: ENTER in track mode with a cartridge present sets `FF33` bit 6, and everything is then read at `6000`/`7000`. Pulling the cartridge drops back to RAM (`04CE`–`04E3`). Entering it, or changing its track or bank, also clamps its track ends **in place** (`102F`), so out-of-range ends on the cartridge are rewritten unless it is protected. OM p.33 says tracks play from the cartridge | code; documented |
| C4 | SAVE / LOAD: in track play with the cartridge **not** playing (ENTER LED off). Hold SHIFT for the whole sequence: COPY (step 11), SAVE (14) or LOAD (16), then BANK I (FWD) or BANK II (AVAILABLE MEAS) for the cartridge's bank, then ENTER, which does nothing until a bank is chosen. The RAM bank used is the current one (`0FD6` → `10A6` → `1140`, `115E`–`1185`). OM p.33 says to press ENTER first; SN p.7 and the code disagree with that | code; documented (OM p.33, SN p.7) |
| C5 | **SAVE copies the RAM bank, then compares all 4,096 bytes; a mismatch shows 000 for 0.6 s. LOAD does not compare.** Both are refused with no cartridge, or while playing from it (`11AB`–`11D5`, `1140`–`1146`) | code |
| C6 | SysEx dumps the cartridge when playing from it; tape never does; a SysEx load is refused while playing from it | code |
| C7 | the test-cartridge boot hook needs a ROM cartridge, not an M-64C (see [boot-and-firmware.md](boot-and-firmware.md#test-cartridge-hook-as-a-boot-path)) | code; inferred |
| C8 | the TR-707 takes the same M-64C (707 owner's manual), but its bank has a different layout, so a cartridge written by one model is not usable on the other | documented; inferred |
| C9 | the factory `.syx` shipped with the [DDV 909 Librarian](https://sites.google.com/ddv.com/ddv-909-librarian) decodes to **exactly** the Bank I that v1.0's factory loader writes, except one byte: FE7, the runtime current-measure pointer. So the file is a Bank I dump from a v1-family unit after a factory reload. Two independent decodes agree byte for byte | inferred (computed: our decode of the file compared with a rebuild of v1.0's loader output) |

### Tape format

From the code (`1B7A`–`1DF2`, identical in v1.0 and v4.0) [code].

| ID | Item | Fact | Tag |
|---|---|---|---|
| F1 | Cells | LSB first. A 1 is one 500 µs cell, a 0 one 125 µs cell. PB7 flips every cell; PB6 equals PB7 in a 0 cell and is its inverse in a 1 cell, so the 2-bit DAC swings full scale on short cells and between the middle levels on long ones. The CPU waits out each cell in the image's only `HLT` (`1D7F`) | code; the purpose (pre-emphasis) inferred |
| F2 | Byte frame | `1 0` then 8 data bits (the stop bit of the previous byte first) | code |
| F3 | File | a 6.0 s pilot of 1s; one 0; the file number (BCD: tens/units in `FF7D`, hundreds in `FF7E`), framed; ten 1s; then 16 blocks of 256 bank bytes, each followed by a checksum (the two's complement of the byte sum) and ten 1s; finally 1.0 s of 1s. **Always a RAM bank, never the cartridge** | code |
| F4 | Reader | pilot = 30 half periods in a row between 440 and 570 µs. A half period over 300 µs is a 1. Framing and each block checksum are checked; any error restarts the pilot search | code |
| F5 | File numbers | LOAD with no number takes the first file. With a number, or for VERIFY, a different file shows its number for 0.6 s and is skipped. VERIFY defaults to the last number saved or loaded | code |
| F6 | Other | step key 1 aborts. Because the key rows share the SCALE LED port, step key 9 also aborts while the pilot LEDs are lit, and SHIFT while the data LEDs are lit (`1DDA`–`1DF2`). An aborted LOAD leaves the bank partly replaced. Entering a tape operation clears `2FEF`, `2FF6`/`2FF7` and `2FFE`/`2FFF` | code |
| F7 | Against the documents | SN p.6: a 2-bit code on PB6/PB7, a 300 µs threshold, 3.2 kbaud on its figure; OM p.19–23: about 6 s of pilot and 13 s of data, key 1 cancels. The code agrees. The data lasts 6.7–18.9 s depending on content | documented; code; the duration range computed (inferred) |

### Notes

A rebuild of v1.0's factory bank from the loader writes gives 333 non-zero bytes for a single 4 KB Bank I;
[lemus-dev/lemus](https://github.com/lemus-dev/lemus/blob/808eb8c4a17daa7f8b06089e2448f827dd687f2c/machines/tr909/docs/firmware.md)
counts 342 over the whole 8 KB RAM after a real power-on. The nine extra are the current-measure pointer the loader
never writes (one byte) and Bank II's four empty-track end pointers (two bytes each) — a difference in what each
count covers, not in the pattern/track data.


# Roland TR-909: menu map

The TR-909 has no menus: its buttons choose one of five modes, the LEDs show which, and a three-digit display shows the
measure, the tempo or a number being typed. Modes can only be changed while the unit is **stopped**, apart from STEP
and TAP. Holding a button opens a short-lived view or a second function; letting go ends it.

Covers the stock unit, from the owner's manual, the service notes and the key handling in the v4.0 program. v1.0 handles
the keys the same way, apart from START in MIDI sync (H11) and the factory reload (M3). **No unit was examined**: what
the LEDs show is read from the code, and most of it was also checked by running the two program images off line in a
simple model of the CPU board [tagged code, like the reading]. All modes are covered. The sound knobs, TOTAL ACCENT and
VOLUME don't change the state and are left out. The format is explained in [the template](../TEMPLATE/menu-map.md).

## Panel

In this page `hold X` is pressing X and keeping it down, `release X` is letting go, and `X+Y` is holding X and pressing
Y. STEP 1–16 are the sixteen main keys. After `SHIFT+…`, **keep SHIFT down** until the last key of the sequence.

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | START | starts from the beginning. Nothing while running, nor while SHIFT, SCALE, INSTRUMENT SELECT, SHUFFLE/FLAM or LAST STEP is held | `FA` | documented; code (when it is ignored) |
| C2 | STOP/CONT | stops; stopped, carries on from there. The same five buttons block it | `FC` stops, `FB` continues | documented; code (the blocking) |
| C3 | START/STOP pedal | starts from the beginning, or stops; it never continues | `FA`, `FC` | documented; code (no continue) |
| C4 | TRACK 1–4 | Track Play; with SHIFT, Track Write | `F3 00`–`F3 03` for Bank I, `F3 04`–`F3 07` for Bank II: Track Play only | documented |
| C5 | PATTERN 1–3 | Pattern Play; with SHIFT, Pattern Write. The number is the pattern group | none | documented |
| C6 | TEMPO / STEP | held: shows the tempo. With SHIFT: step write | none | documented |
| C7 | BACK / TAP | one measure back. With SHIFT: tap write | none | documented |
| C8 | FWD / BANK I | one measure on. With SHIFT: Bank I | none | documented |
| C9 | AVAILABLE MEAS / BANK II | held: how many measures are free. With SHIFT: Bank II | none | documented |
| C10 | CYCLE/GUIDE / LAST MEAS | cycle on and off, or the guide click in tap write: one setting, one LED. With SHIFT: the last measure of the track | none | documented; code (one setting) |
| C11 | TAPE SYNC / TEMPO MODE | tape sync on and off. With SHIFT: the sync mode, INT → MIDI → DIN → INT | none | documented |
| C12 | ENTER / CARTRIDGE / TOTAL ACCENT | confirms; stores a measure; turns the cartridge on and off; stands for TOTAL ACCENT in Pattern Write | none | documented; code (off again) |
| C13 | EXT INST | with SHIFT only: writes external instruments instead of the 909's own | none | documented |
| C14 | STEP 1–16 | play voices, choose patterns or write steps, by mode (C20). With SHIFT: 1–9 and 0 (key 10), COPY, INS, DEL, SAVE, VERIFY, LOAD (11–16) | notes 35–51 play the voices; they don't write | documented; code (not written) |
| C15 | SCALE | while writing: steps to a beat. **Also sets the last step to 16 (12 for triplets) and the shuffle to none** | none | documented; code (the shuffle) |
| C16 | LAST STEP, SHUFFLE/FLAM | while writing, held with a STEP key: the length; shuffle (1–7) and flam spacing (9–16). In Track Play: the MIDI channels | none | documented |
| C17 | INSTRUMENT SELECT | step write, running: held with a STEP key, or two for flam or open hi-hat: what the keys write | none | documented |
| C18 | CLEAR | held with a STEP key: erases a pattern (stopped) or an instrument (tap write, running). Step write: M36 | none | documented |
| C19 | TEMPO knob | tempo, 37–290. No effect after TEMPO+TRACK (M16) until the knob is freed, nor in MIDI, DIN or tape sync | `F8` clock, in MIDI sync | documented; code |

### What each button does in each mode

"—" = nothing. START, STOP/CONT and TEMPO (held) work in all of them. With the cartridge on (`stopped.cartridge`) the
Track Play column applies, except that the mode buttons, SHIFT+COPY and the tape functions do nothing [code].

**Step write, tap write and Pattern Play, once running, don't look at SHIFT when a STEP key is pressed**: SHIFT+number, COPY,
INS, DEL, SAVE, VERIFY and LOAD act as the bare STEP key, which in step and tap write changes the pattern [code].

| ID | Button | Track Play, stopped | Track Write, stopped and running | Pattern Play, stopped | Pattern Write, stopped | Step write, running | Tap write, running | Track or Pattern Play, running | Tag |
|---|---|---|---|---|---|---|---|---|---|
| C20 | STEP 1–16 | play the voices | choose the pattern | choose the pattern | choose the pattern | write steps | play and write voices | Track: play the voices. Pattern: choose the next pattern | documented; code |
| C21 | two STEP keys at once | open hi-hat (13 and 14) | a run of patterns | a run of patterns | a run of patterns | — (with INSTRUMENT SELECT: flam) | flam, open hi-hat | Pattern: a run of patterns | documented; code (flam by tapping) |
| C22 | TRACK 1–4 | choose the track | → Track Play; running: — | → Track Play | → Track Play | — | — | — | documented (stopped); code (the rest) |
| C23 | PATTERN 1–3 | → Pattern Play | choose the group | choose the group | → Pattern Play | — | — | Pattern: the next group. Track: — | documented; code (—, and leaving Pattern Write) |
| C24 | BACK, FWD | move | move | — | — | — | — | — | documented (Track Write); code |
| C25 | AVAILABLE MEAS | — | free measures | — | — | — | — | — | documented (Track Write); code (—) |
| C26 | CYCLE/GUIDE | cycle | — | — | guide | — | guide | Track: cycle. Pattern: — | documented; code (—) |
| C27 | TAPE SYNC | on, off | — | on, off | — | — | — | — | documented (Track Play); code (the rest) |
| C28 | ENTER | cartridge on, off | stores the pattern in the measure | — | with STEP keys held: chain | with INSTRUMENT SELECT: total accent | **writes total accent** on the step playing, or external accent with EXT INST lit | — | documented; code (tap write, —) |
| C29 | LAST STEP | transmit channel | — | — | — | length | **the STEP key writes a voice** (H14) | — | documented; code (—; documented and code disagree on tap write) |
| C30 | SHUFFLE/FLAM | receive channel | — | — | — | shuffle, flam | **the STEP key writes a voice** (H14) | — | documented; code (—) |
| C31 | SCALE | — | — | — | — | scale | scale | — | documented; code (—) |
| C32 | CLEAR | — | — | — | with STEP: erases the pattern | erases the chosen instrument as it passes | with STEP: erases that instrument | — | documented; code (step write, —) |
| C33 | SHIFT+TRACK | → Track Write | another track; running: — | → Track Write | → Track Write | — | — | — | documented (Track Play); code |
| C34 | SHIFT+PATTERN | → Pattern Write | — | → Pattern Write | another group | — | — | — | documented (stopped, mode not named); code |
| C35 | SHIFT+STEP, SHIFT+TAP | → Pattern Write | — | → Pattern Write | change over | change over | change over | — | documented (Pattern Write, stopped); code (the rest) |
| C36 | SHIFT+BANK I or II | changes bank | — | — | only inside a pattern copy | — | — | — | documented; code (—) |
| C37 | SHIFT+LAST MEAS, SHIFT+number | finds a measure | finds a measure | — | — | **as the STEP key: writes** | **as the STEP key: writes** | Track: —. Pattern: as the STEP key | documented; code (—) |
| C38 | SHIFT+COPY | to or from the cartridge | measures; running: — | — | a pattern | **as the STEP key: writes** | **as the STEP key: writes** | Track: —. Pattern: as the STEP key | documented; code (—) |
| C39 | SHIFT+INS, SHIFT+DEL | — | insert, delete | — | — | **as the STEP key: writes** | **as the STEP key: writes** | Track: —. Pattern: as the STEP key | documented; code (—) |
| C40 | SHIFT+SAVE, VERIFY, LOAD | tape, with the cartridge off | — | — | — | **as the STEP key: writes** | **as the STEP key: writes** | Track: —. Pattern: as the STEP key | documented (tape); code (where) |
| C41 | SHIFT+TEMPO MODE | sync mode | sync mode; running: — | sync mode | sync mode | — | — | — | documented (stopped); code |
| C42 | SHIFT+EXT INST | — | — | — | on, off | — | — | — | documented; code (—) |

## Overview

```mermaid
stateDiagram-v2
    off --> stopped_track_play: power on
    off --> version_check: TRACK 1 held
    stopped_track_play --> stopped_track_write: SHIFT+TRACK
    stopped_track_play --> stopped_pattern_play: PATTERN
    stopped_track_play --> stopped_step_write: SHIFT+PATTERN
    stopped_track_play --> stopped_cartridge: ENTER
    stopped_track_play --> shift_tape_save: SHIFT+SAVE
    shift_tape_save --> tape_save: ENTER
    stopped_track_write --> stopped_track_play: TRACK
    stopped_pattern_play --> stopped_step_write: SHIFT+PATTERN
    stopped_pattern_play --> stopped_track_play: TRACK
    stopped_step_write --> stopped_pattern_play: PATTERN
    stopped_step_write --> stopped_tap_write: SHIFT+TAP
    stopped_step_write --> stopped_track_play: TRACK
    stopped_track_play --> running_track_play: START
    stopped_track_write --> running_track_write: START
    stopped_pattern_play --> running_pattern_play: START
    stopped_step_write --> running_step_write: START
    stopped_tap_write --> running_tap_write: START
    running_step_write --> running_tap_write: SHIFT+TAP
```

STOP/CONT leads from every `running` state back to the `stopped` state of the same name.

## States

How to read the LEDs:

- **TRACK and PATTERN buttons** tell the modes apart: a steady light is Play, a blinking one is Write. In the two Track
  modes both a TRACK and a PATTERN LED are lit; in the two Pattern modes only a PATTERN LED is, and the display is
  blank [code; documented (the blinking group in Pattern Write)].
- **STEP 1–16**, except in step write running: the pattern now selected blinks; the others of a chain or a run are
  steady. While running, a light also moves along the keys [code; documented (the moving light)].
- The SCALE LEDs show the scale of the selected pattern. The BANK LED is steady [code].
- Blinking follows the tempo, once a beat. **With MIDI, DIN or tape sync chosen and no clock coming in, nothing
  blinks**, so Play and Write look alike [code; inferred (the look)].

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `stopped.track-play` | TRACK and PATTERN LED steady; the display shows the measure: `1`, or `0` for an empty track. After power-on: Bank I, track 1, sync INT | (home) | the track, bank and measure; cycle; tape sync; the sync mode; the MIDI channels | documented; code (the LEDs) |
| S2 | `stopped.cartridge` | as `stopped.track-play`, with the ENTER LED lit: the tracks now play **from the cartridge**. **The other modes can't be reached from here**: ENTER first | ENTER | as `stopped.track-play`. A tempo is stored in the cartridge | documented; code |
| S3 | `stopped.track-write` | TRACK LED **blinking**, PATTERN LED steady; the display shows the measure | SHIFT+TRACK | the pattern in each measure; insert, delete, copy | documented; code (the LEDs) |
| S4 | `stopped.pattern-play` | PATTERN LED steady, TRACK and STEP/TAP LEDs dark; display blank | PATTERN | the pattern, a run of patterns; tape sync | documented; code (the LEDs) |
| S5 | `stopped.step-write` | PATTERN LED **blinking**, STEP LED lit; display blank | SHIFT+PATTERN | the pattern; chains; EXT INST; guide; clearing and copying patterns | documented; code (the LEDs) |
| S6 | `stopped.tap-write` | as `stopped.step-write`, with the TAP LED in place of STEP | SHIFT+TAP | the same | documented; code (the LEDs) |
| S7 | `running.track-play` | as stopped, with the moving light; the measure counts up | START | cycle. Nothing is stored | documented; code |
| S8 | `running.cartridge` | as `running.track-play`, with the ENTER LED lit | ENTER, START | cycle. Pulling the cartridge out stops it and goes back to `stopped.track-play` | documented; code |
| S9 | `running.track-write` | TRACK LED blinking, the moving light. The chosen pattern repeats: **the measure number stands still** until ENTER, FWD or BACK | SHIFT+TRACK, START | as `stopped.track-write`, without copy | documented; code |
| S10 | `running.pattern-play` | PATTERN LED steady, the moving light. A newly chosen pattern is steady until it takes over at the next measure, then blinks | PATTERN, START | the next pattern, group or run | documented; code (the LEDs) |
| S11 | `running.step-write` | the steps of the chosen instrument: bright = accent, dim = normal; the moving light. Steps past the last one are dark. **Flam steps are dark** unless flam is chosen; with flam chosen only they are lit. Nothing shows which instrument is chosen: hold INSTRUMENT SELECT | SHIFT+PATTERN, START | steps; scale, last step, shuffle, flam; the instrument (bass drum on entering the mode) | documented; code (flam, dark steps, the first instrument) |
| S12 | `running.tap-write` | TAP LED lit; the moving light and the pattern's key, not its steps | SHIFT+TAP, START | voices as you play them; total accent; scale; guide | documented; code (the LEDs, total accent) |
| S13 | `hold.tempo` | the tempo; a single `0` in the **middle** = MIDI sync, on the **left** = DIN sync | hold TEMPO | Track Play, sync INT: ENTER stores the tempo with the track (M14) | documented; code (in every mode) |
| S14 | `hold.receive-channel` | MIDI receive channel 1–16, or `0` for omni | hold SHUFFLE/FLAM | STEP 1–16 sets the channel and turns omni off | documented; code |
| S15 | `hold.transmit-channel` | MIDI transmit channel 1–16 | hold LAST STEP | STEP 1–16 sets the channel and sends omni off and poly on | documented; code |
| S16 | `hold.available` | the number of free measures in the bank | SHIFT+TRACK, hold AVAILABLE MEAS |  | documented; code |
| S17 | `hold.instrument` | the keys of the chosen instrument. Bass to high tom and closed hi-hat: the accent key bright and the normal one dim in the code; the manual says the accent key is the dimmer. Both bright = flam, or open hi-hat. ENTER lit = total accent | SHIFT+PATTERN, START, hold INSTRUMENT SELECT | what STEP 1–16 write | documented; code (documented and code disagree on the dim key) |
| S18 | `hold.shuffle-flam` | two keys lit: shuffle (1–7) and flam spacing (9–16) | SHIFT+PATTERN, START, hold SHUFFLE/FLAM | shuffle, flam spacing; key 8 does nothing | documented; code (key 8) |
| S19 | `shift.number` | the number typed, last three digits | SHIFT+number | the measure to go to | documented; code |
| S20 | `shift.last-measure` | the number of the last measure | SHIFT+LAST MEAS |  | documented; code |
| S21 | `shift.copy-measures` | the number typed; at first the display is unchanged | SHIFT+TRACK, SHIFT+COPY | first measure, ENTER, last measure, ENTER | documented; code |
| S22 | `shift.copy-pattern` | at first the destination, blinking; then the **source** you choose: its key steady, its PATTERN LED blinking, its BANK LED | SHIFT+PATTERN, SHIFT+COPY | source bank, group and pattern | documented; code |
| S23 | `shift.tape-save` | key 14 (SAVE) the only STEP key lit; display blank until a file number is typed | SHIFT+SAVE | file number 0–999 | documented; code |
| S24 | `shift.tape-verify` | key 15 (VERIFY) the only STEP key lit; the display shows the last file number saved or loaded | SHIFT+VERIFY | file number | documented; code |
| S25 | `shift.tape-load` | key 16 (LOAD) the only STEP key lit; display blank until a file number is typed | SHIFT+LOAD | file number; none = the first file found | documented; code |
| S26 | `shift.cartridge` | key 11 (COPY) the only STEP key lit | SHIFT+COPY | SAVE or LOAD | code; documented (the keys) |
| S27 | `shift.cartridge-save` | key 11 lit, key 14 blinking, both BANK LEDs dark. Once a bank is chosen: its LED and ENTER | SHIFT+COPY, SAVE | the cartridge bank | code; documented (the keys) |
| S28 | `shift.cartridge-load` | key 11 lit, key 16 blinking, then as `shift.cartridge-save` | SHIFT+COPY, LOAD | the cartridge bank | code; documented (the keys) |
| S29 | `tape.save` | no LED lit but the SCALE LEDs: the bottom two = pilot tone (about 6 s), the bottom and the third = data (about 13 s); then the file number for 0.6 s | SHIFT+SAVE, ENTER |  | documented; code |
| S30 | `tape.verify` | SCALE LEDs only: the bottom one = waiting, bottom two = pilot found, bottom and third = reading | SHIFT+VERIFY, ENTER |  | documented; code |
| S31 | `tape.load` | as `tape.verify` | SHIFT+LOAD, ENTER |  | documented; code |
| S32 | `version-check` | one key blinks, once a beat, while TRACK 1 is held: 1 = v1.0, 4 = v4.0; the service notes give key 2 for Ver. 2 | power-on: TRACK 1 |  | documented (key 2, the blinking); code |

## Moves

`stopped.*` covers the six stopped states and `running.*` the six running ones. "Remote" messages are for the sync mode
INT unless a row says otherwise.

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: nothing held | `stopped.track-play` | Bank I, track 1, INT, channels 10 (omni) and 11, cartridge off. None of these are remembered | none | documented; code |
| M2 | `off` | power-on: TRACK 1 | `version-check` |  | none | documented; code |
| M3 | `off` | power-on: TRACK 1+PATTERN 1 | `stopped.track-play` | no other button of that row down. **v1.0 replaces Bank I with the factory patterns; v4.0 does nothing** | none | documented; code |
| M4 | `version-check` | release TRACK 1 | `stopped.track-play` |  | none | code |
| M5 | `stopped.track-play`, `stopped.cartridge` | TRACK | same | chooses the track and goes to measure 1 | `F3 00` (track 1 of Bank I; C4) | documented |
| M6 | `stopped.track-write`, `stopped.pattern-play`, `stopped.step-write`, `stopped.tap-write` | TRACK | `stopped.track-play` |  | `F3 00` (track 1 of Bank I; C4) | documented; code (from Track Write and Pattern Write) |
| M7 | `stopped.track-play`, `stopped.pattern-play`, `stopped.step-write`, `stopped.tap-write` | SHIFT+TRACK | `stopped.track-write` | at measure 1 | none | documented (Track Play); code |
| M8 | `stopped.track-play`, `stopped.step-write`, `stopped.tap-write` | PATTERN | `stopped.pattern-play` | not from Track Write, where it chooses the group | none | documented; code |
| M9 | `stopped.track-play`, `stopped.pattern-play` | SHIFT+PATTERN | `stopped.step-write` | the step or tap write last used: step after power-on, otherwise it may be `stopped.tap-write` | none | documented; code (last used) |
| M10 | `stopped.track-play`, `stopped.pattern-play`, `stopped.tap-write` | SHIFT+STEP | `stopped.step-write` | keeps the pattern group | none | documented (Pattern Write); code |
| M11 | `stopped.track-play`, `stopped.pattern-play`, `stopped.step-write` | SHIFT+TAP | `stopped.tap-write` | keeps the pattern group | none | documented (Pattern Write); code |
| M12 | `stopped.track-play` | ENTER | `stopped.cartridge` | a cartridge is plugged in, TEMPO is not held. Goes to measure 1, and may correct the cartridge's track ends (H7) | none | documented; code |
| M13 | `stopped.cartridge` | ENTER | `stopped.track-play` | the same; so does pulling the cartridge out | none | code; documented (in the service notes' fault guide) |
| M14 | `stopped.track-play`, `stopped.cartridge` | TEMPO+ENTER | same | stores the tempo with the track, at once. INT only, with TAPE SYNC off: with it on, nothing is stored and ENTER turns the cartridge on or off | none | documented; code (INT only, tape sync) |
| M15 | `stopped.track-play`, `stopped.cartridge` | SHIFT+BANK I | same | the same track number, measure 1; BANK II likewise | `F3 00` (with its track 1; `F3 04` for Bank II) | documented; code |
| M16 | `stopped.track-play`, `stopped.cartridge` | TEMPO+TRACK | same | chooses the track and recalls its tempo; the knob then does nothing (T15). A track with none stored gives 37 | none | documented; code (37) |
| M16a | `stopped.track-write`, `stopped.pattern-play`, `stopped.step-write`, `stopped.tap-write` | TEMPO+TRACK | `stopped.track-play` | as M16 | none | code |
| M17 | `stopped.track-play`, `stopped.cartridge`, `stopped.track-write`, `running.track-write` | FWD | same | one measure on. It stops at the last; in Track Write only ENTER goes on to the empty measure after it. BACK: one back, as far as 1 | none | documented; code (the ends) |
| M18 | `stopped.*` | START | `running.=` | from Track Play, not on an empty track. From measure 1 in Track Play, from the start of the pattern elsewhere. With MIDI, DIN or tape sync: H11 | `FA` | documented; code |
| M19 | `stopped.*` | STOP/CONT | `running.=` | carries on where it stopped, or from the measure you went to | `FB` | documented; code |
| M20 | `running.*` | STOP/CONT | `stopped.=` | at once. Also turns tape sync off | `FC` | documented; code |
| M21 | `running.track-play`, `running.cartridge` | the track ends | `stopped.=` | cycle off, INT. In MIDI or DIN sync it goes quiet and ignores the panel until the external stop, or STOP/CONT | none | documented; code (MIDI and DIN) |
| M22 | `running.step-write` | SHIFT+TAP | `running.tap-write` | keeps running | none | code |
| M23 | `running.tap-write` | SHIFT+STEP | `running.step-write` | keeps running | none | code |
| M24 | `stopped.*`, `running.*` | hold TEMPO | `hold.tempo` | not while tape sync is on | none | documented; code |
| M25 | `hold.tempo` | release TEMPO | back |  | none | documented; code |
| M26 | `stopped.track-play`, `stopped.cartridge` | hold SHUFFLE/FLAM | `hold.receive-channel` |  | none | documented |
| M27 | `running.step-write` | hold SHUFFLE/FLAM | `hold.shuffle-flam` |  | none | documented |
| M28 | `hold.receive-channel`, `hold.shuffle-flam` | release SHUFFLE/FLAM | back |  | none | documented; code |
| M29 | `stopped.track-play`, `stopped.cartridge` | hold LAST STEP | `hold.transmit-channel` |  | none | documented |
| M30 | `hold.transmit-channel` | release LAST STEP | back |  | none | documented; code |
| M31 | `stopped.track-write`, `running.track-write` | hold AVAILABLE MEAS | `hold.available` |  | none | documented; code (running) |
| M32 | `hold.available` | release AVAILABLE MEAS | back |  | none | documented; code |
| M33 | `running.step-write` | hold INSTRUMENT SELECT | `hold.instrument` |  | none | documented |
| M34 | `hold.instrument` | release INSTRUMENT SELECT | back |  | none | documented; code |
| M35 | `stopped.step-write`, `stopped.tap-write` | CLEAR+STEP 1–16 | same | **erases** that pattern at once, whichever key goes down first. With two STEP keys held it erases nothing | none | documented; code (the order) |
| M36 | `running.step-write` | hold CLEAR | same | **erases** the chosen instrument from each step the light passes. With a normal/accent voice chosen it leaves flams, with flam chosen the rest | none | code |
| M37 | `running.tap-write` | CLEAR+STEP 1–16 | same | **erases** that voice from each step the light passes, while both are held; CLEAR+ENTER does it to total accent | none | documented; code (total accent) |
| M38 | `stopped.step-write`, `stopped.tap-write` | STEP 1–16+ENTER | same | two keys held: chains them and all between. One key held: takes it out of its chain | none | documented |
| M39 | `stopped.track-write`, `running.track-write` | ENTER | same | **stores the chosen pattern in the measure shown**, over what was there, and moves on; a chain or run fills several measures. `0` while ENTER is held: no room | none | documented; code |
| M40 | `stopped.track-write`, `running.track-write` | SHIFT+INS, ENTER | same | inserts the chosen pattern, chain or run before the measure shown. `0` = no room | none | documented; code |
| M41 | `stopped.track-write`, `running.track-write` | SHIFT+DEL, ENTER | same | **deletes** the measure shown; with a number, or LAST MEAS, before ENTER: up to and including that one | none | documented; code |
| M42 | `stopped.track-play`, `stopped.cartridge`, `stopped.track-write`, `running.track-write` | SHIFT+number | `shift.number` | 0 is key 10 | none | documented; code (running) |
| M42a | `stopped.track-play`, `stopped.cartridge` | SHIFT+number, ENTER | same | goes to that measure | song position `F2`, two data bytes, low first; INT or not | documented; code |
| M43 | `stopped.track-play`, `stopped.cartridge`, `stopped.track-write`, `running.track-write` | SHIFT+LAST MEAS | `shift.last-measure` |  | none | documented; code (Track Play, running) |
| M44 | `shift.number`, `shift.last-measure` | ENTER | back | at that measure, or at the last if there are fewer. Then STOP/CONT, **not START**, plays from it | none | documented; code (the limit) |
| M45 | `stopped.track-write` | SHIFT+COPY | `shift.copy-measures` | the copy goes in before the measure shown | none | documented; code |
| M46 | `shift.copy-measures` | ENTER, ENTER | `stopped.track-write` | a number before each ENTER; none before the second = one measure. `000` until SHIFT is released: refused, as into the middle of itself | none | documented; code |
| M47 | `stopped.step-write`, `stopped.tap-write` | SHIFT+COPY | `shift.copy-pattern` | choose the **destination** first | none | documented |
| M48 | `shift.copy-pattern` | ENTER | back | **overwrites the destination** at once | none | documented; code |
| M49 | `stopped.track-play` | SHIFT+SAVE | `shift.tape-save` | refused while the cartridge is on; the same for VERIFY and LOAD | none | documented; code (the refusal) |
| M50 | `stopped.track-play` | SHIFT+VERIFY | `shift.tape-verify` |  | none | documented |
| M51 | `stopped.track-play` | SHIFT+LOAD | `shift.tape-load` |  | none | documented |
| M52 | `shift.tape-save` | ENTER | `tape.save` | saves the current bank only | none | documented |
| M53 | `shift.tape-verify` | ENTER | `tape.verify` | changes nothing in memory | none | documented; code |
| M54 | `shift.tape-load` | ENTER | `tape.load` | replaces the current bank (H3) | none | documented |
| M55 | `tape.*` | STEP 1 | `stopped.track-play` | cancels; **looks just like a successful end**. So do STEP 9 while the bottom two SCALE LEDs are lit, and **SHIFT** while the bottom and third are | none | documented (STEP 1); code (the look, the other keys) |
| M56 | `tape.*` | finished | `stopped.track-play` | by itself, at measure 1 | none | documented; code |
| M57 | `stopped.track-play` | SHIFT+COPY | `shift.cartridge` | a cartridge is plugged in and **ENTER is not lit** | none | documented (the service notes; the owner's manual says to light ENTER first); code |
| M58 | `shift.cartridge` | SAVE | `shift.cartridge-save` |  | none | documented |
| M59 | `shift.cartridge` | LOAD | `shift.cartridge-load` |  | none | documented |
| M60 | `shift.cartridge-save`, `shift.cartridge-load` | BANK I | same | chooses the **cartridge's** bank, or BANK II; needed before ENTER. The 909's own bank is the one that was current | none | documented; code |
| M61 | `shift.cartridge-save` | ENTER | `stopped.track-play` | overwrites that cartridge bank and compares it. `000` for 0.6 s = not the same; try the protect switch | none | documented; code (the compare) |
| M62 | `shift.cartridge-load` | ENTER | `stopped.track-play` | overwrites the 909's current bank | none | documented; code |
| M63 | `shift.*` | release SHIFT | back | cancels: whatever was typed is dropped | none | code |
| M64 | `stopped.*` | SHIFT+TEMPO MODE | same | INT → MIDI → DIN → INT. While SHIFT is held the display shows the new one, as in `hold.tempo`. Turns tape sync off on leaving INT | none | documented; code |
| M65 | `stopped.track-play`, `stopped.cartridge`, `stopped.pattern-play` | TAPE SYNC | same | on or off; its LED shows it. INT only | none | documented; code (Pattern Play) |
| M66 | `stopped.track-play`, `stopped.cartridge`, `running.track-play`, `running.cartridge`, `stopped.step-write`, `stopped.tap-write`, `running.tap-write` | CYCLE/GUIDE | same | cycle in Track Play, guide click in tap write; the setting stays on from one mode to the other | none | documented; code |
| M67 | `stopped.step-write`, `stopped.tap-write` | SHIFT+EXT INST | same | on or off; its LED shows it. Off again on leaving Pattern Write | none | documented; code (off again) |
| M68 | `running.step-write` | SCALE | same | next scale; also resets the last step and the shuffle (C15) | none | documented; code |
| M69 | `running.tap-write` | SCALE | same | the same | none | documented; code |
| M70 | `running.step-write` | LAST STEP+STEP 1–16 | same | sets the length. Steps beyond it are kept, but not played or shown. Not in tap write: H14 | none | documented; code (kept) |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Play a track | `stopped.track-play` | SHIFT+BANK I or II, TRACK 1–4, START. CYCLE/GUIDE to repeat it | documented |
| T2 | Start a track at measure 25 | `shift.number` | SHIFT still down: 2, 5, ENTER; release SHIFT; STOP/CONT | documented |
| T3 | Play a pattern, or several in a row | `stopped.pattern-play` | PATTERN 1–3, then one STEP key, or the first and last together; START | documented |
| T4 | Write a pattern step by step | `stopped.step-write` | CLEAR+STEP to empty it, START, SCALE and LAST STEP+STEP, then INSTRUMENT SELECT+STEP and press steps. Bass drum, snare, toms and closed hi-hat: once = normal, twice = accent, three times = off. The other voices, total accent and flam: once = on, twice = off | documented |
| T5 | Write flam | `running.step-write` | INSTRUMENT SELECT with both keys of the drum, press steps, SHUFFLE/FLAM+STEP 9–16 for the spacing | documented |
| T6 | Write total accent | `running.step-write` | INSTRUMENT SELECT+ENTER, press steps. In tap write, ENTER on the beat does it too (external accent if EXT INST is lit): the manual says it can't be written there | documented; code (documented and code disagree on tap write) |
| T7 | Play a pattern in by hand | `stopped.tap-write` | CLEAR+STEP, START, CYCLE/GUIDE for a click, tap; CLEAR+STEP while running to remove a voice | documented |
| T8 | Write for an external instrument | `stopped.step-write` | SHIFT+EXT INST until its LED is lit, START, INSTRUMENT SELECT+STEP 1–16 (notes 36–51), press steps. No flam | documented |
| T9 | Use Pattern Write in the other bank | `stopped.track-play` | SHIFT+BANK II, then SHIFT+PATTERN: the bank can't be changed from the Pattern modes | documented; code |
| T10 | Copy a pattern | `shift.copy-pattern` | before SHIFT+COPY, choose the destination. Then BANK, PATTERN and STEP of the source, ENTER. **Copies only the 909's own voices, or only the external ones if EXT INST is lit**, with scale, length, shuffle and flam | documented; code (which voices) |
| T11 | Write a track from nothing | `stopped.track-write` | SHIFT+DEL, LAST MEAS, ENTER; release SHIFT; START; choose a pattern, ENTER, for each measure; STOP/CONT | documented |
| T12 | Change a measure | `running.track-write` | FWD or SHIFT+number, ENTER to reach it, choose the pattern, ENTER | documented |
| T13 | Copy measures | `shift.copy-measures` | before SHIFT+COPY, go to the measure to insert before. Then first measure, ENTER, last measure, ENTER | documented |
| T14 | Save a bank to the cartridge | `shift.cartridge-save` | before it, SHIFT+BANK for the 909's bank, and the protect switch at OFF. Then BANK I or II for the cartridge's, ENTER | documented |
| T15 | Get the TEMPO knob back after a recalled tempo | `hold.tempo` | keep TEMPO down and turn the knob through its range: it catches when it passes the recalled tempo. Or press TRACK alone. The manual says this erases the stored tempo; in the code it stays | documented; code (documented and code disagree on the erasing) |
| T16 | Follow a MIDI or DIN clock | `stopped.track-play` | SHIFT+TEMPO MODE until the display shows `0` in the middle (MIDI) or on the left (DIN) | documented |
| T17 | Follow a sync track on tape | `stopped.track-play` | sync mode INT, TAPE SYNC, start the tape, START **while the steady pilot tone is playing**. STOP/CONT leaves tape sync | documented |
| T18 | Go back to omni | `off` | no button does it: switch off and on, or send control change 125, value 0, on the receive channel | code; documented (omni at power-on) |

## Take care

Patterns and tracks are changed in battery-backed memory **as you make the edit**: there is no save step and no undo
[code; documented (the backup)].

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | M3 | on v1.0, wipes Bank I, patterns and tracks, and puts in the factory patterns. On v4.0 nothing happens | documented; code |
| H2 | M35, M36, M37, M48 | erase or overwrite patterns at once. M35 erases only the 909's own voices and resets scale, length, shuffle and flam; with EXT INST lit it erases only the external ones and leaves those settings | code; documented (the external side) |
| H3 | `tape.load`, M54 | replaces the whole current bank, **byte by byte as it reads**: cancelling (M55: **a touch of SHIFT is enough while the data is read**), or a reading error, leaves a mix of old and new. Verify a tape before you need it | documented (the replacing); code |
| H4 | M62 | replaces the whole current bank from the cartridge, without comparing it afterwards | documented; code |
| H5 | M61 | replaces a whole bank of the cartridge | documented; code |
| H6 | M39, M41 | ENTER in Track Write replaces the measure shown, even if you only meant to move on: use FWD for that. DEL takes one measure if no number is typed | documented; code |
| H7 | Turning the cartridge on, changing its track or bank, and storing a tempo while it is on | all write to **the cartridge** unless its protect switch is on. Turning it on corrects track ends that are out of range, so a blank, damaged or TR-707 cartridge is altered. Its patterns can't be edited in place | code; documented (the switch, on the cartridge's sheet) |
| H8 | Switching off in Track Write | part of the track area is out of place while a track is edited. Press a TRACK button first. If you didn't, the program tries to finish the edit at the next power-on | code |
| H9 | Units with the first ROM (no version on its label) | editing tracks 1–3 while track 4 is empty, then choosing a later track for writing, can lose patterns. Roland's cure is to store a measure in track 4 of both banks: SHIFT+TRACK 4, ENTER, TRACK 4, SHIFT+BANK II, SHIFT+TRACK 4, ENTER | documented |
| H10 | The cartridge slot | put a cartridge in or take it out, and switch the power, only with its protect switch at ON | documented (the cartridge's sheet) |
| H11 | Starting with MIDI or DIN sync on | the manual says only the external unit can start and stop. In the code the panel still works, but **between START and the first clock it is dead**, except STOP/CONT. MIDI, v4.0: START waits in silence for a MIDI Start or Continue, then clocks. DIN, and MIDI on v1.0: it starts as soon as clocks come | documented; code (documented and code disagree) |
| H12 | STEP 1 during a SysEx dump | breaks the transfer off and restarts the program. A bank being received stays half replaced | code |
| H13 | SHIFT with a STEP key while step write or tap write runs | SHIFT is ignored and the STEP key writes: no SAVE, COPY or DEL happens, and the pattern changes | code |
| H14 | LAST STEP or SHUFFLE/FLAM with a STEP key while tap write runs | the STEP key writes a voice. The manual says the last step can be set here; in the code only in step write | documented; code (documented and code disagree) |

## Remote navigation

**Partly: the transport and Track Play, nothing else.** No message presses a button or reads the display or the LEDs
[code; see [midi-undocumented.md](midi-undocumented.md#standing-goals)].

- **Getting home:** send `FC` to stop, then `F3 00` to `F3 07`. From any stopped mode this goes to Track Play, bank and
  track included; while running it is ignored [documented; code]. With SHIFT held it goes to Track Write instead [code].
- **Reaching the other modes** takes a hand on the panel. A controller can then start, stop and continue whichever mode
  the unit was left in, with `FA`, `FC` and `FB` [code].
- **Finding a measure:** song position (`F2`, two data bytes, low first), only in Track Play and stopped [documented;
  code]. A position inside a measure is kept, to the 16th. Past the end of the track it goes to the last measure with cycle
  off, and `FB` is then refused, though `FA` still works; with cycle on it wraps round the track [code].
- **Knowing where it is:** MIDI OUT gives hints. The unit sends song select when Track Play is entered from the panel or
  its track or bank changes (but not by SHIFT+BANK until a TRACK button has been pressed, after power-on or a received `F3`), song
  position when a measure is chosen by number, and Start, Continue and Stop unless it is
  in MIDI sync [code]. It also passes on what it receives, so a message coming back may be your own [code]. A refused
  dump request also tells something: `F0 41 51 F7` is answered with `F0 41 70 F7` unless the unit is in Track Play and
  stopped, and otherwise **starts a bank dump** [documented; code].
- **v1.0 only:** System Reset, byte FF, restarts the unit in its power-on state; v4.0 ignores it [code].
- **When lost at the panel:** STOP/CONT; if only SCALE LEDs are lit, STEP 1, unless a tape is loading (H3); release everything;
  ENTER if its LED is lit; TRACK 1.

There is nothing a script can walk into and not leave: it reaches only Track Play and the transport. Two waits look like one:
after `FA` in MIDI sync on v4.0 the unit is silent until clocks come, and after a track ends in MIDI or DIN sync it needs `FC`
or STOP/CONT [code].

## Open questions

| ID | Question |
|---|---|
| Q1 | Nothing here has been seen on a unit. What most needs it: the bright and dim keys of S17, START in MIDI sync (H11), total accent in tap write (T6) a half-finished tape load (H3), and the extra keys that cancel a tape operation (M55), which rest on how the key rows are wired |
| Q2 | The first ROM and Ver. 2: no image of either is known, so only their documented behaviour is given |


# Roland TR-909: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | TR-909 Owner's Manual | Dec 1983 (a scan, 43 PDF pages; the MIDI implementation chart is PDF p.41) | [Roland's manual archive](https://cdn.roland.com/assets/media/pdf/TR-909_OM.pdf) | specifications (p.39), patterns and tracks (p.10–17, p.24–32), tape (p.19–23), cartridge (p.33), sync (p.34–36), EXT INST (p.37), MIDI (p.38), the chart |
| D2 | TR-909 Service Notes | first edition, 15 Jun 1984, 16 pp. | [attachment on the RE-909 build wiki](https://dsl-man.atlassian.net/wiki/download/attachments/1147636/Roland-tr-909-service-notes.pdf?version=1&modificationDate=1674386617727&cacheVersion=1&api=v2) | specifications (p.1), parts and ICs (p.2), block diagram (p.4), port table and circuit text (p.5–6), factory reload, version check and change information (p.7), CPU board and decoder (p.8), voicing board (p.11), jacks and cartridge (p.12–13), MIDI implementation (p.14–15), SysEx (p.16) |
| D3 | Roland Service Information No. 100236 | 6 Feb 1985 | [synthfool.com scan](http://www.synthfool.com/docs/Roland/Roland_Service_bulletins/Roland_TR-909_100236_02061985.gif) | the v1.0 → v4.0 update and its reason |
| D4 | M-16C / M-64C memory cartridge instruction sheet | — | [synthfool.com](http://www.synthfool.com/docs/Roland/Roland_M16C_M64C_Instructions.pdf) | the cartridge |
| D5 | TR-909: how to restore the factory settings | Roland support article | [support.roland.com](https://support.roland.com/hc/en-us/articles/201937699-TR-909-How-to-Restore-the-Factory-Settings) (answers scripts with 403; read from a search snippet only) | the power-on factory reload |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Size (bytes) | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | TR-909 program ROM **v1.0** (IC609) | 8,192 | `a072469e7448c4a6096e007297e0467233bbe8563c1d40ae4e43c48cd6834501` | a community dump; [MAME's ROM set](https://github.com/mamedev/mame/blob/782b0468f98d4a28175ad349afe0afdeeb1ff3d6/src/mame/roland/roland_tr909.cpp) lists it as `tr909_v1.ic609` (SHA-1 `bcd754900574d1861034af8056574ffa77db3067`, CRC32 `bfb9682b`) |
| B2 | TR-909 program ROM **v4.0** (IC609) | 8,192 | `447998369992383e8e13748167f3bddcf597fd86ddaac7f65328ee8332bbbda3` | a community dump; [MAME's ROM set](https://github.com/mamedev/mame/blob/782b0468f98d4a28175ad349afe0afdeeb1ff3d6/src/mame/roland/roland_tr909.cpp) lists it as `tr909_v4.ic609` (SHA-1 `b94374e2cd6b5a6c405da4fa7793c98c0a6015c4`, CRC32 `a9b45f30`). Two independent dumps are byte-identical |

Roland never issued these as files; they are EPROM or mask-ROM contents. The three voice PCM ROMs (HN61256P C42,
C43, C44) were not studied. No firmware image, decoded image, dump or factory pattern data is included in this
repository.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | Ghidra 12.2 | disassembly and decompilation of both images as a µPD7810 |
| T2 | [aleph-void/Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare) v1.1.0, UPD78XX module | the µPD7810 processor module for Ghidra |
| T3 | a small µPD7810 disassembler written for this read, from the opcode tables of [MAME](https://github.com/mamedev/mame) | an independent check of every Ghidra instruction |
| T4 | an instruction-level diff written for this read | the 44 v1.0 → v4.0 code regions |
| T5 | a bank decoder written for this read | decoding banks, `.syx` dumps and cartridge images into the layout in [file-formats.md](file-formats.md); rebuilding v1.0's factory-loader output; comparing them byte for byte |

## Prior art

Each was read, none was run.

| ID | Project / write-up | What it covers |
|---|---|---|
| R1 | [lemus-dev/lemus](https://github.com/lemus-dev/lemus/tree/808eb8c4a17daa7f8b06089e2448f827dd687f2c/machines/tr909) (AGPL-3.0; read at commit `808eb8c`) | an emulator that runs the real v1.0 and v4.0 ROMs on a model of the board, and the deepest public read: a firmware write-up ([firmware.md](https://github.com/lemus-dev/lemus/blob/808eb8c4a17daa7f8b06089e2448f827dd687f2c/machines/tr909/docs/firmware.md), with a bank layout) and a research digest ([research.md](https://github.com/lemus-dev/lemus/blob/808eb8c4a17daa7f8b06089e2448f827dd687f2c/machines/tr909/docs/research.md): the test cartridge, v1.0 drift when slaved, flam timing measured on a unit). Some labels used in our disassembly came from it; the facts here were read again from the code |
| R2 | [Jacquot-SFE/tr-909-analysis](https://github.com/Jacquot-SFE/tr-909-analysis) | annotated disassembly listings of v1.0 and v4.0 |
| R3 | [MAME's TR-909 driver](https://github.com/mamedev/mame/blob/782b0468f98d4a28175ad349afe0afdeeb1ff3d6/src/mame/roland/roland_tr909.cpp) (skeleton, at commit `782b046`) | the memory map, the key matrix, the I/O latches, the ROM set and its hashes |
| R4 | [DDV 909 Librarian](https://sites.google.com/ddv.com/ddv-909-librarian) v1.52 | a SysEx bank-dump tool using the same opcodes and checksum; ships a factory `.syx` |
| R5 | [matrixsynth, "Roland TR-909 SysEx data patch tool" (2009)](https://www.matrixsynth.com/2009/11/roland-tr-909-sysex-data-patch-tool.html) | AudioRealism's `sysex909` and its 8,368-byte files |
| R6 | [matrixsynth, "Roland TR-909 with Ver 4 EPROM" (2008)](https://www.matrixsynth.com/2008/06/roland-tr-909-with-ver-4-eprom.html) | owners' comments on the v1, v2 and v4 ROMs |
| R7 | [R-Massive, the RZ-1 article](https://zine.r-massive.com/?p=4597) | the µPD7811 mode-pin table (MODE0/MODE1 high = ROM-less) |
| R8 | [Attack Magazine, interview with Atsushi Hoshiai](https://www.attackmagazine.com/features/interview/atsushi-hoshiai-the-man-behind-the-tr-909/) | who wrote the program, and the design team |
| R9 | [Addictive Instruments, Revolution 909](https://addictiveinstruments.fr/en/kits/1-revolution909.html) | an aftermarket replacement board (2024) with new firmware, keeping v1/v4 selectable |

On every other page, each of these is linked directly where it is mentioned.
