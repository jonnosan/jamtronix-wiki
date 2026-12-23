# PyraOS 4.03-M1: a patched PyraOS with a SysEx monitor and remote panel

**PyraOS 4.03-M1** is our patch of Squarp's PyraOS 4.03 for the Pyramid (MK1). It is not a Squarp release — the
base stays 4.03 and the suffix marks ours. It adds a handful of SysEx commands and two passive tees, and changes
nothing else:

- a **SysEx monitor** — PEEK, POKE and CALL any address over MIDI, plus SET_FLAGS (`F0 7D op … F7`);
- a **KEY_DUP tee**: mirror every front-panel event (buttons, pads, encoders) to MIDI OUT A as SysEx;
- a **SD_DUP tee**: mirror every SD-card write to MIDI OUT A as SysEx (a SAVE becomes a backup stream);
- **16 bytes of RAM** set aside at a fixed address for the patch's own state.

With it a Pyramid can be driven and read from a computer: **CALL** the panel-key dispatcher to inject any button,
pad, transport key or chord, and **PEEK** the display framebuffer to read the screen. The point is to explore and
operate a running unit over MIDI without a new build for every experiment. This page describes the additions, the
wire format, how the patch is spliced into the image and flashed, the one tee that isn't safe as built, the source
of the added code, and a Python script that turns your own copy of the stock 4.03 `PyraOs.bin` into a 4.03-M1
image. **No Squarp code is published here**: the script holds only our bytes, the addresses they go to, and
SHA-256 hashes.

