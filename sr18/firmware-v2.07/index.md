# SR-18 / XR20 "V2.07": an unofficial firmware with a SysEx monitor

**V2.07 is not an Alesis release.** It is stock Alesis SR-18 firmware **V1.02** (the last official build) with a
small SysEx **monitor** spliced in, and its on-screen version string set to **`V2.07`** so you can tell at the
panel which build is running. Everything else is byte-for-byte stock. The monitor adds four commands over MIDI —
**ping, peek, poke, call** — and nothing else:

- **ping** — is the monitor running? (a stock unit ignores it);
- **peek** — read memory: SDRAM, L1 data, memory-mapped registers and the memory-mapped flash (**not L1 instruction
  memory**: a peek at `0xFFA08000` gets no reply and hangs the unit [measured 25 Dec 2026]);
- **poke** — write any address (RAM or memory-mapped);
- **call** — run the routine at any address and read back its result.

A stock SR-18 has **no read command of any kind** — nothing in its MIDI surface ever replies with memory or
parameters ([midi-undocumented.md](https://wiki.jamtronix.com/sr18/midi-undocumented/index.md)). The monitor is what turns that into a yes, and it is
the first custom firmware for this platform (the LD32 board, shared by the SR-18 and the Akai XR20). With peek,
poke and call you can read the whole device, set things the panel-only menus never exposed to MIDI (e.g. a layer's
receive channel, below), and even **reflash the application over MIDI from normal running mode** (see
[Reflashing over MIDI](#reflashing-over-midi-f7)). The point is to explore and operate a running unit over MIDI
without a new flash for every experiment.

Like our [EOS 4.63](https://wiki.jamtronix.com/e6400/eos-4.63/index.md) for the E-mu E6400 and [PyraOS 4.03-M3](https://wiki.jamtronix.com/pyramid/pyraos-4.03-m6/index.md) for the
Squarp Pyramid, V2.07 is distributed as a **patch you apply to your own stock image, never as an image**: the
[patcher](#the-patcher) below holds only our added bytes, the addresses they go to, and SHA-256 hashes, and it
needs your own copy of Alesis' stock `ld32-app-1.02.syx`.
A ready host CLI that talks to the monitor is [jonnosan/jtx-remote](https://github.com/jonnosan/jtx-remote)'s
`sr18` plugin: ping/peek/poke/call and the channel-set, building and sending this firmware from your stock file,
copying the sound ROM, writing samples and user data, and the remote panel. The patcher below is the
self-contained reference.

> **Flashing anything here can brick the unit.** Alesis' *own* V1.02 update bricked units mid-transfer for
> several owners ([boot-and-firmware.md](https://wiki.jamtronix.com/sr18/boot-and-firmware/index.md), U4). Use a shelved / spare unit, never one in
> service; flash over a clean USB-MIDI link; keep your stock `ld32-app-1.02.syx` — resending it is the way back.
> poke writes any address and call runs any code, so both can crash or corrupt a running unit. The monitor itself
> does not write flash; the [reflash path](#reflashing-over-midi-f7) does, and is the sharpest edge here.

## Status

Built off line and run in a Blackfin simulator, then flashed and exercised on one SR-18. Every row below was
confirmed on the real unit on **18 Dec 2026** unless its tag says otherwise. The unit runs V2.07 now; stock V1.02
reflashes at any time (see [Installing](#installing)).

| ID | Item | Result | Tag |
|---|---|---|---|
| T1 | Flashed by the stock update path | the V2.07 `.syx` was accepted on the boot loader's hold-REC download path exactly like a stock update, and the unit booted it | measured 18 Dec 2026 |
| T2 | ping | a stock unit never answers; V2.07 replies with a monitor id (revision `0x01`, signature `'M'` = `0x4D`) | measured 18 Dec 2026 |
| T3 | peek | reads of SDRAM, L1 data and the memory-mapped flash all returned the expected bytes (the app region of flash read back byte-for-byte against the decoded image) | measured 18 Dec 2026 |
| T4 | poke | wrote and read back SDRAM bytes; a poked layer-channel byte changed MIDI reception at once (below) | measured 18 Dec 2026 |
| T5 | call | calling firmware routines returned their result in D0; used to drive the setup-save and the reflash/reboot helpers below | measured 18 Dec 2026 |
| T6 | Channel set | a guest layer's receive channel set over MIDI, with nobody at the panel, and made to survive a power-cycle | measured 18 Dec 2026 |
| T7 | Reflash over MIDI | one app flash sector reprogrammed over MIDI from normal running mode (no keys held), read back and verified, and the unit rebooted onto the new build by the watchdog — fully hands-free | measured 18 Dec 2026 |
| T8 | Off line | the monitor was assembled, disassembled, and run in a Blackfin simulator before it was flashed; the flash writer was proven against a simulated AMD/Spansion NOR before any hardware | code (simulated) |
| T9 | Sound-ROM write on the unit | 128 KB sectors rewritten by an on-unit read-modify-write and checked by hash: 57 sectors (a 106-sample bank and 88 keymaps) in 81 minutes over DIN, and the whole 32 MB sound ROM compared with a dump in 27 s ([below](#operating-a-unit-remotely)) | measured 19–20 Dec 2026 |
| T10 | User memory written directly | a restore image (patterns, songs, Drum Sets, setup) written into the serial flash with no RESTORE mode at the panel; it mounted at the next boot with every block kept | measured 19 Dec 2026 |
| T11 | Remote panel | screen text read, keys pressed, and a song played from the top on the unit's own tempo, with nobody at the unit | measured 19 Dec 2026 |

## Checking which version is running

V2.07 shows **`V2.07`** on the hidden version page (hold **SYSTEM SETUP** at power-on; stock reads `V1.02`). Over
MIDI, **ping**: a V2.07 unit replies `F0 00 00 0E 2D 08 40 01 4D F7` (monitor revision `0x01`, signature `'M'`); a
stock unit ignores command `0x08` and says nothing. The ping's revision byte is the monitor protocol's own id and
is unrelated to the `V2.07` version string. [measured 18 Dec 2026]

## Installing

1. Get your own stock Alesis **V1.02** update file, `ld32-app-1.02.syx` (407,845 bytes, SHA-256 in
   [sources.md](https://wiki.jamtronix.com/sr18/sources/index.md) R2). It was distributed behind a name-and-email form; an owner's copy is the usual
   source (sources.md R1).
2. Save the [patcher](#the-patcher) as `sr18-v2.07-patch.py` and run
   `python3 sr18-v2.07-patch.py ld32-app-1.02.syx ld32-app-v2.07.syx`. It refuses any file that isn't byte-for-byte
   stock V1.02 and checks its own output against a known SHA-256.
3. Flash `ld32-app-v2.07.syx` the way Alesis documents for a V1.02 update: **hold REC at power-on** until the
   screen reads `Download Ready`, then send the `.syx` from a computer (SysEx Librarian on a Mac, MIDI-OX on
   Windows) over a **clean USB-MIDI link** — not a noisy DIN run.
4. Confirm it took: **ping** answers (above), and SYSTEM SETUP shows `V2.07`. That is not proof that every byte
   landed: the boot loader can skip part of a block and carry on ([boot-and-firmware.md](https://wiki.jamtronix.com/sr18/boot-and-firmware/index.md), U7).
   Wait 4 s after each sector-start block (U8), and compare the flash with the image (jtx-remote
   `sr18 firmware-verify`); if anything differs, send the whole file again.

[jonnosan/jtx-remote](https://github.com/jonnosan/jtx-remote) does steps 2 and 3 as `sr18 firmware-build STOCK OUT`
(the same edits, checked the same way) and `sr18 firmware-send FILE` (stock 1.02 or V2.07 only, paced to the DIN
line); the same pacing has flashed a unit over DIN interfaces as well as over USB.

**Recovery.** The update runs in the **boot loader**, below the application and untouched by V2.07, so a bad app is
always re-flashable: put stock `ld32-app-1.02.syx` back on and flash it the same way. If the user filesystem is
also wrong, the **SAVE/COPY + ERASE at power-on** factory reset remounts it ([boot-and-firmware.md](https://wiki.jamtronix.com/sr18/boot-and-firmware/index.md),
B2). V2.07 writes only the application region of flash; the boot loader and the factory sample ROM are left alone.

## The SysEx monitor protocol

Every message carries the SR-18 header `F0 00 00 0E 2D` (the Akai XR20 header `F0 47 6E` reaches the same code;
replies use the SR-18 header). The monitor's command byte is **`0x08`** — the lowest value the stock parser
rejects, so it can never collide with a stock message. The byte after it is the **op**. Numbers on the wire are
**7-bit, least-significant-septet first** — matching the stock firmware's own value encoding — an **address is 5
bytes** (35 bits, enough for the full 32-bit Blackfin space) and a **length is 2 bytes**. Raw data (peek replies,
poke payloads) travels as **nibble pairs, high nibble first**, two wire bytes per data byte, so a data byte can
never look like `F7`.

| Dir | Message | Meaning | Tag |
|---|---|---|---|
| H→D | `08 00` | **ping** | measured 18 Dec 2026 |
| D→H | `08 40 <ver> <sig>` | ping reply: monitor revision + signature `'M'` | measured 18 Dec 2026 |
| H→D | `08 01 a0..a4 n0 n1` | **peek** `n` bytes from `addr` | measured 18 Dec 2026 |
| D→H | `08 41 a0..a4 n0 n1 <2n nibbles>` | peek reply: the bytes | measured 18 Dec 2026 |
| H→D | `08 02 a0..a4 n0 n1 <2n nibbles>` | **poke** `n` bytes to `addr` (any address; no floor) | measured 18 Dec 2026 |
| D→H | `08 42 a0..a4 <sum7>` | poke reply: 7-bit sum of the bytes written, read back | measured 18 Dec 2026 |
| H→D | `08 03 a0..a4` | **call** the routine at `addr` (entered with its two argument registers zeroed) | measured 18 Dec 2026 |
| D→H | `08 43 d0..d4` | call reply: the routine's 32-bit result (D0) | measured 18 Dec 2026 |
| D→H | `08 7F <op>` | error: the op was malformed or unknown | measured 18 Dec 2026 |

The monitor builds each reply in a small buffer and feeds it to the firmware's own one-byte UART-send routine
(runtime `0x1569c`) — the same routine the stock backup uses, called from the same main-loop context, so it is
safe to call synchronously. Keep peek/poke payloads modest (the stock assembled-SysEx buffer is ~128 bytes) and
let the host library chunk larger transfers.

A minimal host side, as bytes (any `python-rtmidi`-style port; no dependencies of ours):

```python
SR18 = [0x00, 0x00, 0x0E, 0x2D]          # replies use this header; XR20 sends 0x47,0x6E instead
MON  = 0x08

def sept(v, n):                          # n 7-bit bytes, least-significant first
    return [(v >> (7 * i)) & 0x7F for i in range(n)]

def nibs(data):                          # each byte as two 7-bit bytes, high nibble first
    return [x for b in data for x in (b >> 4, b & 0x0F)]

def ping():                 return [0xF0, *SR18, MON, 0x00, 0xF7]
def peek(addr, n):          return [0xF0, *SR18, MON, 0x01, *sept(addr, 5), *sept(n, 2), 0xF7]
def poke(addr, data):       return [0xF0, *SR18, MON, 0x02, *sept(addr, 5), *sept(len(data), 2), *nibs(data), 0xF7]
def call(addr):             return [0xF0, *SR18, MON, 0x03, *sept(addr, 5), 0xF7]

def unsept(b, n):           return sum(x << (7 * i) for i, x in enumerate(b[:n]))
def unnib(b):               return bytes((b[i] << 4) | b[i + 1] for i in range(0, len(b) - len(b) % 2, 2))

def read_peek(reply):       # a 0x41 reply -> bytes (strip F0..header..08 41 a0..a4 n0 n1 ... F7)
    body = reply[6:-1]      # drop F0+header(5)=6 and trailing F7
    return unnib(body[1 + 5 + 2:])   # drop op(1) + addr(5) + len(2)
```

## How it is spliced in

The decoded image is a **Blackfin boot stream** that loads the application to SDRAM and L1
([boot-and-firmware.md](https://wiki.jamtronix.com/sr18/boot-and-firmware/index.md), F7). Instruction protection is off in this firmware (it never
programs the instruction CPLBs), so **any loaded SDRAM address is executable** — which lets the monitor live
*inside* the existing image rather than as an appended block the boot loader wouldn't scatter in. V2.07 makes three
changes to the flat image and nothing else:

| ID | Image offset | Stock there | V2.07 | What it does | Tag |
|---|---|---|---|---|---|
| C1 | `0x13A8A` | `30 60` | `40 60` | **parser**: one immediate in the command-byte test, so the parser accepts command `0x08` and accumulates its payload to `F7` like a backup packet | code |
| C2 | `0x0D3B2` | `08 08 ED 17` | a `JUMP.L` | **dispatcher**: in the handler for the assembled-SysEx message (`FUN_d368`, runtime `0xd39e`), a 25-bit `JUMP.L` to the monitor; it replicates the two instructions it displaces (resume the stock `0x07` path, else return) and adds `command 0x08 → the monitor` | code |
| C3 | `0x3E338` (runtime `0x004255E4`) | 512 bytes of assert-string text | the 512-byte monitor blob | the monitor itself: the dispatcher trampoline, ping/peek/poke/call, and the reply builder | code |

The monitor is placed over **expendable assert-string rodata** — a loaded SDRAM data block of plain text the
firmware only ever prints on a crash — so the image stays **exactly stock length** (it still ends at flash
`0x6FFD0`) and flashes like stock. The patcher checks that region really is string bytes before overwriting it.
The one further change is the five version-string bytes at image `0x42AF4` (`V1.02` → `V2.07`); there is **no
firmware-version gate** in the boot loader ([boot-and-firmware.md](https://wiki.jamtronix.com/sr18/boot-and-firmware/index.md)), so this is cosmetic —
a visible marker, not a requirement.

## Setting a layer's MIDI channel over MIDI

A stock SR-18 has no MIDI way to set a layer's receive channel — there is no channel property in the
set-parameter surface, so it is panel-only ([midi-undocumented.md](https://wiki.jamtronix.com/sr18/midi-undocumented/index.md)). The monitor does it
host-side over poke, with nobody at the panel:

1. **peek** the `Setup` struct (runtime `0x42EE90`) to read the current per-layer channels. The layer headers tile
   16 bytes each from `Setup + 0x14` as `[channel, IN, OUT, NOTEMAP]`, so the channel bytes are **`0x42EEA4`**
   (drums), **`0x42EEB4`** (perc), **`0x42EEC4`** (bass), 1-based (0 = OMNI). [code]
2. **poke** the layer's channel byte. The reception path computes `Setup + layer*16` and reads `+0x14` directly,
   so the change takes effect at once — no re-cache. [code; measured 18 Dec 2026]
3. To make it **survive a power-cycle**, **call** the firmware's own **no-argument** setup-save handler (runtime
   `0xF67A`): it serialises the setup (via `SetupToStored`) and writes the setup file to the serial flash — the
   same path the panel SAVE uses, so it is safe by construction. The no-argument form matters because the monitor's
   call enters a routine with its argument registers zeroed. Without this a poked channel reverts on the next boot.
   [code; measured 18 Dec 2026 (survives), 25 Dec 2026 (reverts without it)]

This writes only the setup file on the serial filesystem flash; it does not touch patterns, songs or the sample
ROM. The same peek/poke/call trio reaches the rest of the device the same way.

## Reflashing over MIDI (F7)

The application runs from SDRAM and L1, not from the NOR flash — the NOR is only the boot *source*, copied to RAM
at power-on. So a small routine placed in SDRAM can **erase and reprogram the NOR while the app runs**, and the
monitor can place it (poke) and run it (call). This gives a reflash of the application **over MIDI, from normal
running mode, with no keys held** — and, with a watchdog reset, a hands-free reboot onto the new build. It was
built off line, proven against a simulated flash, then **run on the unit** (18 Dec 2026): one app sector
reprogrammed over MIDI, read back, and self-rebooted (T7).

**The flash.** The application and boot loader live in an **AMD/Spansion command-set parallel NOR**, memory-mapped
into the Blackfin async bank at `0x20000000` (flash offset *N* reads at `0x20000000 + N`). It is a 32 MB part
(`FLASH_BYTES = 0x2000000`) in 32 × 1 MB banks (`FLASH_NUM_BANKS = 0x20`), the active bank selected by a register
at `0x20100000`; the boot loader (`0x0`–`0x1FFFF`) and the app (`0x20000`–`0x6FFD0`) are in bank 0. Command cycles
go to **word** offsets `0x555` / `0x2AA` (byte addresses `0x20000AAA` / `0x20000554`). This protocol was read off
the unit's own boot loader through the monitor and disassembled — our own reverse engineering, not a service
manual. [code; measured 18 Dec 2026 (app region proven by peek)]

- **Sector erase:** `AA→0x555, 55→0x2AA, 80→0x555, AA→0x555, 55→0x2AA, 30→sector`, then poll to completion.
- **Page program** (32-byte / 16-word page): `AA→0x555, 55→0x2AA, 25→page, (nwords−1)→page, <16 words>, 29→page`,
  then poll.

**The RAM writer** ([`flashwrite.S`](#the-flash-writer-flashwrites) below) replicates those two sequences,
self-contained because the boot loader's own flash helpers are not resident in normal running mode. It **masks
interrupts** around each operation (so no audio or MIDI interrupt reads the busy NOR, which would return status
instead of code), toggles the flash write-enable GPIO, and polls the DQ6 toggle bit for completion with an
iteration cap so a stuck chip cannot hang the unit. It is poked into free SDRAM (`0x1FD000`; the watchdog routine at `0x1FD500`), its parameters
(op, flash offset, source pointer, word count) poked into a small block, and invoked by **call**.

**The flow (host side, through the monitor):** poke the writer and a page buffer into SDRAM; per sector in the app
region, call erase then call program for each page; **peek the NOR back and compare to the image** before trusting
it; then reboot.

**The reboot.** `RAISE 1` (the usual software way to force the reset event) **hangs this firmware**, so the
self-reboot uses the **watchdog** ([`wdreset.S`](#the-watchdog-reboot-wdresets)): set a short `WDOG_CNT`
(`0xFFC00204`), then `WDOG_CTL` (`0xFFC00200`) `= 0x0000` (reset event, enabled), and the chip resets a few ms
later and re-runs the boot ROM — independent of the reset vector. It is **not fully reliable**: in about one in
three or four uses the unit came back to a frozen page with every button dead and needed a power-cycle
[measured 19–20 Dec 2026 (about 7 uses); again 23 Dec 2026]. A power-cycle is the dependable way to reboot after a write. The watchdog registers are ordinary system
registers (`0xFFC002xx`), safe to touch; the Blackfin **core** registers (`0xFFE00000`+) are not — a byte access
there faults and halts the firmware, so the monitor's host library refuses that region.

**Why this doesn't lower the recovery floor.** The writer touches **only the app region** (`0x20000`–`0x6FFD0`);
in a reflash it never writes the boot loader (`0x0`–`0x1FFFF`) or the sample banks (keep the unit silent meanwhile). A botched app write therefore still leaves
the boot loader's hold-REC → `Download Ready` path working, so resending stock `ld32-app-1.02.syx` always recovers.
Verify-before-reboot means a bad write aborts with the unit still in that recoverable state. Erasing or
programming flash is the single most dangerous thing here; do it only on a spare unit.

## Operating a unit remotely

With the monitor and the flash writer above (the writer's sub-ops 3 to 8, reached through the monitor's call, not monitor ops), a unit can be loaded and played with nobody at it. Every
fact here is from the firmware and was checked on one unit on 19-20 Dec 2026 unless its tag says otherwise.

**Do not put code or parameters in the app's data block** (`0x425270`–`0x42E6E2`), even where it looks like assert
text: it also holds menu jump tables. A writer at `0x425D00` with its parameters at `0x426000` froze the unit as soon
as RECORD SETUP was opened [code; measured 19 Dec 2026].

**RAM to use, and to avoid.** The SDRAM is 2 MB in each 4 MB bank, and the upper half of each bank repeats the
lower ([hardware.md](https://wiki.jamtronix.com/sr18/hardware/index.md)) [code; measured 21 Dec 2026]. So `0x200000` is the app's own code: 11 pokes in
a row from `0x200000` were stored and confirmed, and the 12th, at `0x200210`, never replied and left the monitor
dead until a power-cycle [measured 19 Dec 2026] — it had overwritten the battery-message handler at `0x212`, which the main
loop runs every 10 ticks, while the first eleven had only overwritten backup code that doesn't run while idle
[code]. Likewise `0x300000` is `0x100000`, inside the sequencer's event pool (`0x1E9B8`-`0x1F35B8`) [code]. The only
SDRAM nothing uses is `0x1F35B8`-`0x1FFFFF`, about 48 KB [code]: stage there, 32 KB at a time
(`0x1F4000`-`0x1FBFFF`). A quick read-only check of the mirror: `0x62EB30` and `0x42EB30` both hold the screen
text.

**The sound ROM, one 128 KB sector at a time** ([sound-rom.md](https://wiki.jamtronix.com/sr18/sound-rom/index.md)): check the sector's hash (op 5) is the
one expected for what is there (else nothing is erased), erase it (op 0), then for each 32 KB piece stage the new
bytes in RAM (poking only the 48-byte chunks that differ from what the buffer already holds), check the buffer's
hash, program the piece (op 3) and check its hash in the flash; finally check the whole sector. A stop after the
erase leaves the sector part-written, to be written again (the host has the image) or rebuilt from a dump. The
measurements below were made staging whole sectors at `0x300000`, which works but, by the mirror, borrows part of
the event pool until the next reboot. Hashing 128 KB on the unit takes about 0.3 s
against about 110 s to read it back over MIDI, so the whole 32 MB can be compared with a dump in 27 s. A sector
with 1,598 changed chunks took 73 s; writing page by page from the host took about 8.5 minutes. Playing samples
re-latches the flash bank, so keep the sequencer stopped and send no notes during a write: the writer below does not
set the bank itself, and an erase that lands in bank 0 can take the boot loader with it (shown in a simulator). [measured 19–20 Dec 2026]

**User memory without RESTORE mode.** The patterns, songs, Drum Sets and setup live in a separate serial flash of
16,384 blocks of 64 bytes (1 MB; the filesystem pointer is at `0x42EBE0`, its block count at +4). What the stock
SysEx restore does is write packet *n*'s 64 bytes at offset *n* × 64 through the firmware's page writer
(`0x100EE`: it reads each 256-byte page, skips it if equal, else programs or erase-writes it), then fill every
later block with `0xFF`. Op 6 calls the same writer from a RAM image, op 7 reads the result back for hashing, and
at the next boot the unit mounts it as if restored. [code; measured 19 Dec 2026]

**Keys.** The main loop posts a key as the message broadcast `0xFFA09A8C(0x200000, code)` for down and
`(0x200001, code)` for up; op 8 makes the same call. The code is the key matrix row × 8 + column + 1 (the scan
interrupt keeps one byte per row at `0x42EF34`). Pressed one at a time from the Pattern Play page of a freshly
booted unit, reading the screen after each: [measured 19 Dec 2026; names inferred from the screen]

All rows: measured 19 Dec 2026 (each code sent to a booted unit, screen read after); names inferred from the screen, unless a row says otherwise.

| ID | Code | What it did |
|---|---|---|
| K1 | 1 | PRESET / USER |
| K2 | 2 | PATTERN / SONG (to the Song page) |
| K3 | 3-7, 11-15 | the digits 1-5 and 6-9, 0 |
| K4 | 8 | no visible change |
| K5 | 9 (`0x09`) | RECORD SETUP [code] |
| K6 | 10 | DRUM SET page |
| K7 | 16 | next pattern (INC, or the dial) |
| K8 | 17 (`0x11`) | EFFECTS page |
| K9 | 18 (`0x12`) | ERASE: no visible change |
| K10 | 19 (`0x13`) | **PLAY**: starts, pauses, resumes. A stopped song starts from its first step |
| K11 | 20 (`0x14`) | **STOP**: stops; the next PLAY starts from the top |

K10 and K11 were confirmed on the unit on 23–24 Dec 2026. Other codes: `0x18` SAVE/COPY, `0x19` SYSTEM SETUP, `0x29`
REC; the whole matrix is in [hardware.md](https://wiki.jamtronix.com/sr18/hardware/index.md#the-panel-keys-named) [code].

**Held keys.** Some handlers test whether the key is still held, in the debounced bitmap at `0x42EF44`. An injected
STOP without that bit spins in its handler and the `call` never replies [measured 19 Dec 2026]. The other way in: the
firmware takes "pressed" as the raw rows (`0x42EF34` + row) XOR the idle bytes (`0x42EF3C` + row, written only at
boot), so flipping a key's idle bit and flipping it back makes its own scan produce the press, the held state and the
release [code; measured 23 Dec 2026].

**Screen.** The display's text is kept at `0x42EB30` (a copy at `0x42EB60`) [measured 19 Dec 2026]. The indicator
words (the printed legends that light) are at `0x42EB58`, their copy for the glass at `0x42EB88`, little-endian
[code; measured 25 Dec 2026].

**Transport by direct call.** Locate `0x153A0(0, ticks)` (only while stopped), start `0x15276(0)`, stop
`0x1530E(0)`, continue `0x1534E(0)`, each through op 8. Argument 0 is the panel's own path, so it skips the CLOCK IN
check and the song runs on the unit's own tempo; locate 0 then start plays the current song or pattern from the top.
(A MIDI Start instead needs CLOCK IN on and then waits for clock: [midi-documented.md](https://wiki.jamtronix.com/sr18/midi-documented/index.md), R8.)
[measured 19 Dec 2026]

## Source of the added code

Blackfin assembly, assembled with GNU binutils' `bfin-elf-as` / `-ld` / `-objcopy`. The monitor is the 512-byte
blob the [patcher](#the-patcher) embeds; the flash writer and the watchdog-reboot are poked into RAM at run time by
the reflash flow, not part of the flashed image. All addresses, offsets and calling conventions are from the
firmware image and our own reverse engineering — no service manual.

### The monitor (`monitor.S`)

Entry (`_tramp`) is at the blob's offset 0, reached by the `JUMP.L` at C2. There the firmware has already loaded
`R0 = 7`, `R1 = buf[0]` (the command byte), `P5 = {bufptr, length}`. `command 7` resumes the stock path, `command
8` is the monitor, anything else returns as stock would. The monitor reads `op = bufptr[1]`, dispatches, and
replies through the UART routine at `0x1569c`.

```asm
/*
 * SR-18 / XR20 "V2.07" — SysEx monitor (ping/peek/poke/call). Blackfin, position-independent.
 * Placed in-place over assert-string rodata at runtime 0x004255E4; instruction CPLBs are off, so it
 * runs there. _tramp is the JUMP.L target from the assembled-SysEx handler FUN_d368 (runtime 0xd39e):
 * R0 = 7, R1 = buf[0], P5 = {bufptr,length}. All addresses are from the image + our RE, no manual.
 *
 * Wire (replies use the SR-18 header F0 00 00 0E 2D 08):
 *   08 00                         -> 08 40 <ver> <sig>            ping
 *   08 01 a0..a4 n0 n1            -> 08 41 a0..a4 n0 n1 <2n nibs>  peek
 *   08 02 a0..a4 n0 n1 <2n nibs>  -> 08 42 a0..a4 <sum7>          poke
 *   08 03 a0..a4                  -> 08 43 d0..d4                 call
 *   08 <other>                    -> 08 7F <op>                   error
 * Numbers 7-bit LSB-first (addr 5 bytes, len 2); data bytes as nibble pairs, high nibble first.
 */
	.text
	.equ	UART_TX, 0x0001569c	/* send one byte, R0 = byte; main-loop safe */
	.equ	MON_VER, 0x01		/* monitor revision */
	.equ	MON_SIG, 0x4d		/* 'M' */

/* ===== trampoline: JUMP.L target from FUN_d368 (runtime 0xd39e). R0 = 7, R1 = buf[0], P5 = bufstruct ===== */
	.global	_tramp
_tramp:
	CC = R1 == R0;			/* buf[0] == 7 ? (R0 still 7 from the firmware) */
	IF !CC JUMP .Lnot7;
	P1.L = 0xd3a2; P1.H = 0x0000;	/* ==7: resume the stock property path */
	JUMP (P1);
.Lnot7:
	R2 = 8;
	CC = R1 == R2;
	IF !CC JUMP .Lign;		/* not 7, not 8 -> ignore, as stock does */
	R1 = P5;			/* ==8: the monitor (R1 = bufstruct) */
	CALL _monitor;
	P1.L = 0xd3a8; P1.H = 0x0000;	/* return via FUN_d368's epilogue */
	JUMP (P1);
.Lign:
	P1.L = 0xd37a; P1.H = 0x0000;	/* FUN_d368's not-ours return path */
	JUMP (P1);

/* ===== _monitor(R1 = bufstruct): [P5+0]=bufptr -> buffer[0]=cmd(8); [P5+4]=length ===== */
	.global	_monitor
_monitor:
	LINK 0x10;
	[--SP] = (R7:4, P5:3);
	P1 = R1;
	P3 = [P1 + 0];			/* P3 = bufptr -> buffer[0] = cmd */
	R7 = B[P3 + 1] (Z);		/* R7 = op */
	CC = R7 == 0; IF CC JUMP .Lping;
	CC = R7 == 1; IF CC JUMP .Lpeek;
	CC = R7 == 2; IF CC JUMP .Lpoke;
	CC = R7 == 3; IF CC JUMP .Lcall;
/* ---- error: 7F <op> ---- */
	CALL _reply_head;
	R0 = 0x7f (Z); CALL _tx;
	R0 = R7;       CALL _tx;
	JUMP .Lfin;
/* ---- ping: 40 <ver> <sig> ---- */
.Lping:
	CALL _reply_head;
	R0 = 0x40 (Z); CALL _tx;
	R0 = MON_VER;  CALL _tx;
	R0 = MON_SIG (Z); CALL _tx;
	JUMP .Lfin;
/* ---- peek: 41 a0..a4 n0 n1 <2n nibbles> ---- */
.Lpeek:
	P0 = P3; P0 += 2;		/* -> a0 */
	CALL _dec5;  R4 = R0;		/* addr */
	CALL _dec2;  R5 = R0;		/* n */
	CALL _reply_head;
	R0 = 0x41 (Z); CALL _tx;
	R0 = R4; CALL _emit5;
	R0 = R5; CALL _emit2;
	P4 = R4;
.Lpeek_loop:
	CC = R5 == 0; IF CC JUMP .Lfin;
	R6 = B[P4++] (Z);		/* byte in R6 (callee-saved across _tx) */
	R0 = R6 >> 4;        CALL _tx;	/* high nibble */
	R0 = R6 << 28;
	R0 = R0 >> 28;       CALL _tx;	/* low nibble */
	R5 += -1;
	JUMP .Lpeek_loop;
/* ---- poke: 02 ... -> 42 a0..a4 <sum7> ---- */
.Lpoke:
	P0 = P3; P0 += 2;
	CALL _dec5;  R4 = R0;		/* addr */
	CALL _dec2;  R5 = R0;		/* n; P0 -> first nibble */
	P4 = R4;
	R6 = 0;				/* 7-bit sum */
.Lpoke_loop:
	CC = R5 == 0; IF CC JUMP .Lpoke_done;
	R0 = B[P0++] (Z); R0 <<= 4;	/* high nibble */
	R1 = B[P0++] (Z); R1 <<= 28; R1 >>= 28;	/* low nibble */
	R0 = R0 | R1; R0 = R0.B (Z);
	B[P4++] = R0;
	R6 = R6 + R0;
	R5 += -1;
	JUMP .Lpoke_loop;
.Lpoke_done:
	CALL _reply_head;
	R0 = 0x42 (Z); CALL _tx;
	R0 = R4; CALL _emit5;
	R0 = R6 << 25; R0 = R0 >> 25; CALL _tx;	/* sum & 0x7f */
	JUMP .Lfin;
/* ---- call: 03 a0..a4 -> 43 d0..d4 ---- */
.Lcall:
	P0 = P3; P0 += 2;
	CALL _dec5;  R4 = R0;		/* target */
	P1 = R4;
	R0 = 0; R1 = 0;
	CALL (P1);
	R4 = R0;			/* d0 */
	CALL _reply_head;
	R0 = 0x43 (Z); CALL _tx;
	R0 = R4; CALL _emit5;
	JUMP .Lfin;
.Lfin:
	R0 = 0xf7 (Z); CALL _tx;	/* end of SysEx */
	(R7:4, P5:3) = [SP++];
	UNLINK;
	RTS;

/* ===== helpers ===== */
_tx:					/* send R0 (one 7-bit byte) via UART_TX (ABI-clean) */
	[--SP] = RETS;
	P1.L = 0x569c; P1.H = 0x0001;	/* 0x1569c */
	CALL (P1);
	RETS = [SP++]; RTS;
_reply_head:				/* F0 00 00 0E 2D 08 */
	[--SP] = RETS;
	R0 = 0xf0 (Z); CALL _tx;
	R0 = 0x00 (Z); CALL _tx;
	R0 = 0x00 (Z); CALL _tx;
	R0 = 0x0e (Z); CALL _tx;
	R0 = 0x2d (Z); CALL _tx;
	R0 = 0x08 (Z); CALL _tx;
	RETS = [SP++]; RTS;
_emit5:					/* R0 as 5 bytes, 7 bits each, LSB first */
	[--SP] = RETS; [--SP] = (R7:6);
	R6 = R0; R7 = 5;
.Lemit5_loop:
	R0 = R6 << 25; R0 = R0 >> 25; CALL _tx;
	R6 >>= 7; R7 += -1;
	CC = R7 == 0; IF !CC JUMP .Lemit5_loop;
	(R7:6) = [SP++]; RETS = [SP++]; RTS;
_emit2:					/* R0 as 2 bytes, 7 bits each, LSB first */
	[--SP] = RETS; [--SP] = (R7:6);
	R6 = R0;
	R0 = R6 << 25; R0 = R0 >> 25; CALL _tx;
	R6 >>= 7;
	R0 = R6 << 25; R0 = R0 >> 25; CALL _tx;
	(R7:6) = [SP++]; RETS = [SP++]; RTS;
_dec5:					/* 5 bytes at P0 (LSB first, 7 bits each) -> R0; P0 += 5 */
	R0 = B[P0++] (Z);
	R1 = B[P0++] (Z); R1 <<= 7;  R0 = R0 | R1;
	R1 = B[P0++] (Z); R1 <<= 14; R0 = R0 | R1;
	R1 = B[P0++] (Z); R1 <<= 21; R0 = R0 | R1;
	R1 = B[P0++] (Z); R1 <<= 28; R0 = R0 | R1;
	RTS;
_dec2:					/* 2 bytes at P0 -> R0; P0 += 2 */
	R0 = B[P0++] (Z);
	R1 = B[P0++] (Z); R1 <<= 7; R0 = R0 | R1;
	RTS;
	.end
```

### The flash writer (`flashwrite.S`)

Poked into SDRAM at `0x001FD000`, in the RAM nothing else uses, and invoked by **call**, both for a reflash and for the
[remote operations](#operating-a-unit-remotely). Op, offset, source pointer and count come from a poked parameter
block at `0x001FD400`; interrupts are masked across each flash erase or program. Assembled, it is 656 bytes.

```asm
/*
 * flashwrite.S -- a self-contained flash and helper routine, poked into SDRAM at 0x001FD000 and run by the monitor's
 * `call`. The firmware's own NOR helpers are not resident in normal running mode, so the AMD/Spansion command
 * writes, delays and DQ6 poll are inlined here (replicated from the boot loader's erase and program; our RE). The
 * NOR is memory-mapped at 0x20000000, 1 MB at a time; the host selects the bank (latch 0x20100000) first.
 * Unlock cycles at word 0x555/0x2AA = byte 0x20000AAA/0x20000554.
 *
 * Params @ FW_PARAMS = 0x001FD400 (LE u32): +0 op ; +4 off ; +8 src ; +12 n.
 *   op 0  erase the 128 KB sector at off              op 1  program one 32-byte page (n = 16 words) from src
 *   op 2  reboot by RAISE 1 (hangs this firmware)     op 3  program n bytes from RAM src, page by page
 *   op 4  copy n bytes of NOR (window + off) to src   op 5  hash n bytes at absolute address src -> d0
 *   op 6  write the serial flash (user memory)        op 7  read the serial flash into RAM
 *   op 8  call the firmware function at off with R0 = src, R1 = n -> d0
 *   any other op: return at once (a cheap `call`)
 * Interrupts are masked across each NOR erase/program, so no ISR reads the busy flash.
 */
	.text
	.global	_flashop
_flashop:
	LINK 0x0;			/* saves RETS/FP across our internal CALLs */
	[--SP] = (R7:4, P5:3);
	P5.L = 0xd400;			/* FW_PARAMS @ 0x001FD400 */
	P5.H = 0x001f;
	R4 = [P5 + 0x0];		/* op */
	R5 = [P5 + 0x4];		/* flash_off */
	R0.L = 0x0000; R0.H = 0x2000;	/* FLASHBASE 0x20000000; target = base + flash_off */
	R0 = R0 + R5;
	P3 = R0;			/* P3 = target mem address */

	CC = R4 == 0; IF CC JUMP .Lerase;
	R0 = 1; CC = R4 == R0; IF CC JUMP .Lprog;
	R0 = 2; CC = R4 == R0; IF CC JUMP .Lreboot;
	R0 = 3; CC = R4 == R0; IF CC JUMP .Lprogbuf;
	R0 = 4; CC = R4 == R0; IF CC JUMP .Lcopy;
	R0 = 5; CC = R4 == R0; IF CC JUMP .Lhash;
	R0 = 6; CC = R4 == R0; IF CC JUMP .Lsfw;
	R0 = 7; CC = R4 == R0; IF CC JUMP .Lsfr;
	R0 = 8; CC = R4 == R0; IF CC JUMP .Lfcall;
	JUMP .Lret;			/* unknown op: no-op (used as a cheap `call` to break a run of pokes) */

.Lreboot:
	RAISE 1;			/* force the reset event (EVT1 -> boot ROM); reloads the app. not reached */
	JUMP .Lret;

/* ---- erase the sector containing `target` ---------------------------------------------------------------- */
.Lerase:
	CLI R7;				/* mask interrupts; R7 = old IMASK */
	CALL .Lwp_on;
	R0 = 0xaa (X); CALL .Lcmd_aa;	/* AA -> 0x20000AAA */
	R0 = 0x55 (X); CALL .Lcmd_55;	/* 55 -> 0x20000554 */
	R0 = 0x80 (X); CALL .Lcmd_aa;	/* 80 -> 0x20000AAA */
	R0 = 0xaa (X); CALL .Lcmd_aa;	/* AA -> 0x20000AAA */
	R0 = 0x55 (X); CALL .Lcmd_55;	/* 55 -> 0x20000554 */
	R0 = 0x30 (X); W[P3] = R0; CALL .Ldelay;	/* 30 -> sector (erase confirm) */
	CALL .Lpoll;			/* wait for DQ7 = 1 (erased -> 0xFFFF) */
	CALL .Lwp_off;
	STI R7;
	JUMP .Lret;

/* ---- program one page (nwords words from src to target) ------------------------------------------------- */
.Lprog:
	CLI R7;
	CALL .Lwp_on;
	R0 = 0xaa (X); CALL .Lcmd_aa;	/* AA -> 0x20000AAA */
	R0 = 0x55 (X); CALL .Lcmd_55;	/* 55 -> 0x20000554 */
	R0 = 0x25 (X); W[P3] = R0; CALL .Ldelay;	/* 25 -> page (write to buffer) */
	R6 = [P5 + 0xc];		/* nwords */
	R0 = R6;			/* word count - 1 */
	R0 += -1;
	W[P3] = R0; CALL .Ldelay;
	P1 = [P5 + 0x8];		/* src RAM ptr */
	P2 = P3;			/* dest = target */
	R2 = R6;			/* loop counter */
.Lpw_loop:
	CC = R2 == 0; IF CC JUMP .Lpw_done;
	R0 = W[P1++] (Z);
	W[P2++] = R0;
	R2 += -1;
	JUMP .Lpw_loop;
.Lpw_done:
	R0 = 0x29 (X); W[P3] = R0; CALL .Ldelay;	/* 29 -> page (program buffer confirm) */
	CALL .Lpoll;
	CALL .Lwp_off;
	STI R7;
	JUMP .Lret;

/* ---- program a whole buffer: op 3, program [P5+0xc]=nbytes from [P5+8]=src to flash [P5+4]=off, 16-word pages,
   looping on the device so the host does ONE call per sector instead of one per 32-byte page. Each page is masked
   on its own (CLI/STI) so interrupts are only off briefly; the caller sets the bank once and keeps the unit
   quiescent so no ISR re-latches it between pages. R4=off, P1=src, R6=remaining bytes, R5=32 survive the helper
   calls (they clobber only R0-R3, P0). nbytes must be a multiple of 32 (pad with 0xFF = no-op after erase). ---- */
.Lprogbuf:
	R4 = [P5 + 0x4];		/* off (flash byte offset) */
	P1 = [P5 + 0x8];		/* src RAM ptr */
	R6 = [P5 + 0xc];		/* nbytes remaining */
	R5 = 32;			/* bytes per page */
.Lpb_loop:
	CC = R6 == 0; IF CC JUMP .Lret;
	R0.L = 0x0000; R0.H = 0x2000;	/* P3 = 0x20000000 + off */
	R0 = R0 + R4;
	P3 = R0;
	CLI R7;
	CALL .Lwp_on;
	R0 = 0xaa (X); CALL .Lcmd_aa;	/* unlock */
	R0 = 0x55 (X); CALL .Lcmd_55;
	R0 = 0x25 (X); W[P3] = R0; CALL .Ldelay;	/* 25 -> page: write to buffer */
	R0 = 15; W[P3] = R0; CALL .Ldelay;		/* word count - 1 (16-word page) */
	P2 = P3;
	R2 = 16;
.Lpb_copy:
	CC = R2 == 0; IF CC JUMP .Lpb_cdone;
	R0 = W[P1++] (Z);
	W[P2++] = R0;
	R2 += -1;
	JUMP .Lpb_copy;
.Lpb_cdone:
	R0 = 0x29 (X); W[P3] = R0; CALL .Ldelay;	/* 29 -> program-buffer confirm */
	CALL .Lpoll;
	CALL .Lwp_off;
	STI R7;
	R4 = R4 + R5;			/* off += 32 */
	R6 = R6 - R5;			/* nbytes -= 32 */
	JUMP .Lpb_loop;

/* ---- op 4: copy [P5+0xc]=nbytes from the NOR window (target = 0x20000000 + off, bank latched by the host) to
   RAM at [P5+8]. READ-ONLY on the NOR (plain reads; no command cycles). The device-side half of a sector
   read-modify-write: the host then pokes only the bytes that change. nbytes even. ---- */
.Lcopy:
	P1 = [P5 + 0x8];		/* dst RAM ptr */
	R6 = [P5 + 0xc];		/* nbytes */
	R6 >>= 1;			/* -> words */
.Lc_loop:
	CC = R6 == 0; IF CC JUMP .Lret;
	R0 = W[P3++] (Z);
	W[P1++] = R0;
	R6 += -1;
	JUMP .Lc_loop;

/* ---- op 5: hash [P5+0xc]=nbytes at the ABSOLUTE address [P5+8] (RAM, or the NOR window 0x20000000+) and return
   it in R0 (the monitor's `call` replies with it as d0). h = 5381; per little-endian 16-bit word w:
   h = h*33 + w (mod 2^32). Lets the host check a RAM image before an erase and a sector after programming
   without reading 128 KB back over MIDI. nbytes even. Read-only. ---- */
.Lhash:
	P1 = [P5 + 0x8];		/* address */
	R6 = [P5 + 0xc];		/* nbytes */
	R6 >>= 1;
	R0.L = 0x1505; R0.H = 0x0000;	/* 5381 */
.Lh_loop:
	CC = R6 == 0; IF CC JUMP .Lh_done;
	R1 = W[P1++] (Z);
	R2 = R0 << 5;
	R0 = R0 + R2;			/* h * 33 */
	R0 = R0 + R1;			/* + w */
	R6 += -1;
	JUMP .Lh_loop;
.Lh_done:
	(R7:4, P5:3) = [SP++];		/* the common exit, keeping R0 as the result */
	UNLINK;
	RTS;

/* ---- op 6: SERIAL-flash write (the user filesystem, not the NOR). For each of npages = ([P5+0xc] & 0x7FFFFFFF)
   >> 8 pages: the firmware's own sflash writer FUN_000100ee(R0 = src, R1 = off, R2 = 256) at runtime 0x100ee,
   which reads the page, skips it if equal, and programs (SPI 0x02) or erase-writes (0x0A) it (drivers/sflash.c).
   off = [P5+4] (byte offset, page aligned), src = [P5+8]. Bit 31 of [P5+0xc] = FILL: write the same
   256 B from src to every page (the restore's CLEANUP of the unused blocks to 0xFF). Firmware C calls clobber
   R0-R3/P0-P2 and may spill R0-R2 into 12 bytes the caller reserves, so loop state lives in R4-R7 and the
   area is reserved around each call. ---- */
.Lsfw:
	R4 = [P5 + 0x4];		/* off */
	R6 = [P5 + 0x8];		/* src */
	R5 = [P5 + 0xc];
	R7 = R5 >> 31;			/* fill flag */
	R5 <<= 1;
	R5 >>= 9;			/* npages = (n & 0x7FFFFFFF) >> 8 */
.Lsfw_loop:
	CC = R5 == 0; IF CC JUMP .Lret;
	R0 = R6;
	R1 = R4;
	R2.L = 0x0100; R2.H = 0x0000;
	P1.L = 0x00ee; P1.H = 0x0001;	/* FUN_000100ee */
	SP += -12;
	CALL (P1);
	SP += 12;
	R0.L = 0x0100; R0.H = 0x0000;
	R4 = R4 + R0;			/* off += 256 */
	CC = R7 == 0; IF !CC JUMP .Lsfw_next;
	R6 = R6 + R0;			/* src += 256 unless FILL */
.Lsfw_next:
	R5 += -1;
	JUMP .Lsfw_loop;

/* ---- op 7: SERIAL-flash read: spi_flash_read(R0 = dest [P5+8], R1 = off [P5+4], R2 = nbytes [P5+0xc]) at runtime
   0xfecc (SPI 0x03). Read-only. Hash the result with op 5. ---- */
.Lsfr:
	R0 = [P5 + 0x8];
	R1 = [P5 + 0x4];
	R2 = [P5 + 0xc];
	P1.L = 0xfecc; P1.H = 0x0000;
	SP += -12;
	CALL (P1);
	SP += 12;
	JUMP .Lret;

/* ---- op 8: call the firmware C function at [P5+4] with R0 = [P5+8], R1 = [P5+0xc], R2 = 0; its R0 comes back as
   d0. For example FUN_ffa09a8c, the message broadcast the main loop posts key presses with (R0 = 0x200000 down /
   0x200001 up, R1 = key code), or the transport routines. ---- */
.Lfcall:
	P1 = [P5 + 0x4];
	R0 = [P5 + 0x8];
	R1 = [P5 + 0xc];
	R2 = 0;
	SP += -12;
	CALL (P1);
	SP += 12;
	JUMP .Lh_done;			/* keep R0 */

.Lret:
	R0 = 0;				/* ops 0-4 and no-op: d0 = 0 */
	(R7:4, P5:3) = [SP++];
	UNLINK;
	RTS;

/* ---- helpers (leaves: no nested CALLs) ------------------------------------------------------------------ */
.Lcmd_aa:				/* W[0x20000AAA] = R0.L, then settle (saves RETS across the inner CALL) */
	[--SP] = RETS;
	P0.L = 0x0aaa; P0.H = 0x2000;
	W[P0] = R0; CALL .Ldelay;
	RETS = [SP++]; RTS;
.Lcmd_55:				/* W[0x20000554] = R0.L, then settle */
	[--SP] = RETS;
	P0.L = 0x0554; P0.H = 0x2000;
	W[P0] = R0; CALL .Ldelay;
	RETS = [SP++]; RTS;

.Lwp_on:				/* FIO_FLAG_S (0xFFC00708) = 1; dummy CHIPID read for bus sync */
	P0.L = 0x0708; P0.H = 0xffc0;
	R0 = 1 (X); W[P0] = R0;
	P0.L = 0x0014; P0.H = 0xffc0; R0 = [P0];
	RTS;
.Lwp_off:				/* FIO_FLAG_C (0xFFC00704) = 1 */
	P0.L = 0x0704; P0.H = 0xffc0;
	R0 = 1 (X); W[P0] = R0;
	P0.L = 0x0014; P0.H = 0xffc0; R0 = [P0];
	RTS;

.Ldelay:				/* short settle loop between command writes (generous; HW needs ~ns). R3 only. */
	R3.L = 0x0400; R3.H = 0x0000;
.Ld0:
	R3 += -1;
	CC = R3 == 0;
	IF !CC JUMP .Ld0;
	RTS;

.Lpoll:					/* DQ6 toggle poll: done when DQ6 stops toggling; capped so a stuck chip can't hang */
	R1.L = 0xffff; R1.H = 0x0010;	/* iteration cap ~ 0x100ffff */
.Lp0:
	R0 = W[P3] (Z);			/* status read 1 */
	P0.L = 0x0014; P0.H = 0xffc0; R3 = [P0];	/* dummy CHIPID read -- bus sync between status reads */
	R2 = W[P3] (Z);			/* status read 2 */
	R3 = 0x40 (X);			/* DQ6 (bit 6) */
	R0 = R0 & R3;
	R2 = R2 & R3;
	CC = R0 == R2; IF CC JUMP .Lp_done;	/* DQ6 stable across the two reads -> operation complete */
	R1 += -1;
	CC = R1 == 0; IF CC JUMP .Lp_done;
	JUMP .Lp0;
.Lp_done:
	RTS;
	.end

```

### The watchdog reboot (`wdreset.S`)

```asm
/*
 * wdreset.S -- Blackfin watchdog reset, poked into SDRAM and run via `call`, for a hands-free reboot after an F7
 * reflash. RAISE 1 hangs this firmware, so the watchdog is used: WDOG_CTL WDEV = reset, enabled; the chip resets
 * a few ms later and re-runs the boot ROM. If misconfigured the unit just keeps running -- recover by power-cycle.
 * System register (0xFFC002xx), not a core register.
 */
	.text
	.global	_wdreset
_wdreset:
	P0.L = 0x0204; P0.H = 0xffc0;	/* WDOG_CNT (0xFFC00204) */
	R0.L = 0x0000; R0.H = 0x0010;	/* ~ a few ms */
	[P0] = R0;
	P0.L = 0x0200; P0.H = 0xffc0;	/* WDOG_CTL (0xFFC00200) */
	R0 = 0 (X);			/* WDEV = reset, enabled */
	W[P0] = R0;
	SSYNC;
	RTS;
	.end
```

## The patcher

Python 3, standard library only. It verifies your stock V1.02 `.syx` by its whole-file SHA-256, decodes it to the
flat image, places the monitor over the assert-string region, writes the two code edits and the version string,
re-encodes the image (rebuilding each message's XOR checksum), and checks the result's SHA-256 before writing.

```python
#!/usr/bin/env python3
"""Make an unofficial SR-18 / XR20 "V2.07" firmware .syx from your own stock Alesis V1.02 update.

    python3 sr18-v2.07-patch.py ld32-app-1.02.syx ld32-app-v2.07.syx

V2.07 is NOT an Alesis release. It is stock Alesis SR-18 firmware V1.02 with a small SysEx monitor
(ping / peek / poke / call) spliced in, and its on-screen version string bumped to "V2.07" so you can
see on the unit which build is running; see firmware-v2.07.md for what it does, the wire format, and
the source of the added code. This script holds only the added code (our own, assembled Blackfin), the
two 4-byte/2-byte edits, the addresses they go to, the version bytes, and SHA-256 hashes. It needs
YOUR OWN copy of Alesis' stock V1.02 `ld32-app-1.02.syx`; it refuses anything that is not byte-for-byte
that file, and checks its own output against a known SHA-256 before writing.

FLASHING ANY OF THIS CAN BRICK THE UNIT. Flash V2.07 the same way as a stock SR-18 OS update, on the
boot loader's download path (hold REC at power-on -> "Download Ready" -> send the .syx over a clean
USB-MIDI link). Use a shelved/spare unit, never one in service: owners report stock updates bricking
units mid-transfer. Keep your stock `ld32-app-1.02.syx`: resending it the same way is the way back.

Python 3, standard library only.
"""
import hashlib
import struct
import sys

HEADER = b"\x00\x00\x0e\x2d\x03"      # Alesis 00 00 0E, product 2D, message type 03
BLOCK_IMAGE = 192                     # image bytes per SysEx message (the last carries fewer)
STOCK_SHA256 = "01ab6ea6a5001d3afa3959c51eccc6de570aaa6baa3f1110c3422dc606197429"   # stock V1.02 .syx
RESULT_SHA256 = "34f7b0349015a55680b8173fa92b26cb1d0a11cc14e4abb371537890addddb0a"  # V2.07 .syx

# The 512-byte monitor blob: position-independent Blackfin code (ping/peek/poke/call + the reply builder
# and the dispatcher trampoline), assembled from firmware-v2.07.md's source. No Alesis code is in here.
# It is placed IN-PLACE over 512 bytes of expendable assert-string rodata at image offset 0x3E338
# (runtime 0x004255E4, a loaded SDRAM data block). Instruction CPLBs are off, so SDRAM is executable.
MONITOR = bytes.fromhex(
    "0108061009e1a2d349e1000051004260110809104d3000e30c0009e1a8d349e1"
    "0000510009e17ad349e10000510000e80400e30509320bac9fe40100070c1118"
    "0f0c1e18170c40181f0c651800e3880080e17f0000e37c00073000e379006f20"
    "00e37e0080e1400000e3720020e1010000e36e0080e14d0000e36a0060204332"
    "106c00e3ac00203000e3b700283000e3670080e1410000e35b00043000e37b00"
    "053000e389002432050c4918269882c6e68100e34d0082c6e68082c6208100e3"
    "4700fd67f22f4332106c00e38800203000e39300283024320660050c0c180098"
    "204f0198e14fe14e08564043209a8651fd67f42f00e3340080e1420000e32800"
    "043000e3480082c6ce8082c6388100e31f0015204332106c00e3610020300c32"
    "006001606100203000e31a0080e1430000e30e00043000e32e00012080e1f700"
    "00e30600a30501e800001000670109e19c5649e10100610027011000670180e1"
    "f000ffe3f5ff80e10000ffe3f1ff80e10000ffe3edff80e10e00ffe3e9ff80e1"
    "2d00ffe3e5ff80e10800ffe3e1ff270110006701700530302f6082c6ce8082c6"
    "3881ffe3d5ff3e4eff67070cf71330052701100067017005303082c6ce8082c6"
    "3881ffe3c5ff3e4e82c6ce8082c63881ffe3beff30052701100000980198394f"
    "08560198714f08560198a94f08560198e14f0856100000980198394f08561000"
)

MON_IMG = 0x3E338                                      # place MONITOR here (over assert strings)
EDITS = [
    (0x13A8A, b"\x30\x60", b"\x40\x60"),               # parser: accept command byte 0x08
    (0x0D3B2, b"\x08\x08\xed\x17", b"\x20\xe2\x23\xc1"),  # dispatcher (FUN_d368): JUMP.L to the monitor
    (0x42AF4, b"V1.02", b"V2.07"),                     # on-screen version string
]


def _messages(raw):
    i = 0
    while i < len(raw):
        if raw[i] != 0xF0:
            raise ValueError(f"expected F0 at offset {i}, found {raw[i]:#04x}")
        end = raw.index(b"\xf7", i)
        yield raw[i + 1:end]
        i = end + 1


def _unpack_bits(payload):               # 7 bits per byte, most significant first, one bitstream -> bytes
    out = bytearray()
    acc = nbits = 0
    for byte in payload:
        for shift in range(6, -1, -1):
            acc = (acc << 1) | ((byte >> shift) & 1)
            nbits += 1
            if nbits == 8:
                out.append(acc)
                acc = nbits = 0
    if nbits:
        raise ValueError("payload not a whole number of bytes")
    return bytes(out)


def _pack_bits(block):                   # inverse of _unpack_bits; len(block) must be a multiple of 7
    if len(block) % 7:
        raise ValueError("block length must be a multiple of 7")
    out = bytearray()
    acc = nbits = 0
    for byte in block:
        acc = (acc << 8) | byte
        nbits += 8
        while nbits >= 7:
            nbits -= 7
            out.append((acc >> nbits) & 0x7F)
    return bytes(out)


def load_image(raw):                     # decode the .syx into (base address, flat image)
    chunks = []
    for msg in _messages(raw):
        if msg[:5] != HEADER:
            raise ValueError(f"unexpected header {msg[:5].hex(' ')}")
        block = _unpack_bits(msg[5:])
        data, tail = block[:-11], block[-11:]
        addr = struct.unpack_from("<I", tail, 0)[0]
        if tail[4:10] != b"\x00\x00\x00\x00\x00\x05":
            raise ValueError(f"unexpected block tail at {addr:#x}")
        chunks.append((addr, data))
    base = min(a for a, _ in chunks)
    end = max(a + len(d) for a, d in chunks)
    image = bytearray(b"\xff" * (end - base))
    for addr, data in chunks:
        image[addr - base:addr - base + len(data)] = data
    return base, bytes(image)


def encode(base, image):                 # re-encode a flat image into the .syx
    out = bytearray()
    for off in range(0, len(image), BLOCK_IMAGE):
        block = bytearray(image[off:off + BLOCK_IMAGE])
        block += struct.pack("<I", base + off)       # little-endian load address
        block += b"\x00\x00\x00\x00\x00\x05"          # five zeros + the constant 0x05
        x = 0
        for b in block:
            x ^= b
        block.append(x)                               # checksum = XOR of all the above
        out += b"\xf0" + HEADER + _pack_bits(bytes(block)) + b"\xf7"
    return bytes(out)


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    src, out = argv
    raw = open(src, "rb").read()
    if hashlib.sha256(raw).hexdigest() != STOCK_SHA256:
        print(f"refused: {src} is not stock Alesis SR-18 V1.02 (its SHA-256 differs); nothing written")
        return 1
    base, image = load_image(raw)
    image = bytearray(image)
    region = image[MON_IMG:MON_IMG + len(MONITOR)]
    if not all(b == 0 or 0x20 <= b < 0x7F for b in region):
        print("refused: the monitor target region is not all string data; nothing written")
        return 1
    image[MON_IMG:MON_IMG + len(MONITOR)] = MONITOR
    for off, old, new in EDITS:
        if bytes(image[off:off + len(old)]) != old:
            print(f"refused: unexpected bytes at image {off:#07x}; nothing written")
            return 1
        image[off:off + len(new)] = new
    result = encode(base, bytes(image))
    if len(result) != len(raw) or hashlib.sha256(result).hexdigest() != RESULT_SHA256:
        print("internal error: the result is not the expected V2.07 image; nothing written")
        return 3
    open(out, "wb").write(result)
    print(f"{out}: unofficial SR-18/XR20 V2.07, {len(result)} bytes (== stock length)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
```
