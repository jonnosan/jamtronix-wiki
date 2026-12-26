# PyraOS 4.03-M3: a patched PyraOS with a SysEx monitor and remote panel

**PyraOS 4.03-M3** is our patch of Squarp's PyraOS 4.03 for the Pyramid (MK1). It is not a Squarp release — the
base stays 4.03 and the suffix marks ours. It adds a handful of SysEx commands and two passive tees, and changes
nothing else:

- a **SysEx monitor** — PEEK, POKE and CALL any address, plus SET_FLAGS (`F0 7D op … F7`), over the Pyramid's **own USB
  port** or MIDI IN; the answer goes back the way the request came (USB, or MIDI OUT A);
- a **KEY_DUP tee**: mirror every front-panel event (buttons, pads, encoders) as SysEx;
- a **SD_DUP tee**: mirror the start of every SD-card write as SysEx;
- **the version on screen**: the start-up screen and SETTINGS > INFO say `4.03-M3`;
- **800 bytes of RAM** set aside at a fixed address for the patch's own state and its USB queue.

With it a Pyramid can be driven and read from a computer over one USB cable: **CALL** the panel-key dispatcher to inject any button,
pad, transport key or chord, and **PEEK** the display framebuffer to read the screen. The point is to explore and
operate a running unit over MIDI without a new build for every experiment. This page describes the additions, the
wire format, how the patch is spliced into the image and flashed, what the tees are good for, the source
of the added code, and a Python script that turns your own copy of the stock 4.03 `PyraOs.bin` into a 4.03-M3
image. **No Squarp code is published here**: the script holds only our bytes, the addresses they go to, and
SHA-256 hashes.