Like our [EOS 4.63](https://wiki.jamtronix.com/e6400/eos-4.63/index.md) patch for the E-mu E6400, this is distributed as a delta you apply to
your own stock image, never as an image.

A ready host CLI that builds and flashes this patch and then drives the unit (press keys, read the screen, peek
memory) is [jonnosan/jtx-remote](https://github.com/jonnosan/jtx-remote) — its `pyramid` plugin. The patcher below
is the self-contained reference.

## Status

Built off line, then flashed and exercised on one MK1. The unit runs 4.03-M1 with both tees off (dormant); stock
4.03 reflashes at any time (see [Installing](#installing)).

| ID | Item | Result | Tag |
|---|---|---|---|
| T1 | Flashed by Squarp's own SD update path | stock 4.03 on the card was replaced by the 4.03-M1 image (power on holding the menu encoder); the unit booted | measured 17 Dec 2026 |
| T2 | The boot loader does not validate the app | it booted an image whose app was spliced and extended, so there is no CRC or signature rejection (a `VERSION` check exists, our image passed it) | measured 17 Dec 2026 |
| T3 | PEEK | reading 16 bytes at the blob's base returned the added code byte for byte; reads across RAM, flash and the display framebuffer all answered | measured 17 Dec 2026 |
| T4 | POKE | wrote a byte to the patch's own flags cell and read it back, then cleared it | measured 17 Dec 2026 |
| T5 | CALL | calling the hardware-version routine returned its result (`0x84`), matching that routine's own pointer chain read by PEEK | measured 17 Dec 2026 |
| T6 | SET_FLAGS and the tees | the flags byte wrote and read back; with both tees on and the unit idle, nothing spurious was emitted (the tees are dormant until a key or an SD write happens) | measured 17 Dec 2026 |
| T7 | Remote panel | with KEY_DUP on, every panel control was pressed and its code captured; driving those codes back by CALL into the dispatcher switched modes, selected a sequence by a held chord, and ran the transport, each confirmed by reading the screen | measured 17 Dec 2026 |
| T8 | Inject reach | buttons, pads, the transport cluster and held chords inject fully; **encoder turns do not** — the UI reads the encoder's position from a counter the injected dispatch event doesn't touch, so menus and values that need the DATA encoder can't be driven yet | measured 17 Dec 2026 |
| T9 | Screen read | the 1 KB framebuffer read by PEEK renders the live display; a diff of two reads catches any change | measured 17 Dec 2026 |
| T10 | In-firmware flash read | `0x08000000` returned a real Cortex-M vector table, so read-out protection does not block reads from running code; the 64 KB boot loader (Boot7 V1.32, holding the SD updater) was read this way | measured 17 Dec 2026 |
| T11 | SD_DUP | **not usable as built** (T14): it emits a truncated SysEx on a multi-KB save, which can stall a MIDI host. KEY_DUP, PEEK, POKE and CALL are bounded and safe | measured 17 Dec 2026 |
| T12 | Off line | the image was built, disassembled instruction by instruction, and run in an emulator before it was flashed: the splice feeds the monitor and passes ordinary MIDI through unchanged; a byte diff against stock is exactly the four 4-byte splices plus the appended block (no existing code moved) | code (emulated) |

**Flash at your own risk**, and keep your stock `PyraOs.bin`: it is your way back (T1, [Installing](#installing)).
POKE writes any address and CALL runs any existing code, so both can crash or corrupt a running unit; they are
dormant until used. The monitor does not write flash.

## Checking which version is running

4.03-M1 does not change any version text, so INFO > PYRAOS VERSION and the start-up splash still read **4.03**
(deliberately — it isn't a Squarp build). Confirm the patch over MIDI instead: PEEK 16 bytes at the blob base
**`0x0809B000`** and the first bytes are the added code's entry (`c0 b2 01 b5 …`). Stock 4.03 has only erased
flash (`0xFF`) there and answers nothing. [code; measured 17 Dec 2026]

## Installing

1. Get your own stock Squarp **PyraOS 4.03** `PyraOs.bin` (567,504 bytes, SHA-256 in [sources.md](https://wiki.jamtronix.com/pyramid/sources/index.md) B1;
   Squarp's [firmware page](https://squarp.net/legacy/pyramid/firmware/)).
2. Save the [script below](#the-patcher) as `pyraos-4.03-m1-patch.py` and run
   `python3 pyraos-4.03-m1-patch.py PyraOs.bin PyraOs-4.03-M1.bin`. It refuses any image that isn't byte-for-byte
   stock 4.03 and checks its own output.
3. Copy the result onto a FAT32 SD card as **`PyraOs.bin`** (the updater only looks for that name).
4. Power on holding the menu encoder and wait a few seconds, as for any PyraOS update.
5. Check it took: PEEK `0x0809B000` answers (above).

**Recovery.** The SD updater runs in the boot loader, before the app (T2, T10; [boot-and-firmware.md](https://wiki.jamtronix.com/pyramid/boot-and-firmware/index.md)),
so a dead app is always re-flashable: put your stock `PyraOs.bin` back on the card and flash it the same way. Keep
that stock file.

## The SysEx protocol

Every message is `F0 7D <op> … F7`. `7D` is the non-commercial manufacturer ID (so these never collide with a
real maker's SysEx on the same cable). Multi-byte addresses and lengths travel as **7-bit septets, most
significant first** (an address is five septets = 35 bits, a length two). Raw bytes (PEEK data, POKE data, CALL
results, tee payloads) travel as **two 7-bit bytes each, high nibble first**, so every transmitted byte stays
≤ `0x7F`.

| Dir | Op | Message | Payload | Tag |
|---|---|---|---|---|
| H→P | `0x10` | **SET_FLAGS** | one byte: bit0 KEY_DUP, bit1 SD_DUP (writes the flags cell) | measured 17 Dec 2026 |
| H→P | `0x50` | **PEEK** | address (5 septets) + length (2 septets), length **capped at 16**; device replies `0x51` | measured 17 Dec 2026 |
| P→H | `0x51` | **PEEK_DATA** | the requested bytes, two nibbles each | measured 17 Dec 2026 |
| H→P | `0x52` | **POKE** | address (5 septets) + length (2 septets) + the bytes, two nibbles each. **Writes any address** (RAM or memory-mapped); no floor | measured 17 Dec 2026 |
| H→P | `0x54` | **CALL** | target (5) + arg0 (5) + arg1 (5 septets); the routine is run as `r0 = f(arg0, arg1)` and the device replies `0x55` | measured 17 Dec 2026 |
| P→H | `0x55` | **CALL_RESULT** | `r0`, as eight nibbles most-significant first | measured 17 Dec 2026 |
| P→H | `0x21` | **KEY_EVENT** (while KEY_DUP) | the panel event's `type` and `code`, two nibbles each | measured 17 Dec 2026 |
| P→H | `0x41` | **FILE_DATA** (while SD_DUP) | up to 30 bytes of one SD write, two nibbles each | measured 17 Dec 2026 |

Notes:

- **KEY_INJECT is CALL.** There is no separate inject op: inject a panel key by CALL-ing the panel-key dispatcher
  `0x0802C7E8` with `arg0 = type`, `arg1 = code` (the codes are in [midi-undocumented.md](https://wiki.jamtronix.com/pyramid/midi-undocumented/index.md),
  "Panel key codes"). A press then a release is a tap; hold a modifier (press with no release), tap a pad, then
  release the modifier for a chord. [measured 17 Dec 2026]
- **Screen-read is PEEK.** PEEK the 1 KB framebuffer at **`0x1000C7DC`** (128×64, one bit per pixel, column-major:
  byte `x*8 + (y>>3)`, bit `y&7`). PEEK caps a reply at 16 bytes, so a full screen is 64 requests. [measured 17 Dec 2026]
- The two P→H families are emitted **only while their flag is set** — they are tees, not replies to a request.
- Keep each request small and the transport stopped: the MIDI-A emit ring is 128 bytes and clears on overflow
  (T14), so a reply that shares the port with clock or notes can be lost.

A minimal host side, as bytes (plain `python-rtmidi`-style port; no dependencies of ours):

```python
def septets(v, n):                      # n 7-bit bytes, most significant first
    return [(v >> (7 * (n - 1 - i))) & 0x7F for i in range(n)]

def nibbles(data):                      # each byte as two 7-bit bytes, high nibble first
    return [x for b in data for x in (b >> 4, b & 0x0F)]

def peek(addr, n):                      # n <= 16
    return [0xF0, 0x7D, 0x50, *septets(addr, 5), *septets(n, 2), 0xF7]

def poke(addr, data):
    return [0xF0, 0x7D, 0x52, *septets(addr, 5), *septets(len(data), 2), *nibbles(data), 0xF7]

def call(target, arg0=0, arg1=0):
    return [0xF0, 0x7D, 0x54, *septets(target, 5), *septets(arg0, 5), *septets(arg1, 5), 0xF7]

def set_flags(mask):                    # bit0 KEY_DUP, bit1 SD_DUP
    return [0xF0, 0x7D, 0x10, mask & 0x7F, 0xF7]

def press(type_, code=0):               # inject a panel key: CALL the dispatcher
    return call(0x0802C7E8, type_, code)

def decode_bytes(msg):                  # a 0x51 / 0x55 / 0x21 / 0x41 payload -> bytes
    nib = msg[3:-1]
    return bytes((nib[i] << 4) | nib[i + 1] for i in range(0, len(nib) - len(nib) % 2, 2))
```

## How it is spliced in

The image is a plain app with **no checksum or signature field** ([boot-and-firmware.md](https://wiki.jamtronix.com/pyramid/boot-and-firmware/index.md) F2),
and stock leaves flash from `0x0809A8D0` to the end of the sector erased, so there is room to append code. 4.03-M1
adds a **position-independent block at `0x0809B000`** (the stock image padded to there with `0xFF`, then the block)
and redirects four sites into it with one `b.w` each:

| ID | Site | Stock there | Redirected to | What the veneer does | Tag |
|---|---|---|---|---|---|
| X1 | `0x0807037C` | `uxtb r0,r0 ; cmp r0,#0xf0` | the RX veneer | the MIDI-IN RX path (one byte per interrupt): feed each byte to the monitor's state machine, run the two displaced instructions, return | code |
| X2 | `0x0801AAD0` | the function prologue | the scanner veneer | runs a CALL that was requested over SysEx (CALL is deferred out of the RX interrupt into the scan task), then the prologue | code |
| X3 | `0x0802C7E8` | the function prologue | the KEY_DUP veneer | if KEY_DUP is on, emit the panel event as `0x21`; then the prologue. This is also the function CALL injects into | code |
| X4 | `0x0806B5C0` | the function prologue | the SD_DUP veneer | if SD_DUP is on, emit the write's bytes as `0x41`; then the prologue | code |

Each site's displaced instruction(s) are not PC-relative, so the veneer runs them unchanged and branches back to
the instruction after the splice — no stock code is moved. The block has four veneers plus the monitor, PEEK/POKE/CALL
workers and byte emitters; it is built with `movw`/`movt` (no literal pools) so it stays position-independent and
its entry is at offset 0.

The patch keeps **16 bytes of state at `0x2002FFF0`**, the only free SRAM above the linker's `.bss` end. That RAM
isn't cleared at boot, so the state's first byte is a magic (`0x5A`) the RX veneer checks and initialises on the
first byte it ever sees. CALL is run from the scan task, not the RX interrupt (X2), so a called routine runs in a
normal thread context. Replies and tee messages are emitted through the stock MIDI-A ring routine at `0x080704FC`.

## The two tees, and the one that isn't safe yet

**KEY_DUP** mirrors each panel event (the `type`/`code` pair the scanner dispatches) as `0x21`. Turn it on, press a
control, read its code: the key map documents itself (it is tabulated in
[midi-undocumented.md](https://wiki.jamtronix.com/pyramid/midi-undocumented/index.md)). Bounded and safe.

**SD_DUP** mirrors each SD write as `0x41`, one burst per `f_write`, so a normal SAVE streams the project out over
MIDI. **It is not usable as built** (T11): a multi-KB save overflows the 128-byte MIDI-A emit ring, which **clears
mid-frame and emits an `F0 …` with no `F7`**. A MIDI host or interface waiting for a complete SysEx can stall on
that truncated frame until it is reset. The veneer caps each burst at 30 bytes but does not frame it as a complete,
ring-bounded SysEx, and does not throttle to the drain rate; a v2 must do both. Until then, leave SD_DUP off.
[measured 17 Dec 2026]

## What changes against stock 4.03

| ID | Where | Change | Tag |
|---|---|---|---|
| C1 | `0x0807037C`, `0x0801AAD0`, `0x0802C7E8`, `0x0806B5C0` | four bytes at each, a `b.w` into the added block | code |
| C2 | `0x0809A8D0`–`0x0809AFFF` | `0xFF` padding to the block base | code |
| C3 | `0x0809B000`+ | the 804-byte added block (veneers + monitor) | code |
| C4 | `0x2002FFF0`–`0x2002FFFF` (RAM) | used at run time for the patch's state; magic-initialised on first use, not reserved by the linker | code |

Nothing else differs; the patcher checks the whole result against a SHA-256.

## Source of the added code

ARM Thumb-2 for the Cortex-M4. Assembled with `clang -target armv7em-none-eabi -mthumb` and its `.text` extracted
(`objcopy -O binary`), it is exactly the 804-byte block the patcher appends; the patcher embeds those bytes so you
don't need the toolchain, and this is the source they came from. Stock routines it uses: `0x080704FC` (enqueue a
byte on the MIDI-A ring). The four splice sites and the display framebuffer are named above.

```asm
@ PyraOS 4.03-M1 added code (ARM Thumb-2, Cortex-M4): PEEK + POKE + CALL + SET_FLAGS + KEY_DUP/SD_DUP tees.
@ Position-independent (movw/movt, no literal pools -> entry `veneer` stays at blob offset 0).
@ Block loads at 0x0809B000. Nothing runs until a byte arrives on MIDI IN.
@
@ Four hook veneers, spliced into the stock image (each displaces its site's first instruction(s) and
@ branches here, then returns):
@   veneer          <- 0x0807037C  (MIDI-IN RX; displaces uxtb r0,r0 / cmp r0,#0xf0 = c0 b2 f0 28)
@   scanner_veneer  <- 0x0801AAD0  (scan task; deferred CALL executor; displaces the prologue stmdb)
@   keydup_veneer   <- 0x0802C7E8  (panel-key dispatch; KEY_DUP tee; displaces stmdb)
@   sddup_veneer    <- 0x0806B5C0  (f_write; SD_DUP tee; displaces stmdb)
@
@ RAM state @ 0x2002FFF0 (16 bytes, the only free SRAM; not zeroed at boot -> magic self-init):
@   [0] magic 0x5A   [1] flags (bit0 KEY_DUP, bit1 SD_DUP)   [2] st   [3] cnt
@   [4..7] slotA (PEEK/POKE addr | CALL target)
@   [8..11] slotB (PEEK/POKE len in [8..9] | CALL arg0)
@   [12..15] slotC (CALL arg1 | POKE-stream: [12]=hi-nibble latch, [13]=nibble phase)
@ st: 0 idle(expect F0) | 1 got-F0 | 2 got-7D(expect op) | 0x10 SET_FLAGS | 0x50 PEEK
@     | 0x52 POKE-hdr | 0x53 POKE-stream | 0x54 CALL | 0xC0 CALL-pending (scanner runs it)
@
@ Wire (header F0 7D): H->P 0x10 SET_FLAGS(1 byte); 0x50 PEEK(addr 5 septets BE + len 2 septets BE,
@   cap 16)->0x51; 0x52 POKE(addr 5 + len 2 septets + data nibble hi,lo per byte) writes ANY address;
@   0x54 CALL(target 5 + arg0 5 + arg1 5 septets BE; always 2 args, r0=arg0 r1=arg1)->0x55 r0.
@   P->H (flag-gated): 0x21 KEY_EVENT(type,code); 0x41 FILE_DATA (<=30 bytes/write).
@ HAZARD: POKE writes arbitrary addresses; CALL runs arbitrary existing code. Dormant until used.

    .syntax unified
    .cpu cortex-m4
    .thumb
    .text

    .global veneer
    .global scanner_veneer
    .global keydup_veneer
    .global sddup_veneer

@ ================= RX veneer (spliced at 0x0807037C) =================
    .thumb_func
veneer:
    uxtb    r0, r0                 @ displaced #1: r0 = byte
    push    {r0, lr}               @ save byte (restored at return); r1-r3 are dead for the ISR
    movw    r1, #0xFFF0
    movt    r1, #0x2002            @ r1 = &state
    @ self-init (state RAM not zeroed at boot)
    ldrb    r2, [r1, #0]
    cmp     r2, #0x5A
    beq     si_done
    movs    r2, #0x5A
    strb    r2, [r1, #0]
    movs    r2, #0
    strb    r2, [r1, #1]           @ flags = 0
    strb    r2, [r1, #2]           @ st = 0
si_done:
    cmp     r0, #0xF0              @ F0 always (re)starts a frame
    bne     not_f0
    movs    r2, #1
    strb    r2, [r1, #2]           @ st = 1
    b       rx_done
not_f0:
    ldrb    r2, [r1, #2]           @ st
    cmp     r2, #1
    beq     st_want7d
    cmp     r2, #2
    beq     st_wantop
    cmp     r2, #0x10
    beq     st_setflags
    cmp     r2, #0x50
    beq     st_peek
    cmp     r2, #0x52
    beq     st_pokehdr
    cmp     r2, #0x53
    beq     st_pokedata
    cmp     r2, #0x54
    beq     st_call
    b       rx_done                @ idle / pending / unknown -> ignore

st_want7d:
    cmp     r0, #0x7D
    bne     rx_reset
    movs    r2, #2
    strb    r2, [r1, #2]
    b       rx_done

st_wantop:
    cmp     r0, #0x10
    beq     setop
    cmp     r0, #0x50
    beq     setop
    cmp     r0, #0x52
    beq     setop
    cmp     r0, #0x54
    beq     setop
    b       rx_reset
setop:
    strb    r0, [r1, #2]           @ st = op
    movs    r2, #0
    strb    r2, [r1, #3]           @ cnt = 0
    movs    r3, #0
    str     r3, [r1, #4]           @ clear slotA/B/C
    str     r3, [r1, #8]
    str     r3, [r1, #12]
    b       rx_done

st_setflags:
    cmp     r0, #0xF7
    beq     op_done
    and     r2, r0, #0x7F
    strb    r2, [r1, #1]           @ flags = byte
    b       rx_done

st_peek:
    cmp     r0, #0xF7
    beq     peek_go
    ldrb    r2, [r1, #3]
    cmp     r2, #5
    blo     pk_a
    ldr     r3, [r1, #8]           @ len septet (cnt 5,6)
    lsl     r3, r3, #7
    and     r2, r0, #0x7F
    orr     r3, r3, r2
    str     r3, [r1, #8]
    b       pk_inc
pk_a:
    ldr     r3, [r1, #4]           @ addr septet (cnt 0-4)
    lsl     r3, r3, #7
    and     r2, r0, #0x7F
    orr     r3, r3, r2
    str     r3, [r1, #4]
pk_inc:
    ldrb    r2, [r1, #3]
    adds    r2, r2, #1
    strb    r2, [r1, #3]
    b       rx_done
peek_go:
    bl      do_peek
    movw    r1, #0xFFF0
    movt    r1, #0x2002
    movs    r2, #0
    strb    r2, [r1, #2]           @ st = 0
    b       rx_done

st_pokehdr:
    cmp     r0, #0xF7
    beq     op_done
    ldrb    r2, [r1, #3]
    cmp     r2, #5
    blo     ph_a
    ldr     r3, [r1, #8]
    lsl     r3, r3, #7
    and     r2, r0, #0x7F
    orr     r3, r3, r2
    str     r3, [r1, #8]
    b       ph_inc
ph_a:
    ldr     r3, [r1, #4]
    lsl     r3, r3, #7
    and     r2, r0, #0x7F
    orr     r3, r3, r2
    str     r3, [r1, #4]
ph_inc:
    ldrb    r2, [r1, #3]
    adds    r2, r2, #1
    strb    r2, [r1, #3]
    cmp     r2, #7
    blo     rx_done
    movs    r2, #0x53              @ header complete -> streaming
    strb    r2, [r1, #2]
    movs    r2, #0
    strb    r2, [r1, #13]          @ nibble phase = 0
    b       rx_done

st_pokedata:
    cmp     r0, #0xF7
    beq     op_done
    ldrb    r2, [r1, #13]
    cmp     r2, #0
    bne     pd_lo
    and     r2, r0, #0x0F          @ hi nibble
    lsl     r2, r2, #4
    strb    r2, [r1, #12]          @ latch hi<<4
    movs    r2, #1
    strb    r2, [r1, #13]
    b       rx_done
pd_lo:
    ldrb    r2, [r1, #12]
    and     r3, r0, #0x0F
    orr     r2, r2, r3             @ full byte
    ldr     r3, [r1, #4]           @ target addr
    strb    r2, [r3]
    adds    r3, r3, #1
    str     r3, [r1, #4]           @ addr++
    movs    r2, #0
    strb    r2, [r1, #13]          @ phase = 0
    b       rx_done

st_call:
    cmp     r0, #0xF7
    beq     call_go
    ldrb    r2, [r1, #3]
    cmp     r2, #5
    blo     cl_a
    cmp     r2, #10
    blo     cl_b
    ldr     r3, [r1, #12]          @ arg1 (cnt 10-14)
    lsl     r3, r3, #7
    and     r2, r0, #0x7F
    orr     r3, r3, r2
    str     r3, [r1, #12]
    b       cl_inc
cl_a:
    ldr     r3, [r1, #4]           @ target (cnt 0-4)
    lsl     r3, r3, #7
    and     r2, r0, #0x7F
    orr     r3, r3, r2
    str     r3, [r1, #4]
    b       cl_inc
cl_b:
    ldr     r3, [r1, #8]           @ arg0 (cnt 5-9)
    lsl     r3, r3, #7
    and     r2, r0, #0x7F
    orr     r3, r3, r2
    str     r3, [r1, #8]
cl_inc:
    ldrb    r2, [r1, #3]
    adds    r2, r2, #1
    strb    r2, [r1, #3]
    b       rx_done
call_go:
    movs    r2, #0xC0              @ st = CALL-pending (scanner executes)
    strb    r2, [r1, #2]
    b       rx_done

op_done:
    movs    r2, #0
    strb    r2, [r1, #2]           @ st = 0
    b       rx_done
rx_reset:
    movs    r2, #0
    strb    r2, [r1, #2]
rx_done:
    pop     {r0, lr}               @ restore byte
    cmp     r0, #0xF0              @ displaced #2 (Z for the bne at 0x08070382)
    movw    r3, #0x0381
    movt    r3, #0x0807            @ 0x08070381 = 0x08070380 | thumb
    bx      r3

@ ================= scanner_veneer (spliced at 0x0801AAD0) — deferred CALL executor =================
    .thumb_func
scanner_veneer:
    push    {r0, r1, r2, r3, r12, lr}
    movw    r1, #0xFFF0
    movt    r1, #0x2002
    ldrb    r2, [r1, #2]
    cmp     r2, #0xC0
    bne     sv_cont
    movs    r2, #0
    strb    r2, [r1, #2]           @ clear pending before the call
    ldr     r12, [r1, #4]          @ target
    ldr     r0, [r1, #8]           @ arg0 -> r0
    ldr     r3, [r1, #12]          @ arg1
    mov     r1, r3                 @ arg1 -> r1
    orr     r12, r12, #1           @ thumb bit
    blx     r12                    @ result in r0 (callee preserves r4-r11, AAPCS)
    mov     r3, r0                 @ stash result (r3 pushed)
    movs    r0, #0xF0
    bl      emit
    movs    r0, #0x7D
    bl      emit
    movs    r0, #0x55
    bl      emit
    mov     r0, r3
    bl      emit_wn                @ result, 8 nibbles MSB-first
    movs    r0, #0xF7
    bl      emit
sv_cont:
    pop     {r0, r1, r2, r3, r12, lr}
    stmdb   sp!, {r4-r11, lr}      @ displaced prologue
    movw    r3, #0xAAD5
    movt    r3, #0x0801            @ continue at 0x0801AAD4 (|thumb)
    bx      r3

@ ================= keydup_veneer (spliced at 0x0802C7E8) — KEY_DUP tee =================
    .thumb_func
keydup_veneer:
    push    {r0, r1, r2, r3, r12, lr}   @ r0=type, r1=code on entry
    movw    r2, #0xFFF0
    movt    r2, #0x2002
    ldrb    r3, [r2, #1]           @ flags
    tst     r3, #1
    beq     kd_cont
    mov     r2, r0                 @ type
    mov     r3, r1                 @ code
    movs    r0, #0xF0
    bl      emit
    movs    r0, #0x7D
    bl      emit
    movs    r0, #0x21
    bl      emit
    mov     r0, r2
    bl      emit_bn                @ type
    mov     r0, r3
    bl      emit_bn                @ code
    movs    r0, #0xF7
    bl      emit
kd_cont:
    pop     {r0, r1, r2, r3, r12, lr}
    stmdb   sp!, {r4-r11, lr}
    movw    r3, #0xC7ED
    movt    r3, #0x0802            @ continue at 0x0802C7EC (|thumb)
    bx      r3

@ ================= sddup_veneer (spliced at 0x0806B5C0 f_write) — SD_DUP tee =================
    .thumb_func
sddup_veneer:
    push    {r0, r1, r2, r3, r12, lr}   @ r0=fp,r1=buf,r2=len,r3=*bw on entry
    movw    r3, #0xFFF0
    movt    r3, #0x2002
    ldrb    r3, [r3, #1]           @ flags
    tst     r3, #2
    beq     sd_cont
    mov     r3, r2                 @ len
    cmp     r3, #30
    bls     sd_lenok
    movs    r3, #30                @ cap FILE_DATA 30 B/write (128B ring limit; SD_DUP best-effort, drops under load)
sd_lenok:
    movs    r0, #0xF0
    bl      emit
    movs    r0, #0x7D
    bl      emit
    movs    r0, #0x41
    bl      emit
    movs    r2, #0                 @ index
sd_loop:
    cmp     r2, r3
    bhs     sd_tail
    ldrb    r0, [r1, r2]
    bl      emit_bn                @ preserves r1,r2,r3
    adds    r2, r2, #1
    b       sd_loop
sd_tail:
    movs    r0, #0xF7
    bl      emit
sd_cont:
    pop     {r0, r1, r2, r3, r12, lr}
    stmdb   sp!, {r4-r11, lr}
    movw    r3, #0xB5C5
    movt    r3, #0x0806            @ continue at 0x0806B5C4 (|thumb)
    bx      r3

@ ================= do_peek: read len bytes from addr, emit 0x51 reply =================
    .thumb_func
do_peek:
    push    {r4, r5, r6, r7, r8, lr}       @ r8 pads to an even count (8-byte SP alignment for emit's C call)
    movw    r7, #0xFFF0
    movt    r7, #0x2002
    ldr     r6, [r7, #4]           @ addr
    ldr     r5, [r7, #8]           @ len
    cmp     r5, #16
    bls     dp_ok
    movs    r5, #16
dp_ok:
    movs    r0, #0xF0
    bl      emit
    movs    r0, #0x7D
    bl      emit
    movs    r0, #0x51
    bl      emit
    movs    r4, #0
dp_loop:
    cmp     r4, r5
    bhs     dp_tail
    ldrb    r0, [r6, r4]
    bl      emit_bn
    adds    r4, r4, #1
    b       dp_loop
dp_tail:
    movs    r0, #0xF7
    bl      emit
    pop     {r4, r5, r6, r7, r8, pc}

@ ================= emit helpers =================
    .thumb_func
emit_bn:                           @ r0 = byte -> emit hi then lo nibble
    push    {r4, lr}
    uxtb    r4, r0
    lsr     r0, r4, #4
    bl      emit
    and     r0, r4, #0x0F
    bl      emit
    pop     {r4, pc}

    .thumb_func
emit_wn:                           @ r0 = 32-bit -> emit 8 nibbles MSB-first
    push    {r4, r5, r6, lr}       @ r6 pads to an even count (8-byte SP alignment for emit's C call)
    mov     r4, r0
    movs    r5, #28
wn_loop:
    lsr     r0, r4, r5
    and     r0, r0, #0x0F
    bl      emit
    subs    r5, r5, #4
    bpl     wn_loop
    pop     {r4, r5, r6, pc}

    .thumb_func
emit:                              @ r0 = MIDI byte via the stock MIDI-A ring routine (0x080704FC, USART6 OUT)
    push    {r0, r1, r2, r3, r12, lr}
    movw    r3, #0x04FD
    movt    r3, #0x0807            @ 0x080704FD (0x080704FC | thumb)
    blx     r3
    pop     {r0, r1, r2, r3, r12, lr}
    bx      lr
```

## The patcher

Python 3, standard library only. It checks your 4.03 image by its whole-file SHA-256, writes the four splices,
pads to the block base and appends the block, then checks the result's SHA-256 before writing. File offset =
address − `0x08010000`.

```python
#!/usr/bin/env python3
"""Make a PyraOS 4.03-M1 firmware image from your own stock Squarp PyraOS 4.03 `PyraOs.bin`.

    python3 pyraos-4.03-m1-patch.py PyraOs.bin PyraOs-4.03-M1.bin

PyraOS 4.03-M1 is stock PyraOS 4.03 plus a small SysEx monitor (PEEK/POKE/CALL/SET_FLAGS) and two
passive tees (KEY_DUP, SD_DUP); see pyraos-4.03-m1.md for what it does and the source of the added
code. This script holds only the added code (our own, assembled Thumb-2), the four splice branches,
the addresses they go to, and SHA-256 hashes; it needs your own copy of Squarp's 4.03 `PyraOs.bin`.
It refuses anything that is not byte-for-byte that build, and checks its own result. Write the output
to a FAT32 SD card as `PyraOs.bin` and flash it the normal way (power on holding the menu encoder).
Keep your stock `PyraOs.bin`: it is your way back (flash it the same way). Python 3, standard library.
"""
import hashlib
import sys

BASE = 0x08010000                # the image is linked here; file offset = address - BASE
BLOB_VMA = 0x0809B000            # the added code is appended at this address, in erased flash
PAD_TO = BLOB_VMA - BASE         # pad the stock image to here with 0xFF, then append the blob
STOCK_SHA256 = "d81eb2e7be582c41dd7ede38075c4cb47e3dcc6e9ad085bba9c0273255266472"   # Squarp PyraOS 4.03
RESULT_SHA256 = "53c8a909bf0258b5ce30f434f6b2eaa9997efda81db3a3d6112b84cf5217304c"  # PyraOS 4.03-M1

# The assembled added code (804 bytes), position-independent Thumb-2 from pyraos-4.03-m1.s. Its entry
# (the RX veneer) is at offset 0; the other three veneers follow. No Squarp code is in here.
BLOB = bytes.fromhex("""
    c0b201b54ff6f071c2f202010a785a2a04d05a220a7000224a708a70f02802d1
    01228a70b6e08a78012a0cd0022a10d0102a1fd0502a24d0522a45d0532a63d0
    542a7ad0a6e07d2840f0a28002228a70a0e0102806d0502804d0522802d05428
    00d095e088700022ca7000234b608b60cb608fe0f72800f0888000f07f024a70
    88e0f72817d0ca78052a08d38b684feac31300f07f0243ea02038b6007e04b68
    4feac31300f07f0243ea02034b60ca78521cca706ee000f0f3f84ff6f071c2f2
    020100228a7065e0f7285ed0ca78052a08d38b684feac31300f07f0243ea0203
    8b6007e04b684feac31300f07f0243ea02034b60ca78521cca70072a4ad35322
    8a7000224a7345e0f7283ed04a7b002a07d100f00f024fea02120a7301224a73
    38e00a7b00f00f0342ea03024b681a705b1c4b6000224a732ce0f72822d0ca78
    052a0ad30a2a11d3cb684feac31300f07f0243ea0203cb6010e04b684feac313
    00f07f0243ea02034b6007e08b684feac31300f07f0243ea02038b60ca78521c
    ca7007e0c0228a7004e000228a7001e000228a70bde80140f02840f28133c0f6
    070318472de90f504ff6f071c2f202018a78c02a19d100228a70d1f804c08868
    cb6819464cf0010ce0470346f02000f09ff87d2000f09cf8552000f099f81846
    00f08af8f72000f093f8bde80f502de9f04f4af6d523c0f6010318472de90f50
    4ff6f072c2f20202537813f0010f13d002460b46f02000f07bf87d2000f078f8
    212000f075f8104600f05bf8184600f058f8f72000f06cf8bde80f502de9f04f
    4cf2ed73c0f6020318472de90f504ff6f073c2f202035b7813f0020f17d01346
    1e2b00d91e23f02000f052f87d2000f04ff8412000f04cf800229a4204d2885c
    00f02ff8521cf8e7f72000f041f8bde80f502de9f04f4bf2c553c0f606031847
    2de9f0414ff6f077c2f202077e68bd68102d00d91025f02000f02af87d2000f0
    27f8512000f024f80024ac4204d2305d00f007f8641cf8e7f72000f019f8bde8
    f08110b5c4b24fea141000f011f804f00f0000f00df810bd70b504461c2524fa
    05f000f00f0000f003f82d1ff7d570bd2de90f5040f2fd43c0f607039847bde8
    0f507047
""".replace("\n", "").replace(" ", ""))

# Four 4-byte splices: at each site the stock instruction(s) are replaced by `b.w` into a veneer, which
# runs the displaced instruction(s) and returns. (addr, expected stock bytes, the b.w bytes we write.)
SPLICES = [
    (0x0807037C, "c0b2f028", "2af040be"),   # vector_55 RX ISR (displaces uxtb r0,r0 ; cmp r0,#0xf0)
    (0x0801AAD0, "2de9f04f", "80f068bb"),   # scanner task  (deferred-CALL executor; displaces the prologue)
    (0x0802C7E8, "2de9f04f", "6ef008bd"),   # panel-key dispatch (KEY_DUP tee)
    (0x0806B5C0, "2de9f04f", "2ff043be"),   # f_write (SD_DUP tee)
]


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    src, out = argv
    img = bytearray(open(src, "rb").read())
    if hashlib.sha256(img).hexdigest() != STOCK_SHA256:
        print(f"refused: {src} is not stock Squarp PyraOS 4.03 (its SHA-256 differs); nothing written")
        return 1
    assert len(BLOB) == 804 and len(img) == PAD_TO - 0x730      # stock ends at 0x0809A8D0
    for addr, exp, new in SPLICES:
        off = addr - BASE
        if img[off:off + 4].hex() != exp:
            print(f"refused: unexpected bytes at {addr:#010x}; nothing written")
            return 1
        img[off:off + 4] = bytes.fromhex(new)
    img += b"\xff" * (PAD_TO - len(img))
    img += BLOB
    if hashlib.sha256(img).hexdigest() != RESULT_SHA256:
        print("internal error: the result is not the expected PyraOS 4.03-M1 image; nothing written")
        return 3
    open(out, "wb").write(img)
    print(f"{out}: PyraOS 4.03-M1, {len(img)} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
```
