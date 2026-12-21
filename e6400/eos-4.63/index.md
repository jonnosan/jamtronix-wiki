# EOS 4.63: a patched Classic EOS with a SysEx monitor

**EOS 4.63** is our patch of E-mu's last Classic OS, EOS 4.62, for the E6400 and its Classic siblings (see the
[README](README.md)). It is not an E-mu release. It adds four things and changes nothing else:

- a **SysEx monitor**: peek, poke and call any address over MIDI (`F0 18 21 dd 55 60 …`);
- an **extension command range** `55 61`–`55 6F`, handed to a routine you upload;
- **four hooks** (MIDI clock, Song Position Pointer, and two SysEx commands that reach empty functions in 4.62),
  each off until you point it at a routine you upload;
- **32 KB of RAM** set aside at a fixed address for uploaded routines.

The point is to explore and extend a running unit from a computer, without a new OS build for every experiment.
This page describes the additions, lists the source of the added code, and gives a Python script that turns your own
copy of the 4.62 OS floppy image into a 4.63 installer floppy. No E-mu code is published here: the script holds only
our bytes, the addresses they go to, and SHA-256 hashes.

The approach of distributing a patch for owners to apply to their own image follows
[rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta), an unofficial EOS 4.71 for the Ultra models
(a different CPU, not compatible with this one).

## Status

