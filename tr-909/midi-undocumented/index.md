# Roland TR-909: undocumented MIDI

Everything the v1.0 and v4.0 firmware accepts or sends over MIDI that Roland's documents do not describe. All of it
was read from the code; **nothing here was tried on a unit**. Addresses are hexadecimal, for v4.0 unless marked v1.

## Summary

The 909's SysEx surface is small: the handshaked bank dump of the service notes and nothing else. There is no
device ID, no identity reply, and no parameter, panel or display access (opcodes `50`–`55` and `71` only;
`182F`–`18B3`) [code]. What is undocumented is how that dump and the MIDI thru behave:

- **Non-Roland SysEx passes through to MIDI OUT**, which the service notes say does not happen
  ([midi-documented.md](https://wiki.jamtronix.com/tr-909/midi-documented/index.md#where-the-unit-differs-from-the-documents), R10) [code; an indirect write
  to the gate bits is not fully excluded].
- **An M-64C cartridge can be read out over MIDI**: start playing from it, then request a dump [code].
- **Blocks load singly, in any order or subset**, and **the load mode stays open** after one handshake, so later
  blocks can be written without another handshake [code; read once].
- **v1.0 reboots on MIDI System Reset**; v4.0 ignores it [code].

What it should let you do, untried [inferred]: back up an M-64C over MIDI, and patch single 256-byte pages of a
bank (a pattern group's steps, the track area, the pattern headers) without sending the whole bank. See
[file-formats.md](https://wiki.jamtronix.com/tr-909/file-formats/index.md) for what each page holds.

## Messages

### The bank dump, beyond the documents

The documented message set is in [midi-documented.md](https://wiki.jamtronix.com/tr-909/midi-documented/index.md#sysex-the-bank-dump). These are the
behaviours the documents leave out. They come from the read of the data model, which was not checked by a second
read.

| ID | Behaviour | Where | Tag |
|---|---|---|---|
| X9 | **The cartridge is dumped when the 909 plays from it.** The page sent is (`FF33` & F0) + n, and `FF33` keeps the cartridge bit (40), so a dump reads `6000`/`7000` instead of RAM | `18C7`–`18D0` | code |
| X10 | **Blocks load singly, in any order or subset**: the destination page comes from each block's own `4n` byte, and nothing counts the blocks | `193C`–`194A` | code |
| X11 | **The load mode stays open** after one `50`/`51` handshake (`FF67` bit 5 is cleared only by a later `51`). The `52` data handler (`1928`) has **no running/track-play/cartridge test at all** — those live only in the `50`/`51` handlers — so a block is written whatever the play state | `18AD`, `186D`–`1872`, `1928` | code; how easily a running state is reached mid-load is the open part (whether a block can arrive during playback) |
| X12 | After every received block the track-play loop re-selects the track and re-runs the track-end check, so track ends are repaired after each block | `1928`–`192F` → `0504` → `03D0` → `03D9` | code |
| X13 | A block is sent or received **entirely inside the serial interrupt, by polling**, with interrupts off, so the sequencer timer is deferred about 166 ms a block (519 bytes × 320 µs). The stall is **per block** — the sequencer runs between blocks — not one freeze for the whole bank. **Step key 1 (and only step key 1)** aborts the transfer and warm-restarts the firmware, polled on every byte in both directions (see [boot-and-firmware.md](https://wiki.jamtronix.com/tr-909/boot-and-firmware/index.md#power-on-keys-and-other-entries), K6) | `199F`, `19B6`, `19C7`, `19E1`–`19FA` | code; the duration inferred |
| X14 | No identity request, no parameter or panel access, no display read: the dispatch knows opcodes `50`–`55` and `71` only, and everything else goes to the thru | `182F`–`18B3` | code |

### Thru and other receive details

| ID | Behaviour | Tag |
|---|---|---|
| U1 | **SysEx thru.** Every SysEx except the 909's own dump opcodes is re-sent to MIDI OUT from F0, including non-Roland SysEx; every channel message is merged too, accepted or not. The gate bits are set by no instruction and cleared at reset. Detail and addresses in [midi-documented.md](https://wiki.jamtronix.com/tr-909/midi-documented/index.md#where-the-unit-differs-from-the-documents), R10 | code; an indirect write to the gate bits not fully excluded |
| U2 | **EXT INST notes are skipped while a thru message is being forwarded** (`134D`–`1354`) | code |
| U3 | **Mode CCs count only with value 0 and only on exactly the receive channel** (not the mono range); 7E with value 0 means M = 1 (`1787`–`17AE`) | code |
| U4 | **v1.0 only: System Reset (FF) is a remote cold reboot** (v1 `1783`–`178F` → `02CB`). v4.0 only echoes FF | code |
| U5 | A received DIN sync clock is also sent out as F8 (`00BC`) | code |

### Standing goals

| ID | Goal | State |
|---|---|---|
| G1 | Factory / self-test / service modes | **Present, hardware only.** The **test-cartridge hook** calls code in a ROM cartridge signed `96 69` at reset; it is undocumented and no MIDI path reaches it. Two documented power-on keys: TRACK 1 = version LED; TRACK 1 + PATTERN 1 = factory reload, **a no-op on v4.0**. **v1.0 only: MIDI System Reset reboots the unit** (U4). A key during a SysEx transfer warm-restarts it (X13). **No self-test, no RAM check, and no SysEx that sets a flag and reboots** [code]. Details in [boot-and-firmware.md](https://wiki.jamtronix.com/tr-909/boot-and-firmware/index.md) |
| G2 | Remote panel: read the screen | **Absent.** No message returns display, LED or key state; the SysEx surface is the bank dump only (X14). The nearest thing is the dump itself, which reads the whole data model and even a cartridge (X9) [code] |
| G3 | Remote panel: inject a key | **Absent.** Keys are read only from `4000`. Received FA/FB/FC set request bits 3–5 of the event byte `FF21`, the same byte that carries the panel's START, STOP/CONT, SCALE and foot-switch edges, but on bits of their own: that is the ordinary transport, not key injection. No other route from MIDI to key events was seen in the serial interrupt (`162F`–`19C0`). Writing pattern data block by block (X10, X11) is the nearest thing to remote editing [code] |
| G4 | Anything else undocumented | **Present** [code]: the SysEx and channel-message thru (U1, contradicts SN p.15); v4.0 ignoring System Reset (contradicts the chart); AN1 as the cartridge sense (contradicts SN p.5, see [hardware.md](https://wiki.jamtronix.com/tr-909/hardware/index.md#ports-and-analog-inputs)); the cartridge dump (X9); blocks in any order and the load mode left open (X10, X11); track ends re-checked after each block (X12); the bank byte layout and the tape format ([file-formats.md](https://wiki.jamtronix.com/tr-909/file-formats/index.md)); SCALE clears the pattern's shuffle ([hardware.md](https://wiki.jamtronix.com/tr-909/hardware/index.md#panel)); EXT notes skipped during thru (U2); the mode-CC rules (U3); the v1.0/v4.0 differences ([boot-and-firmware.md](https://wiki.jamtronix.com/tr-909/boot-and-firmware/index.md#v10--v40-every-code-difference)). There is no USB |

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
  [file-formats.md](https://wiki.jamtronix.com/tr-909/file-formats/index.md); run on the factory `.syx` shipped with the
  [DDV 909 Librarian](https://sites.google.com/ddv.com/ddv-909-librarian), all 16 block checksums come out good.
- µPD7810 pitfall, as general advice: most compare and bit-test instructions *skip the next instruction* when their
  condition holds, and a run of `MVI A` loads executes only the first; read every branch with that in mind.

## Open questions

| ID | Question | How to settle |
|---|---|---|
| Q1 | Confirm on a real 909 that SysEx is passed to MIDI OUT (U1). The firmware does (code), and that is all [lemus-dev/lemus](https://github.com/lemus-dev/lemus/blob/808eb8c4a17daa7f8b06089e2448f827dd687f2c/machines/tr909/docs/research.md) would show too if its host wrapper did not strip SysEx on both sides; only an untested step remains | send `F0 7D 00 F7` to a 909 and watch MIDI OUT, or feed SysEx straight to the emulator core, bypassing the wrapper |
| Q2 | A `52` data block has no play-state gate (X11), so it would be written during playback and stall it (X13) — but the `50` handshake that opens load mode requires the unit stopped, so a block can only arrive during playback if a Start lands between blocks. Does that happen? | emulator (it would stall a real unit's playback) |