Like our [EOS 4.63](https://wiki.jamtronix.com/e6400/eos-4.63/index.md) patch for the E-mu E6400, this is distributed as a delta you apply to
your own stock image, never as an image.

A ready host CLI that builds and flashes this patch and then drives the unit (press keys, read the screen, peek
memory) is [jonnosan/jtx-remote](https://github.com/jonnosan/jtx-remote) — its `pyramid` plugin. The patcher below
is the self-contained reference.

## Status

Built off line, run in an emulator, then flashed and exercised on one MK1. Stock 4.03 reflashes at any time (see
[Installing](#installing)). Everything below was done over the Pyramid's own USB port, on macOS, unless it says otherwise. T8, T9's full key capture, T10's
project load, T12 and T13 were measured on 4.03-M2, the same code without the version on screen; the rest on both.

| ID | Item | Result | Tag |
|---|---|---|---|
| T1 | Flashed by Squarp's own SD update path | the 4.03-M3 image on the card, power on holding the menu encoder; the unit booted | measured 24 Dec 2026 |
| T2 | The boot loader does not validate the app | an image with spliced and appended code boots, so there is no CRC or signature rejection (a `VERSION` check exists, our images pass it) | measured 17 and 24 Dec 2026 |
| T3 | USB | enumerates with no driver as `Pyramid MIDI USB`. **Straight after flashing, with the cable in all along, it was not seen until the unit had been switched off and on again** (once; not tried twice) | measured 24 Dec 2026 |
| T4 | PEEK | the whole added block and 64 KB of boot loader read back right: 1,000 requests, none lost, 2.6 ms each | measured 24 Dec 2026 |
| T5 | While the sequencer runs | 10,000 requests while playing with SYNC USB on, and 10,000 stopped: none lost; the outgoing clock stayed even (20.8 ms median, 21.2 ms longest at 120 BPM) | measured 24 Dec 2026 |
| T6 | CALL | the hardware-version routine returned its result (`0x84`); 500 CALLs each followed at once by a PEEK, all answered | measured 24 Dec 2026 |
| T7 | POKE, SET_FLAGS | a byte of the patch's spare RAM written, read back and put back; KEY_DUP on and off | measured 24 Dec 2026 |
| T8 | USB bus resets with replies in flight | five of five recovered | measured 24 Dec 2026 |
| T9 | Remote panel | every panel control's code captured by KEY_DUP; keys driven back by CALL into the dispatcher switch modes, run the transport and open the menus, confirmed on the screen and in the unit's own state | measured 24 Dec 2026 |
| T10 | Inject reach | the whole panel: buttons, pads, the transport cluster, held chords, encoder clicks **and encoder turns** (scale key, tempo with BPM held, menu cursors, encoders 1 to 5). A project was picked from the LOAD list, loaded and played with nobody at the panel | measured 24 Dec 2026 |
| T11 | Screen read | the 1 KB framebuffer read by PEEK renders the live display, in 0.17 s | measured 24 Dec 2026 |
| T12 | SAVE | a project recorded and saved at the panel has a whole `core.pyr` and track file on the card; in the emulator the card after a load and SAVE is byte for byte what stock 4.03 leaves | measured 24 Dec 2026; code (emulated) |
| T13 | MIDI IN and MIDI OUT A | 300 requests, none lost, 17 ms each; the screen in 1.2 s; 100 more while a song played, none lost; 100 with USB requests at the same moment, both answered right. Answers came out on MIDI A only, never on MIDI B or USB | measured 24 Dec 2026 |
| T14 | Off line | at each of the five hooks every register the stock code still needs matches stock's; ordinary USB MIDI reaches the stock event queue unchanged; a byte diff against stock is exactly the five splices, the three changes for the version text and the appended block | code (emulated) |

**Flash at your own risk**, and keep your stock `PyraOs.bin`: it is your way back (T1, [Installing](#installing)).
POKE writes any address and CALL runs any existing code, so both can crash or corrupt a running unit; they are
dormant until used. The monitor does not write flash.

## Checking which version is running

The start-up screen (bottom left) and SETTINGS > INFO > PYRAOS VERSION say **4.03-M3**; stock says 4.03. Over MIDI, PEEK 7 bytes
at **`0x0809B006`** and they read `4.03-M3`. Stock 4.03 answers nothing. Project files keep stock's own `VERSION:43`.
[measured 24 Dec 2026; the project file: code]

## Installing

1. Get your own stock Squarp **PyraOS 4.03** `PyraOs.bin` (567,504 bytes, SHA-256 in [sources.md](https://wiki.jamtronix.com/pyramid/sources/index.md) B1;
   Squarp's [firmware page](https://squarp.net/legacy/pyramid/firmware/)).
2. Save the [script below](#the-patcher) as `pyraos-4.03-m3-patch.py` and run
   `python3 pyraos-4.03-m3-patch.py PyraOs.bin PyraOs-4.03-M3.bin`. It refuses any image that isn't byte-for-byte
   stock 4.03 and checks its own output.
3. Copy the result onto a FAT32 SD card as **`PyraOs.bin`** (the updater only looks for that name).
4. Power on holding the menu encoder and wait a few seconds, as for any PyraOS update. Like every update, this erases the
   saved settings and the CV calibration ([boot-and-firmware.md](https://wiki.jamtronix.com/pyramid/boot-and-firmware/index.md#firmware-update), P5).
5. For USB, set SETTINGS > MISC > USB to ON and save the settings. Either way switch off and on once more: the port is
   started only at power-on (T3).
6. Check it took: PEEK `0x0809B006` answers (above).

**Recovery.** The SD updater runs in the boot loader, before the app (T2; [boot-and-firmware.md](https://wiki.jamtronix.com/pyramid/boot-and-firmware/index.md)),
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
| H→P | `0x10` | **SET_FLAGS** | one byte: bit0 KEY_DUP, bit1 SD_DUP (writes the flags cell) | measured 24 Dec 2026 |
| H→P | `0x50` | **PEEK** | address (5 septets) + length (2 septets), length **capped at 16**; device replies `0x51` | measured 24 Dec 2026 |
| P→H | `0x51` | **PEEK_DATA** | the requested bytes, two nibbles each | measured 24 Dec 2026 |
| H→P | `0x52` | **POKE** | address (5 septets) + length (2 septets) + the bytes, two nibbles each. **Writes any address** (RAM or memory-mapped); no floor. Stops at its stated length. Keep it to 256 bytes a message over USB | measured 24 Dec 2026 |
| H→P | `0x54` | **CALL** | target (5) + arg0 (5) + arg1 (5 septets); the routine is run as `r0 = f(arg0, arg1)` and the device replies `0x55` | measured 24 Dec 2026 |
| P→H | `0x55` | **CALL_RESULT** | `r0`, as eight nibbles most-significant first | measured 24 Dec 2026 |
| P→H | `0x21` | **KEY_EVENT** (while KEY_DUP) | the panel event's `type` and `code`, two nibbles each | measured 24 Dec 2026 |
| P→H | `0x41` | **FILE_DATA** (while SD_DUP) | up to 30 bytes of one SD write, two nibbles each | measured 17 Dec 2026 |

Notes:

- **KEY_INJECT is CALL.** There is no separate inject op: inject a panel key by CALL-ing the panel-key dispatcher
  `0x0802C7E8` with `arg0 = type`, `arg1 = code` (the codes are in [midi-undocumented.md](https://wiki.jamtronix.com/pyramid/midi-undocumented/index.md),
  "Panel key codes"). A press then a release is a tap; hold a modifier (press with no release), tap a pad, then
  release the modifier for a chord. Let a mode button go within 0.1 s: held longer it does not switch. An encoder step is
  one message, `arg0 = 0x20 + n` or `0x10 + n`, with no release. [measured 24 Dec 2026]
- **Screen-read is PEEK.** PEEK the 1 KB framebuffer at **`0x1000C7DC`** (128×64, one bit per pixel, column-major:
  byte `x*8 + (y>>3)`, bit `y&7`). PEEK caps a reply at 16 bytes, so a full screen is 64 requests. [measured 24 Dec 2026]
- The two P→H families are emitted **only while their flag is set** — they are tees, not replies to a request. **Each port
  has its own flags and its own parser**: SET_FLAGS over USB turns the tee on for USB only.
- PEEK and CALL run only when the frame is complete; any other frame is ignored. Real-time bytes inside a frame are
  skipped. One CALL can wait for the scan task at a time (it runs every 2 ms); a second one sent before the first
  has started is dropped, so wait for each `0x55`. [code (emulated)]
- **Over USB** replies wait in a queue of 127 four-byte events and go out one packet every 2 ms. A stock send (a note, a
  clock) that lands while our packet is waiting for the host discards it, as it does stock's own, so a host should
  time out and ask again. None was lost in 20,000 (T5). Don't blindly repeat a CALL: it may have run.
- **Keep a SysEx to the Pyramid under about 750 bytes over USB**: longer ones arrived damaged from there on, every time,
  sent from macOS; which side cuts them isn't known. 256 data bytes in a POKE always arrived. [measured 24 Dec 2026]
- **On MIDI OUT A** the stock ring is 128 bytes and clears on overflow, so a reply that shares the port with clock or notes
  can be lost: none of 100 was while a song played, but stop the transport to be sure.

A minimal host side, as bytes (plain `python-rtmidi`-style port; no dependencies of ours):

```python
def septets(v, n):                      # n 7-bit bytes, most significant first
    return [(v >> (7 * (n - 1 - i))) & 0x7F for i in range(n)]

def nibbles(data):                      # each byte as two 7-bit bytes, high nibble first
    return [x for b in data for x in (b >> 4, b & 0x0F)]

def peek(addr, n):                      # n <= 16
    return [0xF0, 0x7D, 0x50, *septets(addr, 5), *septets(n, 2), 0xF7]

def poke(addr, data):                   # up to 256 bytes a message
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
and stock leaves flash from `0x0809A8D0` to the end of the sector erased, so there is room to append code. 4.03-M3
adds a **position-independent block at `0x0809B000`** (the stock image padded to there with `0xFF`, then the block)
and redirects five sites into it with one `b.w` each:

| ID | Site | Stock there | Redirected to | What the veneer does | Tag |
|---|---|---|---|---|---|
| X1 | `0x0807037C` | `uxtb r0,r0 ; cmp r0,#0xf0` | the RX veneer | the MIDI IN receive path (one byte per interrupt): feed each byte to that port's parser, run the two displaced instructions, return | code |
| X2 | `0x0801AAD0` | the function prologue | the scanner veneer | in the panel-scan task, every 2 ms: run a waiting CALL, send a packet of queued USB replies, then the prologue | code |
| X3 | `0x0802C7E8` | the function prologue | the KEY_DUP veneer | if KEY_DUP is on, emit the panel event as `0x21`; then the prologue. This is also the function CALL injects into | code |
| X4 | `0x0806B5C0` | the function prologue | the SD_DUP veneer | if SD_DUP is on, emit the write's bytes as `0x41`; then the prologue. It returns through `r12`: `r3` is f_write's fourth argument | code |
| X5 | `0x0806EFB0` | `ldrb.w r0,[lr]` | the USB RX veneer | in the USB receive callback, once per accepted event: feed SysEx events (code index 4 to 7) to the USB port's parser and skip stock's queue, where they would be ignored anyway; everything else goes on as in stock | code |

Each site's displaced instruction(s) are not PC-relative, so the veneer runs them unchanged and branches back to
the instruction after the splice — no stock code is moved. The block has five veneers plus the monitor, PEEK/POKE/CALL
workers and byte emitters; it is built with `movw`/`movt` (no literal pools) so it stays position-independent and
its entry is at offset 0.

The patch keeps its state in **CCM RAM at `0x1000F000`–`0x1000F31F`**, above the highest CCM address stock 4.03 loads
(`0x1000E3CC`). That RAM isn't cleared at boot, so a magic word is checked and everything initialised on the first byte
that ever arrives. A CALL runs in the scan task, not in the receive interrupt, so a called routine runs in a normal thread
context (on that task's 400-byte stack). Replies on MIDI OUT A go through the stock ring routine at `0x080704FC`. Replies
over USB are built whole with interrupts off, queued, and sent from the scan task from a buffer of the patch's own: it waits
for the endpoint to be free (at most 0.2 s), flushes its FIFO with `0x0806DD4A` as stock does, clears the old transfer's flag
and starts the new one with `0x0806DBDE`. [code (emulated)]

## The two tees

**KEY_DUP** mirrors each panel event (the `type`/`code` pair the scanner dispatches) as `0x21`. Turn it on, press a
control, read its code: the key map documents itself (it is tabulated in
[midi-undocumented.md](https://wiki.jamtronix.com/pyramid/midi-undocumented/index.md)). [measured 24 Dec 2026, over USB]

**SD_DUP** mirrors the first 30 bytes of each SD write as `0x41`. It shows what a SAVE writes, but **it is not a backup**: `core.pyr`
is written one character at a time, faster than any port drains, and frames that don't fit are dropped. Over USB they are
dropped whole. On MIDI OUT A the 128-byte ring clears in the middle of a frame and leaves an `F0 …` with no `F7`, which can
stall a MIDI interface until it is reset, so leave SD_DUP off there. [code (emulated); the MIDI OUT A overflow measured 17 Dec 2026]

## What changes against stock 4.03

| ID | Where | Change | Tag |
|---|---|---|---|
| C1 | `0x0807037C`, `0x0801AAD0`, `0x0802C7E8`, `0x0806B5C0`, `0x0806EFB0` | four bytes at each, a `b.w` into the added block | code |
| C2 | `0x0809A8D0`–`0x0809AFFF` | `0xFF` padding to the block base | code |
| C3 | `0x0809B000`+ | the 1,328-byte added block (veneers, monitor, two texts) | code |
| C5 | `0x08051AA4`, `0x0802B894` | the pointers to the two version formats, now to ours | code |
| C6 | `0x0802B870` | two bytes: the box behind the start-up version is 12 pixels wider | code |
| C4 | `0x1000F000`–`0x1000F31F` (CCM RAM) | used at run time for the patch's state, not reserved by the linker | code |

Nothing else differs; the patcher checks the whole result against a SHA-256.

## Source of the added code

ARM Thumb-2 for the Cortex-M4. Assembled with `clang -target armv7em-none-eabi -mthumb` and its `.text` extracted
(`objcopy -O binary`), it is exactly the 1,328-byte block the patcher appends; the patcher embeds those bytes so you
don't need the toolchain, and this is the source they came from.

```asm
@ PyraOS 4.03-M3 (ARM Thumb-2, Cortex-M4): a SysEx monitor (PEEK, POKE, CALL) and two tees (KEY_DUP, SD_DUP), over USB and MIDI IN.
@ Position-independent (movw/movt, no literal pools). The blob loads at 0x0809B000, `veneer` at offset 0.
@
@ Five hooks, each displacing one 4-byte site and returning after it:
@   veneer          <- 0x0807037C  DIN RX ISR (vector_55)
@   usb_veneer      <- 0x0806EFB0  USB OUT endpoint callback (from vector_83), per accepted USB-MIDI event
@   scanner_veneer  <- 0x0801AAD0  panel scan, IHM_Loop task, every 2 ms: runs CALLs, sends queued USB replies
@   keydup_veneer   <- 0x0802C7E8  key dispatch (KEY_DUP)
@   sddup_veneer    <- 0x0806B5C0  f_write (SD_DUP)
@
@ Each port (USB, DIN) has its own parser state and its own flags, so a frame on one
@ can't disturb the other, and a reply goes to the port the request came from (DIN replies leave on MIDI A).
@ Real-time bytes inside a frame are skipped; any other status byte aborts it; PEEK
@ and CALL run only when complete; POKE stops at its stated length.
@
@ USB output: whole frames go into a queue of USB-MIDI events (a frame that does not fit is dropped whole). The
@ scanner sends up to 60 bytes, whole frames where they fit, when EP1 IN is idle (or stuck for 0.2 s). A stock send
@ during our transfer discards ours, as it does its own: hosts must time out and ask again (but not repeat a CALL
@ blindly). SD_DUP is a sample of a save, not a backup: text files are written a byte at a time and fill the queue.
@
@ RAM: 0x1000F000-0x1000F31F (CCM), above everything stock 4.03 loads an address for. U = 0x1000F000:
@   +00 USB port, +10 DIN port: [1] flags [2] st [3] cnt [4] slot A [8] slot B [12] slot C
@   +20 magic  +24 head  +28 tail  +2C saved PRIMASK  +30 pkcnt.b +31 drop.b +32 drops.h  +34 packet bytes  +38 busy scans.b
@   +40 transmit buffer (64)   +100 event queue (128 x 4)
@   +300 USB, +310 DIN pending CALL: [0] waiting.b [4] target [8] arg0 [12] arg1
@ st: 0 idle | 1 got F0 | 2 got 7D | 0x10 0x50 0x52 0x54 the op | 0x53 POKE data

    .syntax unified
    .cpu cortex-m4
    .thumb
    .text
    .global veneer
    .global usb_veneer
    .global scanner_veneer
    .global keydup_veneer
    .global sddup_veneer

    .macro LDU reg
    movw    \reg, #0xF000
    movt    \reg, #0x1000
    .endm
    .macro GOTO reg, hi, lo              @ lo has the thumb bit set
    movw    \reg, #\lo
    movt    \reg, #\hi
    bx      \reg
    .endm
    .macro EMITI byte
    movs    r0, #\byte
    bl      emit
    .endm

@ ---- DIN RX (r0 = byte; r4 live) ----
    .thumb_func
veneer:
    uxtb    r0, r0                 @ displaced #1
    push    {r0, lr}               @ these four bytes are what a host's `ping` looks for
    b       v_go
    .ascii  "4.03-M3\0"            @ 0x0809B006: version text
v_go:
    bl      ensure
    add     r1, r1, #0x10
    bl      feed
    pop     {r0, lr}
    cmp     r0, #0xF0              @ displaced #2 (its Z is used)
    GOTO    r3, 0x0807, 0x0381

@ ---- USB RX (r0 = header, r7 r6 r1 = the three bytes, r12 = 0, lr = &ring head; r10 is free here) ----
    .thumb_func
usb_veneer:
    and     r10, r0, #0x0F
    sub     r10, r10, #4
    cmp     r10, #3
    bhi     uv_stock
    cmp     r10, #1
    bne     uv_sysex               @ CIN 4, 6, 7
    cmp     r7, #0xF8              @ stock takes a real-time byte sent as CIN 5
    blo     uv_sysex
uv_stock:
    ldrb.w  r0, [lr, #0]           @ displaced
    GOTO    r10, 0x0806, 0xEFB5
uv_sysex:                          @ stock ignores these events; don't let them fill its ring
    push    {r0, r1, r2, r3, r12, lr}
    bl      ensure
    mov     r0, r7
    bl      feed
    cmp     r10, #1                @ CIN 5: one byte
    beq     uv_done
    LDU     r1
    mov     r0, r6
    bl      feed
    cmp     r10, #2                @ CIN 6: two bytes
    beq     uv_done
    LDU     r1
    ldrb    r0, [sp, #4]
    bl      feed
uv_done:
    pop     {r0, r1, r2, r3, r12, lr}
    GOTO    r10, 0x0806, 0xEFF9    @ next event

@ ---- ensure: r1 = U, set up once (CCM is not cleared at boot). Clobbers r2, r3 ----
    .thumb_func
ensure:
    LDU     r1
    movw    r2, #0x4D32
    movt    r2, #0x5059
    ldr     r3, [r1, #0x20]
    cmp     r3, r2
    beq     en_ret
    push    {r0, r2}
    movs    r0, #0
    movs    r3, #0x3C
en_loop:
    str     r0, [r1, r3]
    subs    r3, r3, #4
    bpl     en_loop
    strb.w  r0, [r1, #0x300]
    strb.w  r0, [r1, #0x310]
    pop     {r0, r2}
    str     r2, [r1, #0x20]
en_ret:
    bx      lr

@ ---- feed: r0 = byte, r1 = port. Clobbers r0-r3, r12 ----
    .thumb_func
feed:
    cmp     r0, #0xF8
    bhs     fd_ret                 @ real time: not part of the frame
    ldrb    r2, [r1, #2]
    cmp     r0, #0xF0
    beq     fd_start
    cmp     r2, #0
    beq     fd_ret
    cmp     r0, #0xF7
    beq     fd_end
    cmp     r0, #0x80
    bhs     fd_reset
    cmp     r2, #1
    beq     fd_id
    cmp     r2, #2
    beq     fd_op
    cmp     r2, #0x10
    beq     fd_flags
    cmp     r2, #0x53
    beq     fd_data
    @ PEEK / POKE header / CALL: septets, five to a slot
    ldrb    r3, [r1, #3]
    cmp     r2, #0x54
    ite     eq
    moveq   r12, #15
    movne   r12, #7
    cmp     r3, r12
    bhs     fd_reset               @ too long
    adds    r2, r3, #1
    strb    r2, [r1, #3]
    movs    r2, #5
    udiv    r3, r3, r2
    add     r3, r1, r3, lsl #2
    ldr     r2, [r3, #4]
    orr     r2, r0, r2, lsl #7
    str     r2, [r3, #4]
    ldrh    r2, [r1, #2]           @ st | cnt << 8
    movw    r3, #0x0752
    cmp     r2, r3
    bne     fd_ret
    movs    r2, #0x53              @ POKE header complete
    strb    r2, [r1, #2]
fd_ret:
    bx      lr
fd_start:
    movs    r2, #1
    strb    r2, [r1, #2]
    bx      lr
fd_id:
    cmp     r0, #0x7D
    bne     fd_reset
    movs    r2, #2
    strb    r2, [r1, #2]
    bx      lr
fd_op:
    cmp     r0, #0x10
    beq     fd_setop
    cmp     r0, #0x50
    beq     fd_setop
    cmp     r0, #0x52
    beq     fd_setop
    cmp     r0, #0x54
    bne     fd_reset
fd_setop:
    movs    r2, #0
    strb    r2, [r1, #3]
    str     r2, [r1, #4]
    str     r2, [r1, #8]
    str     r2, [r1, #12]
    strb    r0, [r1, #2]
    bx      lr
fd_flags:
    strb    r0, [r1, #1]
    bx      lr
fd_data:                           @ slot B = bytes left, [12] = high nibble, [13] = phase
    ldr     r3, [r1, #8]
    cmp     r3, #0
    beq     fd_ret
    ldrb    r2, [r1, #13]
    cmp     r2, #0
    bne     fd_low
    lsls    r2, r0, #4
    strb    r2, [r1, #12]
    movs    r2, #1
    strb    r2, [r1, #13]
    bx      lr
fd_low:
    subs    r3, r3, #1
    str     r3, [r1, #8]
    movs    r2, #0
    strb    r2, [r1, #13]
    ldrb    r2, [r1, #12]
    and     r0, r0, #0x0F
    orr     r0, r0, r2
    ldr     r3, [r1, #4]
    adds    r2, r3, #1
    str     r2, [r1, #4]
    strb    r0, [r3]
    bx      lr
fd_end:
    ldrh    r2, [r1, #2]
    movw    r3, #0x0750            @ PEEK, all 7 septets
    cmp     r2, r3
    beq     do_peek
    movw    r3, #0x0F54            @ CALL, all 15
    cmp     r2, r3
    bne     fd_reset
    ldrb.w  r2, [r1, #0x300]
    cmp     r2, #0
    bne     fd_reset               @ one is still waiting: keep that one
    add     r3, r1, #0x300         @ hand it to the scanner, which leaves the parser free
    ldr     r2, [r1, #4]
    str     r2, [r3, #4]
    ldr     r2, [r1, #8]
    str     r2, [r3, #8]
    ldr     r2, [r1, #12]
    str     r2, [r3, #12]
    movs    r2, #1
    strb    r2, [r3]
fd_reset:
    movs    r2, #0
    strb    r2, [r1, #2]
    bx      lr

do_peek:                           @ r1 = port; returns to feed's caller
    push    {r4, r5, r6, r7, r9, lr}
    mov     r9, r1
    movs    r2, #0
    strb    r2, [r1, #2]
    ldr     r6, [r1, #4]
    ldr     r5, [r1, #8]
    cmp     r5, #16
    it      hi
    movhi   r5, #16
    lsls    r0, r5, #1
    adds    r0, r0, #4
    bl      fopen
    EMITI   0xF0
    EMITI   0x7D
    EMITI   0x51
    movs    r4, #0
dp_loop:
    cmp     r4, r5
    bhs     dp_tail
    ldrb    r0, [r6, r4]
    bl      emit_bn
    adds    r4, r4, #1
    b       dp_loop
dp_tail:
    EMITI   0xF7
    pop     {r4, r5, r6, r7, r9, pc}

@ ---- panel scan, task context ----
    .thumb_func
scanner_veneer:
    push    {r0, r1, r2, r3, r9, lr}
    bl      ready
    bne     sv_cont
    mov     r9, r1
    bl      run_call
    add     r9, r9, #0x10
    bl      run_call
    bl      drain
sv_cont:
    pop     {r0, r1, r2, r3, r9, lr}
    stmdb   sp!, {r4-r11, lr}      @ displaced
    GOTO    r3, 0x0801, 0xAAD5

    .thumb_func
ready:                             @ r1 = U; Z set when our RAM is set up. Clobbers r2, r3
    LDU     r1
    movw    r2, #0x4D32
    movt    r2, #0x5059
    ldr     r3, [r1, #0x20]
    cmp     r3, r2
    bx      lr

    .thumb_func
run_call:                          @ r9 = port
    push    {r4, lr}
    add     r4, r9, #0x300
    ldrb    r2, [r4]
    cmp     r2, #0
    beq     rc_ret
    ldr     r12, [r4, #4]          @ the parser leaves these alone until the flag is clear
    ldr     r0, [r4, #8]
    ldr     r1, [r4, #12]
    movs    r2, #0
    strb    r2, [r4]
    orr     r12, r12, #1
    blx     r12
    mov     r4, r0
    movs    r0, #12
    bl      fopen
    EMITI   0xF0
    EMITI   0x7D
    EMITI   0x55
    lsrs    r0, r4, #24
    bl      emit_bn
    lsrs    r0, r4, #16
    bl      emit_bn
    lsrs    r0, r4, #8
    bl      emit_bn
    mov     r0, r4
    bl      emit_bn
    EMITI   0xF7
rc_ret:
    pop     {r4, pc}

    .thumb_func
drain:                             @ queue -> EP1 IN, at most one packet per scan
    push    {r4, r5, r6, r7, r8, r9, r10, lr}
    LDU     r4
    ldr     r5, [r4, #0x24]        @ head
    ldr     r6, [r4, #0x28]        @ tail
    cmp     r5, r6
    beq     dr_out
    mrs     r7, primask
    cpsid   i                      @ stock starts transfers from a higher task and from TIM2
    movw    r10, #0xBF38           @ the USB device handle
    movt    r10, #0x1000
    ldrb.w  r1, [r10, #0x112]
    cmp     r1, #3                 @ configured?
    beq     dr_up
    str     r5, [r4, #0x28]        @ nobody there: forget it
    b       dr_unmask
dr_up:
    movw    r1, #0x0920
    movt    r1, #0x5000            @ DIEPCTL1
    ldr     r1, [r1]
    cmp     r1, #0
    bpl     dr_idle
    ldrb.w  r1, [r4, #0x38]        @ EPENA: the last transfer hasn't been read yet
    adds    r1, r1, #1
    strb.w  r1, [r4, #0x38]
    cmp     r1, #100
    blo     dr_unmask              @ give it 0.2 s, then restart the endpoint as stock always does
dr_idle:
    movs    r3, #0                 @ bytes copied
    strb.w  r3, [r4, #0x38]
    mov     r9, r3                 @ bytes, and r8 the tail, at the last end of a frame
dr_copy:
    add     r1, r4, r6, lsl #2
    ldr     r2, [r1, #0x100]
    add     r1, r4, r3
    str     r2, [r1, #0x40]
    adds    r6, r6, #1
    and     r6, r6, #127
    adds    r3, r3, #4
    and     r2, r2, #0x0F
    cmp     r2, #4
    itt     ne
    movne   r9, r3
    movne   r8, r6
    cmp     r3, #60                @ always short of 64, so the transfer ends without a zero packet
    beq     dr_full
    cmp     r6, r5
    bne     dr_copy
dr_full:                           @ if stock's flush kills a packet, lose whole frames, not halves
    cmp     r9, #0
    itt     ne
    movne   r3, r9
    movne   r6, r8
    str     r6, [r4, #0x28]
    mov     r5, r3
    mov     r0, r10
    movs    r1, #0x81
    movw    r12, #0xDD4B           @ FUN_0806dd4a(dev, ep): flush the FIFO (stock does, before every send)
    movt    r12, #0x0806
    blx     r12
    movw    r1, #0x0928            @ DIEPINT1: if the last transfer ended after the mask, forget its interrupt, or
    movt    r1, #0x5000            @ the handler would switch off this one's FIFO fill
    movs    r2, #1
    str     r2, [r1]
    mov     r0, r10
    movs    r1, #0x81
    add     r2, r4, #0x40
    mov     r3, r5
    movw    r12, #0xDBDF           @ FUN_0806dbde(dev, ep, buf, len): start an IN transfer
    movt    r12, #0x0806
    blx     r12
dr_unmask:
    msr     primask, r7
dr_out:
    pop     {r4, r5, r6, r7, r8, r9, r10, pc}

@ ---- tees: once for each port whose flag is set ----
    .thumb_func
keydup_veneer:                     @ r0 = type, r1 = code
    push    {r0, r1, r2, r3, r9, lr}
    bl      ready
    bne     kd_cont
    mov     r9, r1
    ldrd    r2, r3, [sp]
    bl      kd_one
    add     r9, r9, #0x10
    bl      kd_one
kd_cont:
    pop     {r0, r1, r2, r3, r9, lr}
    stmdb   sp!, {r4-r11, lr}      @ displaced
    GOTO    r3, 0x0802, 0xC7ED
kd_one:
    ldrb    r0, [r9, #1]
    lsls    r0, r0, #31
    bpl     kd_ret
    push    {r3, lr}
    movs    r0, #8
    bl      fopen
    EMITI   0xF0
    EMITI   0x7D
    EMITI   0x21
    mov     r0, r2
    bl      emit_bn
    mov     r0, r3
    bl      emit_bn
    EMITI   0xF7
    pop     {r3, pc}
kd_ret:
    bx      lr

    .thumb_func
sddup_veneer:                      @ r0 = fp, r1 = buf, r2 = len, r3 = &written
    push    {r0, r1, r2, r3, r4, r5, r9, lr}
    bl      ready
    bne     sd_cont
    mov     r9, r1
    ldrd    r4, r5, [sp, #4]       @ buf, len
    cmp     r5, #30                @ one MIDI A ring
    it      hi
    movhi   r5, #30
    bl      sd_one
    add     r9, r9, #0x10
    bl      sd_one
sd_cont:
    pop     {r0, r1, r2, r3, r4, r5, r9, lr}
    stmdb   sp!, {r4-r11, lr}      @ displaced
    GOTO    r12, 0x0806, 0xB5C5    @ r3 is f_write's fourth argument
sd_one:
    ldrb    r0, [r9, #1]
    lsls    r0, r0, #30
    bpl     kd_ret
    push    {r3, lr}
    lsls    r0, r5, #1
    adds    r0, r0, #4
    bl      fopen
    EMITI   0xF0
    EMITI   0x7D
    EMITI   0x41
    movs    r2, #0
sd_loop:
    cmp     r2, r5
    bhs     sd_tail
    ldrb    r0, [r4, r2]
    bl      emit_bn
    adds    r2, r2, #1
    b       sd_loop
sd_tail:
    EMITI   0xF7
    pop     {r3, pc}

@ ---- output: fopen(r0 = frame length), then emit every byte, the last one F7. r9 = port. Only r0 is lost ----
    .thumb_func
emit_bn:                           @ low byte of r0, high nibble first
    push    {r4, lr}
    mov     r4, r0
    ubfx    r0, r4, #4, #4
    bl      emit
    and     r0, r4, #0x0F
    bl      emit
    pop     {r4, pc}

    .thumb_func
fopen:                             @ USB: interrupts stay off until the F7, so frames never interleave
    push    {r1, r2, r3, lr}
    LDU     r1
    cmp     r9, r1
    bne     fo_ret
    mrs     r2, primask
    cpsid   i
    str     r2, [r1, #0x2C]
    adds    r0, r0, #2
    movs    r3, #3
    udiv    r0, r0, r3             @ events needed
    ldr     r2, [r1, #0x24]
    ldr     r3, [r1, #0x28]
    subs    r2, r2, r3
    and     r2, r2, #127           @ events queued
    adds    r2, r2, r0
    movs    r3, #0
    str     r3, [r1, #0x34]
    strb    r3, [r1, #0x30]
    cmp     r2, #127
    bls     fo_room
    ldrh    r2, [r1, #0x32]
    adds    r2, r2, #1
    strh    r2, [r1, #0x32]
    movs    r3, #1
fo_room:
    strb.w  r3, [r1, #0x31]
fo_ret:
    pop     {r1, r2, r3, pc}

    .thumb_func
emit:
    push    {r0, r1, r2, r3, r12, lr}
    LDU     r1
    cmp     r9, r1
    beq     em_usb
    movw    r3, #0x04FD            @ FUN_080704fc: MIDI A ring
    movt    r3, #0x0807
    blx     r3
    pop     {r0, r1, r2, r3, r12, pc}
em_usb:
    ldrb.w  r2, [r1, #0x30]
    add     r3, r1, r2
    strb.w  r0, [r3, #0x34]
    adds    r2, r2, #1
    cmp     r0, #0xF7
    beq     em_last
    cmp     r2, #3
    beq     em_full
    strb.w  r2, [r1, #0x30]
    pop     {r0, r1, r2, r3, r12, pc}
em_full:
    movs    r2, #0                 @ CIN 4: three bytes, more to come
em_last:                           @ CIN 5, 6, 7: ends with one, two, three bytes
    adds    r2, r2, #4
    ldrb.w  r3, [r1, #0x31]
    cmp     r3, #0
    bne     em_dropped
    ldr     r3, [r1, #0x34]
    orr     r2, r2, r3, lsl #8
    ldr     r3, [r1, #0x24]
    add     r12, r1, r3, lsl #2
    str     r2, [r12, #0x100]
    adds    r3, r3, #1
    and     r3, r3, #127
    str     r3, [r1, #0x24]
em_dropped:
    movs    r3, #0
    strb.w  r3, [r1, #0x30]
    str     r3, [r1, #0x34]
    cmp     r0, #0xF7
    bne     em_ret
    ldr     r3, [r1, #0x2C]
    msr     primask, r3
em_ret:
    pop     {r0, r1, r2, r3, r12, pc}

@ ---- what the unit shows as its version. '@' is the stock font's full stop ----
    .global info_text
    .global splash_text
    .balign 4
info_text:                         @ 0x08051AA4 points here: SETTINGS > INFO
    .asciz  "pyraos version: %d@%02d-m3"
    .balign 4
splash_text:                       @ 0x0802B894 points here: the start-up screen, whose box (0x0802B870) is made wider. Its buffer has 8 bytes: "4@03-m3" fills it
    .asciz  "%d@%02d-m3"
    .balign 4
```

## The patcher

Python 3, standard library only. It checks your 4.03 image by its whole-file SHA-256, writes the five splices and three data changes,
pads to the block base and appends the block, then checks the result's SHA-256 before writing. File offset =
address − `0x08010000`.

```python
#!/usr/bin/env python3
"""Make a PyraOS 4.03-M3 firmware image from your own stock Squarp PyraOS 4.03 `PyraOs.bin`.

    python3 pyraos-4.03-m3-patch.py PyraOs.bin PyraOs-4.03-M3.bin

PyraOS 4.03-M3 is stock PyraOS 4.03 plus a small SysEx monitor (PEEK/POKE/CALL/SET_FLAGS), over
USB and MIDI IN, and two passive tees (KEY_DUP, SD_DUP); see pyraos-4.03-m3.md for what it does and the source of the added
code. This script holds only the added code (our own, assembled Thumb-2), the five splice branches,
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
RESULT_SHA256 = "1561fb094ce0d97efa35532d9303e5a321c4966601343b7bd47c2e222f90e9c9"  # PyraOS 4.03-M3

# The assembled added code (1328 bytes), position-independent Thumb-2 from pyraos-4.03-m3.s. Its entry
# (the RX veneer) is at offset 0; the other four veneers follow. No Squarp code is in here.
BLOB = bytes.fromhex("""
    c0b201b503e0342e30332d4d330000f042f801f1100100f056f8bde80140f028
    40f28133c0f60703184700f00f0aaaf1040abaf1030f04d8baf1010f08d1f82f
    06d39ef800004ef6b57ac0f6060a50472de90f5000f01ff8384600f034f8baf1
    010f11d04ff20001c1f20001304600f02af8baf1020f07d04ff20001c1f20001
    9df8040000f01ff8bde80f504ef6f97ac0f6060a50474ff20001c1f2000144f6
    3252c5f259020b6a93420bd005b400203c23c8501b1ffcd581f8000381f81003
    05bc0a627047f8282bd28a78f02829d0002a26d0f72857d080286cd2012a24d0
    022a27d0102a34d0532a34d0cb78542a0cbf4ff00f0c4ff0070c63455bd25a1c
    ca700522b3fbf2f301eb83035a6840eac2125a604a8840f252739a4201d15322
    8a70704701228a7070477d2843d102228a707047102805d0502803d0522801d0
    542838d10022ca704a608a60ca6088707047487070478b68002be2d04a7b002a
    04d102010a7301224a7370475b1e8b6000224a730a7b00f00f0040ea02004b68
    5a1c4a60187070474a8840f250739a4214d040f654739a420dd191f80023002a
    09d101f540734a685a608a689a60ca68da6001221a7000228a7070472de9f042
    894600228a704e688d68102d88bf10256800001d00f03af9f02000f059f97d20
    00f056f9512000f053f90024ac4204d2305d00f020f9641cf8e7f72000f048f9
    bde8f0822de90f4200f013f808d1894600f01af809f1100900f016f800f040f8
    bde80f422de9f04f4af6d523c0f6010318474ff20001c1f2000144f63252c5f2
    59020b6a9342704710b509f540742278002a24d0d4f804c0a068e16800222270
    4cf0010ce04704460c2000f0eff8f02000f00ef97d2000f00bf9552000f008f9
    200e00f0d8f8200c00f0d5f8200a00f0d2f8204600f0cff8f72000f0f9f810bd
    2de9f0474ff20004c1f20004656aa66ab54253d0eff3108772b64bf6387ac1f2
    000a9af81211032901d0a56244e040f62011c5f200010968002906d594f83810
    491c84f83810642936d3002384f83830994604eb8601d1f8002104eb03010a64
    761c06f07f061b1d02f00f02042a1cbf9946b0463c2b01d0ae42ead1b9f1000f
    1cbf4b464646a6621d46504681214df64b5cc0f6060ce04740f62811c5f20001
    01220a605046812104f140022b464df6df3cc0f6060ce04787f31088bde8f087
    2de90f42fff765ff08d18946dde9002300f00df809f1100900f009f8bde80f42
    2de9f04f4cf2ed73c0f60203184799f80100c00716d508b5082000f057f8f020
    00f076f87d2000f073f8212000f070f8104600f040f8184600f03df8f72000f0
    67f808bd70472de93f42fff732ff0bd18946dde901451e2d88bf1e2500f00df8
    09f1100900f009f8bde83f422de9f04f4bf2c55cc0f6060c604799f801008007
    e0d508b56800001d00f020f8f02000f03ff87d2000f03cf8412000f039f80022
    aa4204d2a05c00f006f8521cf8e7f72000f02ef808bd10b50446c4f3031000f0
    27f804f00f0000f023f810bd0eb54ff20001c1f20001894519d1eff3108272b6
    ca62801c0323b0fbf3f04a6a8b6ad21a02f07f02121800234b6381f830307f2a
    03d94a8e521c4a86012381f831300ebd2de90f504ff20001c1f20001894506d0
    40f2fd43c0f607039847bde80f9091f8302001eb020383f83400521cf72806d0
    032a03d081f83020bde80f900022121d91f83130002b0bd14b6b42ea03224b6a
    01eb830cccf800215b1c03f07f034b62002381f830304b63f72802d1cb6a83f3
    1088bde80f9000bf707972616f732076657273696f6e3a20256440253032642d
    6d330000256440253032642d6d330000
""".replace("\n", "").replace(" ", ""))

# Five 4-byte splices, then three changes of data. At each splice the stock instruction(s) are replaced by `b.w` into a veneer, which
# runs the displaced instruction(s) and returns. (addr, expected stock bytes, the b.w bytes we write.)
SPLICES = [
    (0x0806EFB0, "9ef80000", "2cf03bb8"),   # USB receive callback, per event (displaces ldrb.w r0,[lr])
    (0x0807037C, "c0b2f028", "2af040be"),   # MIDI IN interrupt (displaces uxtb r0,r0 ; cmp r0,#0xf0)
    (0x0801AAD0, "2de9f04f", "80f098bb"),   # panel scan task: runs CALLs, sends USB replies (displaces the prologue)
    (0x0802C7E8, "2de9f04f", "6ef0babd"),   # panel-key dispatch (KEY_DUP tee; also the key-inject entry)
    (0x0806B5C0, "2de9f04f", "2ff001bf"),   # f_write (SD_DUP tee)
    (0x08051AA4, "10900808", "08b50908"),   # the INFO screen's version line: our format text
    (0x0802B894, "20900808", "24b50908"),   # the start-up screen's version: our format text
    (0x0802B870, "1822", "2422"),   # the box behind it, 12 pixels wider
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
    assert len(BLOB) == 1328 and len(img) == PAD_TO - 0x730      # stock ends at 0x0809A8D0
    for addr, exp, new in SPLICES:
        off = addr - BASE
        n = len(new) // 2
        if img[off:off + n].hex() != exp:
            print(f"refused: unexpected bytes at {addr:#010x}; nothing written")
            return 1
        img[off:off + n] = bytes.fromhex(new)
    img += b"\xff" * (PAD_TO - len(img))
    img += BLOB
    if hashlib.sha256(img).hexdigest() != RESULT_SHA256:
        print("internal error: the result is not the expected PyraOS 4.03-M3 image; nothing written")
        return 3
    open(out, "wb").write(img)
    print(f"{out}: PyraOS 4.03-M3, {len(img)} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
```