| ID | Item | Result | Tag |
|---|---|---|---|
| T1 | Installed from floppy by the boot ROM's own update path | the unit showed "Software found on floppy: EOS v4.63", erased and programmed the flash, started with "Software: EOS v4.63" on the splash, then "Saving System" once (see T9) | measured 17 Dec 2026 |
| T2 | Installed exactly as built | the flash written back to a floppy with the stock **CpySys** soft key is byte-identical to the installer image over the whole OS span | measured 17 Dec 2026 |
| T3 | Identity | Device Inquiry answers version `4.63`; the About screen shows `SW version: EOS v4.63` | measured 17 Dec 2026 |
| T4 | Monitor | ping, peek, poke and call answer as specified; a routine uploaded into the reserved RAM by poke ran by call and returned its d0. The whole boot ROM (0x0–0xFFFF) was read by peek at about 1.35 KB/s | measured 17 Dec 2026 |
| T5 | Hooks | each of the five gates (`55 61`, clock ×96, SPP `F2 05 02`, `00 6D`, `02 03 01`) ran an uploaded counting routine exactly once per message with the expected arguments, under real interrupts, and stopped when cleared. 952 MIDI clocks went through the clock hook during 186 pokes and peeks with none lost | measured 17 Dec 2026 |
| T6 | Stock behaviour | loading a whole bank over MIDI with E-mu's documented SysEx (sample dumps, presets), the remote front panel and the sequencer all behaved as on 4.62 | measured 17 Dec 2026 |
| T7 | Off line | the image was run in a 68020 emulator before it was flashed: the boot ROM's own checks accept it (and refuse it with one bit flipped); it boots like stock up to the setup save; the monitor and hooks answered 2,000 random and malformed messages without a fault or a write outside the poke area; stock 4.62 answers none of these messages | code (emulated) |
| T8 | Going back to 4.62 | booting the stock 4.62 OS floppy reflashes the OS in the same way (the boot block is never rewritten: [boot-and-firmware.md](boot-and-firmware.md#firmware-update) U4). On a unit whose 4.63 had been half erased by an update from a bad disk ([U10](boot-and-firmware.md#firmware-update)), a 4.62 disk made with CpySys put stock 4.62 back, and the 4.63 installer then put 4.63 back. Not done over a working 4.63, where the boot block does the same thing | code; measured 17 Dec 2026 (after the failed update) |
| T9 | First boot | the saved preset/sequence memory split no longer adds up (the reservation takes 32 KB), so EOS saves its default split, **310 + 64 KB**, to the setup EEPROM. Master → Memory then shows **Preset 309k** (341k on 4.62). A split set by hand is lost; set it again under Master → Setup → Memory. The same happens once on going back to 4.62 | measured 17 Dec 2026 (309k); code (0x108592, 0x106302) |
| T10 | Units | one E6400 Classic with 1 MB of CPU RAM. Units with 3 or 4 MB put the heap in expansion RAM, so the reservation in C7 has no effect there and the reserved block is not guaranteed free | measured 11 Dec 2026 (1 MB); inferred (3/4 MB) |

**Flash at your own risk**, and keep your stock 4.62 floppy: it is your way back (T8). Nothing in 4.63 writes the
flash, and the monitor refuses to poke below 0x200000 (flash and boot ROM), but a routine you upload and call can do
anything the CPU can.

## Installing

1. Get your copy of E-mu's 4.62 Classic update: the OS floppy image `eos462update.img` (1,474,560 bytes, SHA-256 in
   [sources.md](sources.md) R2). A floppy made with **CpySys** on a unit running 4.62 should also work, since only
   the OS span is checked [inferred].
2. Save the [script below](#the-patcher) as `eos463patch.py` and run `python3 eos463patch.py eos462update.img eos463.img`.
   It refuses any other input and checks its own output.
3. Write `eos463.img` raw to a 1.44 MB floppy (`dd` or any raw-image writer) and read it back to compare: a disk with
   a bad sector can write without an error.
4. Power on with the floppy in the drive and accept the flash update with ENTER, as for any OS update. On the first
   boot the unit shows "Saving System" once (T9).
5. Check: Device Inquiry (`F0 7E 7F 06 01 F7`) answers `4.63`, and a monitor ping answers (M1).

## Checking which OS is running

EOS has no version constant of its own: everything reads the name in the flash header at 0x10004, which 4.63
changes from `EOS v4.62` to `EOS v4.63` [code].

| ID | Where | Stock 4.62 | 4.63 | Tag |
|---|---|---|---|---|
| V1 | About screen (0x6890E) | `SW version: EOS v4.62` | `SW version: EOS v4.63` | code; measured 17 Dec 2026 |
| V2 | power-on splash (0x4BAE8) | `Software: EOS v4.62` | `Software: EOS v4.63` | code; measured 17 Dec 2026 |
| V3 | Device Inquiry reply (0x111DD2): `F0 7E dd 06 02 18 01 04 06 05 v v v v F7` | `4.62` | `4.63` | code; measured 17 Dec 2026 |
| V4 | SCSI-target INQUIRY revision (0x9E28A) | `4.62` | `4.63` | code |
| V5 | monitor ping `F0 18 21 dd 55 60 00 F7` | no reply | `55 60 40 01 …` | code; measured 17 Dec 2026 |

The Device Inquiry reads the four characters after the `v` (0x10008), so a later build must keep the form
`EOS v` + four characters [code].

## The monitor

`F0 18 21 dd 55 60 op … F7`, on E-mu's editor command `55` (registered at 0xEC6F0 in 4.62, now pointing at the
monitor; every other `55` command goes to the stock handler 0xED7E4 unchanged). `dd` is the unit's device ID or
`7F`; replies always carry the unit's own ID. Numbers are 7-bit bytes, **least significant first**: an address is
five bytes (a0…a4), a count two (n0 n1). Data bytes travel as two 7-bit bytes each, **high nibble first** [code].

| ID | Send | Reply | Tag |
|---|---|---|---|
| M1 | `55 60 00` ping | `55 60 40 01 g0…g4`: monitor version 1, the gate table's address (0xFFC3E0) | code; measured 17 Dec 2026 |
| M2 | `55 60 01 a0…a4 n0 n1`: peek n ≤ 120 bytes at a | `55 60 41 a0…a4 n0 n1` then n nibble pairs | code; measured 17 Dec 2026 |
| M3 | `55 60 02 a0…a4 n0 n1` + n nibble pairs: poke n ≤ 249 bytes at a (a ≥ 0x200000) | `55 60 42 a0…a4 n0 n1 s`, s = the 7-bit sum of the bytes read back | code; measured 17 Dec 2026 |
| M4 | `55 60 03 a0…a4 [args…]`: call a as `int f(u8 *msg, int len)` | `55 60 43 r0…r4`, r = the routine's d0 | code; measured 17 Dec 2026 |
| M5 | anything malformed or refused (short, peek over 120, poke below 0x200000, a block running past 0xFFFFFF, an unknown op below 0x40) | `55 60 7F op` | code |
| M6 | ops 0x40–0x7F | nothing | code |
| M7 | `55 61` … `55 6F` | passed to the routine in gate G1 as `f(msg, len)` if one is set; otherwise to the stock handler, which ignores them | code; measured 17 Dec 2026 |

- **Replies are not requests.** A reply's op is the request's op | 0x40, and ops from 0x40 up are ignored, so a reply
  looped back into MIDI IN (an echoing host or interface route) dies at once [code].
- **Addresses are cut to 24 bits** before use (the board may not decode A24–A31), so the poke floor can't be passed
  by a high alias [code].
- **`msg` and `len`** (M4, M7): `msg` points at the `55` byte of the received message; `len` counts from there up to
  **and including** the F7 [code: the byte parser stores the F7 before passing the message on, 0x110FDA].
- **Size:** EOS drops a SysEx message longer than 509 bytes from the `55` byte (0x110EF4) without a reply, which caps
  a poke at 249 bytes [code; emulated].
- **Interrupts:** poke writes with the interrupt mask at 7, so a hook never sees a half-written gate; a 249-byte poke
  keeps interrupts off for roughly 10,000 CPU cycles. Avoid large pokes while sampling (not tested) [code; inferred].
- **Instruction cache:** poke clears the 68020's instruction cache after writing (before interrupts come back), and
  call clears it before the jump, with the stock routine 0x12E440, so re-uploaded code never runs stale [code].
- **Peek reads anything.** Reading I/O can have side effects (the SCC at 0x4C0000, the K-chip at 0x500000, the floppy
  FIFO), and an unmapped address causes a bus error, which EOS's handler (0x10307C) ends by halting until a power
  cycle. Peek I/O knowingly [code].
- **While the sequencer plays**, about a quarter of SysEx replies are lost, from the stock editor commands as much
  as from the monitor (22 of 30 monitor pings, 23 of 30 stock parameter requests answered; 30 of 30 each when
  stopped). Talk to the unit while it is stopped, or retry [measured 17 Dec 2026].

A minimal host side, as bytes:

```python
def v7(value, n):                       # n 7-bit bytes, least significant first
    return [(value >> (7 * i)) & 0x7F for i in range(n)]

def nibbles(data):                      # each byte as two 7-bit bytes, high nibble first
    return [x for b in data for x in (b >> 4, b & 0x0F)]

def mon(dev, op, *body):
    return bytes([0xF0, 0x18, 0x21, dev, 0x55, 0x60, op, *body, 0xF7])

ping = mon(0, 0)
peek = mon(0, 1, *v7(0xFFC3E0, 5), *v7(32, 2))          # the gate table
poke = mon(0, 2, *v7(0xF7B510, 5), *v7(2, 2), *nibbles(b"\x4e\x75"))   # rts
call = mon(0, 3, *v7(0xF7B510, 5))
```

## Hooks and the gate table

The gate table is 8 longs at RAM **0xFFC3E0**. It costs no RAM: it sits in the OS vector table's unused slots
248–255, which the boot ROM copies from flash to RAM 0xFFC000 at every power-on, so it comes up zeroed (apart from
G7) each boot, with no installer [code]. A zero gate means stock behaviour. To use one, upload a routine and poke
its address into the gate (one 4-byte poke, written with interrupts masked).

| ID | Offset | Called when | C arguments | Tag |
|---|---|---|---|---|
| G1 | +0x00 | `55 61` … `55 6F` (M7) | `(u8 *msg, int len)` | code; measured 17 Dec 2026 |
| G2 | +0x04 | every MIDI clock (F8), at hook site 0x111B4E (called from 0x1110C8). Also fires for the sequencer's own internal clock parser | none | code; measured 17 Dec 2026 |
| G3 | +0x08 | Song Position Pointer, site 0x111B14 (called from 0x110F52) | `(lsb, msb)`: two arguments | code; measured 17 Dec 2026 |
| G4 | +0x0C | `F0 18 21 dd 00 kk F7` / `01 kk F7`, site 0x10FCA4 (an empty function in 4.62; [midi-undocumented.md](midi-undocumented.md) H1) | `(0xC3 or 0xC0, kk)`; with 0xC3 only kk's low byte is valid | code; measured 17 Dec 2026 |
| G5 | +0x10 | `F0 18 21 dd 02 lo hi F7`, site 0x10A16E (empty in 4.62; H2) | `(the 14-bit value)` | code; measured 17 Dec 2026 |
| G6 | +0x14 | spare: a long for your own use | — | code |
| G7 | +0x18, +0x1C | the reserved block's base (0xF7B510) and size (0x8000), set in the image so a host can find it by peeking | — | code; measured 17 Dec 2026 |

**How a hook calls you.** Each patched site jumps to a stub that loads its gate; if it is zero the stub returns as
the empty stock function did, otherwise it jumps to the routine (a tail call). So the routine runs with the hook's
own caller and C arguments on the stack, as an ordinary C function: arguments are longs at 4(sp), 8(sp); it may use
d0, d1, a0 and a1 freely, must keep d2–d7 and a2–a6, and ends with `rts`. The return value is ignored, except that
M4 and M7 report it [code].

**Hooks run inside an interrupt.** The MIDI byte parser runs in the event scheduler, which the timer interrupt calls
from its tail with the mask lowered (0x12E4AA), so G2–G5 can preempt the monitor and the main loop. Keep hook
routines short and never wait in them. G1 and the monitor run at main-loop level (the SysEx queue's dispatcher
0x10FD02, called from the main loop) [code].

## Reserved RAM

**32 KB at 0xF7B510–0xF8350F**, the same address every boot, for uploaded routines. On a 1 MB unit EOS starts its
preset heap at the end of its static data, 0xF7B510, taken from an initialised variable (0xF06664, image address
0x13E264); 4.63 raises that value by 32 KB, so no allocator ever touches the block. The cost is 32 KB less preset
memory (T9). The block is not cleared at boot [code; measured 17 Dec 2026 (base and size read back, code poked there ran)].

## What changes against 4.62

| ID | Where | Change | Tag |
|---|---|---|---|
| C1 | 0xEC6F2 | the operand of the `55` registration: the stock handler 0xED7E4 → the monitor 0x10600 | code |
| C2 | 0x10600–0x107DF | the monitor and the gate stubs (478 bytes of new code, 2 spare). In 4.62 these are vector slots 128–255, all 0xFF and never used: no device on the board supplies those vectors | code |
| C3 | 0x107E0–0x107FF | the gate table (zeros, apart from G7) | code |
| C4 | 0x111B4E, 0x111B14, 0x10FCA4, 0x10A16E | the first 6 bytes of each empty stock function (`link a6,#0` / `unlk a6`) become `jmp` to its gate stub; the function's `rts` stays | code |
| C5 | header 0x10004 | the name `EOS v4.62` → `EOS v4.63` (outside the checksummed span) | code |
| C6 | header 0x10020 | the checksum, recomputed (the boot ROM checks it at every boot) | code |
| C7 | 0x13E264 | the initialised heap base 0xF7B510 → 0xF83510 (the reserved RAM) | code |

Nothing else differs; the patcher checks the whole result against a hash.

## Source of the added code

GNU assembler syntax for the 68020 (`|` starts a comment). Assembled with `m68k-elf-as` and linked at 0x10600
(`m68k-elf-ld -Ttext 0x10600`), it gives exactly the first 478 bytes of the patcher's `REGION`. The stock routines
it calls: 0xED7E4 (the stock `55` handler), 0x11249E (send SysEx: F0, then the buffer, which ends with F7), 0x12E440
(clear the instruction cache); 0xF065BD holds the unit's device ID [code].

```asm
	.cpu 68020
	.text
        .equ    STOCK55,    0xed7e4
        .equ    SYSEX_SEND, 0x11249e
        .equ    DEVID,      0xf065bd
        .equ    ICLEAR,     0x12e440
        .equ    GATES,      0xffc3e0
        .equ    MAXPEEK,    120
        .equ    POKEFLOOR,  0x200000

| ---- mon55(u8 *msg, int len): the new 55 handler -------------------------------------------------------------
        .globl  mon55
mon55:
        movea.l 4(%sp), %a0             | msg; msg[0] = 0x55, msg[1] = command
        move.b  1(%a0), %d0
        cmpi.b  #0x60, %d0
        beq.s   monitor
        bcs.s   stock                   | below 0x60
        cmpi.b  #0x6f, %d0
        bhi.s   stock
        move.l  (GATES).l, %d0          | 0x61..0x6F: the RAM extension handler, if set
        beq.s   stock
        movea.l %d0, %a0
        jmp     (%a0)                   | tail call: it sees (msg, len) as we did
stock:  jmp     (STOCK55).l             | tail call into the stock handler

monitor:
        link    %a6, #-256
        movem.l %d2-%d3/%a2-%a3, -(%sp)
        movea.l 8(%a6), %a2             | a2 = msg (from the 55 byte)
        move.l  12(%a6), %d3            | d3 = len, counting the F7 (the byte parser stores it first, 0x110FDA)
        lea     -256(%a6), %a3          | a3 = reply write pointer
        move.w  #0x1821, (%a3)+
        move.b  (DEVID).l, (%a3)+
        move.w  #0x5560, (%a3)+         | at an odd address: fine on a 68020
        move.b  2(%a2), %d0             | op
        cmpi.b  #0x40, %d0              | ops 40..7F are replies (ours, or ours echoed back by a MIDI loop):
        bcc     done                    | never act on them and never answer, so a loop dies at once
        cmpi.w  #4, %d3                 | 55 60 op F7
        blt     err
        move.b  %d0, (%a3)
        ori.b   #0x40, (%a3)+           | the reply's op = op | 0x40
        tst.b   %d0
        beq.s   ping
        cmpi.w  #9, %d3                 | 55 60 op a0..a4 F7
        blt     err
        lea     8(%a2), %a1
        moveq   #5, %d1
        bsr     getv
        lsl.l   #8, %d0                 | 24-bit addresses: A24..A31 may not be decoded, so 0x01010600 could be
        lsr.l   #8, %d0                 | flash; masking keeps the poke floor honest
        movea.l %d0, %a0
        move.b  2(%a2), %d0
        subq.b  #3, %d0
        beq.s   call
        cmpi.w  #11, %d3                | peek/poke: 55 60 op a0..a4 n0 n1 ... F7
        blt     err
        lea     10(%a2), %a1
        moveq   #2, %d1
        bsr     getv                    | d0 = n
        lea     -1(%a0,%d0.l), %a1      | the block's last byte must be in the 24-bit space: a + n <= 0x1000000
        cmpa.l  #0x1000000, %a1         | (n = 0 at a = 0 is refused too: harmless)
        bcc     err
        move.b  2(%a2), %d1
        subq.b  #1, %d1
        beq.s   peek
        subq.b  #1, %d1
        beq.s   poke
        bra     err

| -- peek
peek:   moveq   #MAXPEEK, %d1
        cmp.l   %d1, %d0
        bhi     err
        bsr     echo7
        move.l  %d0, %d2
        bra.s   2f
1:      move.b  (%a0)+, %d0
        move.b  %d0, %d1
        lsr.b   #4, %d1
        move.b  %d1, (%a3)+
        andi.b  #0x0f, %d0
        move.b  %d0, (%a3)+
2:      dbf     %d2, 1b
        bra     send

| -- ping
ping:   move.b  #1, (%a3)+
        move.l  #GATES, %d0
        moveq   #5, %d1
        bsr     putv
        bra     send

| -- call: int f(u8 *msg, int len)
call:   jsr     (ICLEAR).l              | code may have been written since it was last run (clobbers d0 only)
        move.l  %d3, -(%sp)
        move.l  %a2, -(%sp)
        jsr     (%a0)
        addq.l  #8, %sp
        moveq   #5, %d1
        bsr     putv
        bra     send

| -- poke
poke:   cmpa.l  #POKEFLOOR, %a0
        bcs     err
        move.l  %d0, %d1
        add.l   %d1, %d1
        addi.l  #11, %d1                | 55 60 02 a0..a4 n0 n1, 2n nibbles, F7
        cmp.l   %d3, %d1
        bgt     err
        bsr     echo7
        move.l  %d0, %d2                | n
        lea     10(%a2), %a1            | data
        movea.l %a0, %a2                | a2 = start (msg no longer needed)
        move.w  %sr, -(%sp)             | interrupts off while writing: the hooks run from the timer interrupt's
        ori.w   #0x0700, %sr            | tail (0x12E4AA), so a gate pointer must never be seen half-written
        bra.s   2f
1:      move.b  (%a1)+, %d0
        lsl.b   #4, %d0
        move.b  (%a1)+, %d1
        andi.b  #0x0f, %d1
        or.b    %d1, %d0
        move.b  %d0, (%a0)+
2:      dbf     %d2, 1b
        jsr     (ICLEAR).l              | what was poked may be code (clobbers d0 only); before interrupts come
        move.w  (%sp)+, %sr             | back, so a hook can't run stale cached lines of code just rewritten
        moveq   #0, %d0                 | read back and sum
        bra.s   4f
3:      add.b   (%a2)+, %d0
4:      cmpa.l  %a0, %a2
        bne.s   3b
        andi.b  #0x7f, %d0
        move.b  %d0, (%a3)+
        bra.s   send

err:    lea     -256+5(%a6), %a3        | 18 21 dd 55 60 | 7F op   (op < 0x40 here, so a 7-bit byte)
        move.b  #0x7f, (%a3)+
        move.b  2(%a2), (%a3)+

send:   move.b  #0xf7, (%a3)+
        move.l  %a3, %d0
        lea     -256(%a6), %a0
        sub.l   %a0, %d0
        move.l  %d0, -(%sp)
        move.l  %a0, -(%sp)
        jsr     (SYSEX_SEND).l
        addq.l  #8, %sp
done:   movem.l (%sp)+, %d2-%d3/%a2-%a3
        unlk    %a6
        rts

| getv: d0 = the d1 7-bit bytes ending just before a1, LSB first (a1 = one past the most significant byte)
getv:   moveq   #0, %d0
1:      lsl.l   #7, %d0
        or.b    -(%a1), %d0
        subq.w  #1, %d1
        bne.s   1b
        rts

| putv: write d0 as d1 7-bit bytes, LSB first, to (a3)+ (clobbers d0, d1)
putv:
1:      move.b  %d0, (%a3)
        andi.b  #0x7f, (%a3)+
        lsr.l   #7, %d0
        subq.w  #1, %d1
        bne.s   1b
        rts

| echo7: copy msg[3..9] (a0..a4 n0 n1) to the reply (keeps d0, a0)
echo7:  moveq   #6, %d1
        lea     3(%a2), %a1
1:      move.b  (%a1)+, (%a3)+
        dbf     %d1, 1b
        rts

        .globl  gate_clock
gate_clock:                           | every MIDI clock (F8)
        move.l  (GATES+0x4).l, %d0
        bra.s   gate_tail

        .globl  gate_spp
gate_spp:                           | Song Position Pointer, with its value
        move.l  (GATES+0x8).l, %d0
        bra.s   gate_tail

        .globl  gate_panel
gate_panel:                           | SysEx F0 18 21 dd 00|01 kk: called with 0xC3|0xC0 and kk
        move.l  (GATES+0xc).l, %d0
        bra.s   gate_tail

        .globl  gate_wheel
gate_wheel:                           | SysEx F0 18 21 dd 02 lo hi: called with the 14-bit value
        move.l  (GATES+0x10).l, %d0

gate_tail:                              | the flags are still those of the move.l
        beq.s   1f
        movea.l %d0, %a0
        jmp     (%a0)                   | tail call: the hook's caller and C args are on the stack as they were
1:      rts

        .globl  code_end
code_end:
```

## The patcher

Python 3, standard library only. It checks your 4.62 image by the SHA-256 of its first 0x130000 bytes (the header
and OS: what the boot ROM copies into flash), writes the bytes above, recomputes the boot checksum (the 32-bit sum of
the big-endian longs from file offset 0x400 over the header's sector count × 512 bytes, stored at offset 0x20) and
checks the result's hash before writing. File offset = CPU address − 0x10000.

```python
#!/usr/bin/env python3
"""Make an EOS 4.63 installer floppy image from your own stock EOS 4.62 (Classic) OS floppy image.

    python3 eos463patch.py eos462update.img eos463.img

EOS 4.63 is EOS 4.62 for the Classic E-mu EIV family plus a small SysEx monitor (peek, poke, call) and four RAM
hooks; see eos-4.63.md for what it does and the source of the added code. This script holds only those added bytes,
the addresses they go to, and SHA-256 hashes; it needs your copy of E-mu's 4.62 OS floppy image. It refuses anything
that isn't byte-for-byte stock 4.62 over the part the boot ROM programs into flash, and checks its own result.
Write the output to a floppy raw (dd, or any raw-image writer) and boot the sampler from it as for any OS update.
Python 3, standard library only.
"""
import hashlib
import sys

SPAN = 0x130000                  # header + OS: the bytes the boot ROM copies into flash (file offset = address - 0x10000)
STOCK_SHA256 = "6f74aa4250d2ff8303acd1fc7ae693d29e83b5474b7e8f50ce7033367b180a3c"   # stock 4.62, first SPAN bytes
RESULT_SHA256 = "3b5202df8993479a67379e4850f2c754130e7aa10947fb0eedea8643c31ac821"  # 4.63, first SPAN bytes

# 0x10600-0x107FF: OS vector slots 128-255, unused (all 0xFF) in 4.62. The assembled monitor and gate stubs
# (478 bytes, from eos463.s assembled at 0x10600), 2 spare bytes, then the gate table: 8 longs, zero except
# +0x18 = 0x00F7B510 and +0x1C = 0x00008000 (the reserved RAM block's base and size).
REGION = bytes.fromhex("""
    206f0004102800010c000060671a65120c00006f620c203900ffc3e067042040
    4ed04ef9000ed7e44e56ff0048e73030246e0008262e000c47eeff0036fc1821
    16f900f065bd36fc5560102a00020c000040640001340c4300046d0001081680
    001b00404a0067760c4300096d0000f643ea0008720561000118e188e0882040
    102a00025700676a0c43000b6d0000d643ea000a7202610000f843f008ffb3fc
    01000000640000be122a00025301670853016756600000ae7278b081620000a6
    610000e82400600e10181200e80916c10200000f16c051cafff06000009416fc
    0001203c00ffc3e07205610000b0600000804eb90012e4402f032f0a4e90508f
    72056100009860000068b1fc00200000650000522200d28106810000000bb283
    6e00004261000084240043ea000a244840e7007c0700600e1019e90812190201
    000f800110c051cafff04eb90012e44046df70006002d01ab5c866fa0200007f
    16c0600c47eeff0516fc007f16ea000216fc00f7200b41eeff0090882f002f08
    4eb90011249e508f4cdf0c0c4e5e4e757000ef888021534166f84e751680021b
    007fee88534166f44e75720643ea000316d951c9fffc4e75203900ffc3e46016
    203900ffc3e8600e203900ffc3ec6006203900ffc3f0670420404ed04e750000
    00000000000000000000000000000000000000000000000000f7b51000008000
""".replace("\n", "").replace(" ", ""))


def jmp(target: int) -> bytes:              # 68k `jmp target.l`
    return bytes.fromhex("4ef9") + target.to_bytes(4, "big")


PATCHES = [
    (0x010004, b"EOS v4.63"),                    # the header name: what About and Device Inquiry report
    (0x0EC6F2, (0x010600).to_bytes(4, "big")),   # the 55 handler's registration now points at the monitor
    (0x010600, REGION),
    (0x111B4E, jmp(0x0107B8)),                   # hook: MIDI clock F8            -> gate +0x04
    (0x111B14, jmp(0x0107C0)),                   # hook: Song Position Pointer    -> gate +0x08
    (0x10FCA4, jmp(0x0107C8)),                   # hook: SysEx 18 21 dd 00/01 kk  -> gate +0x0C
    (0x10A16E, jmp(0x0107D0)),                   # hook: SysEx 18 21 dd 02 lo hi  -> gate +0x10
    (0x13E264, (0xF83510).to_bytes(4, "big")),   # initial heap base +32 KB: reserves 0xF7B510-0xF8350F
]


def checksum(img: bytearray) -> int:
    sectors = int.from_bytes(img[0x1C:0x20], "big")
    body = img[0x400:0x400 + sectors * 512]
    return sum(int.from_bytes(body[i:i + 4], "big") for i in range(0, len(body), 4)) & 0xFFFFFFFF


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__)
        return 2
    src, out = argv
    img = bytearray(open(src, "rb").read())
    if len(img) < SPAN or hashlib.sha256(img[:SPAN]).hexdigest() != STOCK_SHA256:
        print(f"refused: {src} is not a stock EOS 4.62 Classic OS floppy image (SHA-256 of its first "
              f"{SPAN:#x} bytes differs); nothing written")
        return 1
    assert len(REGION) == 0x200
    for addr, new in PATCHES:
        img[addr - 0x10000:addr - 0x10000 + len(new)] = new
    img[0x20:0x24] = checksum(img).to_bytes(4, "big")          # the boot ROM checks this sum
    if hashlib.sha256(img[:SPAN]).hexdigest() != RESULT_SHA256:
        print("internal error: the result is not the expected 4.63 image; nothing written")
        return 3
    open(out, "wb").write(img)
    print(f"{out}: EOS 4.63 installer, checksum {int.from_bytes(img[0x20:0x24], 'big'):#010x}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
```

The output's whole-file SHA-256, from E-mu's `eos462update.img`, is
`425fafa36acaf3e8cf4a72594ea1cbab722c0d715bdad2803b23aa6a5d2080dc`.
