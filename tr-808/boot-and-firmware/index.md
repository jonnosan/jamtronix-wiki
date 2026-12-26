# Roland TR-808: boot and firmware

"inferred (emulator run)" is explained in the [README](https://wiki.jamtronix.com/tr-808/index.md); SN page references are to the service notes
([sources.md](https://wiki.jamtronix.com/tr-808/sources/index.md)).

## Firmware images

The program is a **mask ROM inside the CPU** (NEC uPD650C, mask code 085): 2,048 bytes of uCOM-43 code, with no
external program memory and no way to change it short of replacing the chip (documented SN p.3, p.16; NEC data
book).

| ID | Item | Detail | Tag |
|---|---|---|---|
| V1 | Mask code | uPD650C-**085** in every document read; none of the production changes listed in the service notes touches the CPU or its program | documented (SN p.3, p.15, p.16) |
| V2 | Image | 2,048 bytes. MAME's ROM set lists it as `d650c-085.ic4` (CRC32 `06f0c405`, SHA-1 `eddac7af6396c3f220914d9cad2c9e398872b034`), in [MAME's TR-808 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr808.cpp) since 0.238 (2021). The copy read here matches those hashes; its SHA-256 is in [sources.md](https://wiki.jamtronix.com/tr-808/sources/index.md) | code ([MAME's TR-808 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr808.cpp)); hashes computed |
| V3 | Siblings | TR-606 = uPD650C-128 (read here for comparison), TB-303 = uPD650C-133 (its image is compared in [the family comparison](https://wiki.jamtronix.com/topics/compare-upd650c-tr808-tr606-tb303/index.md)) | reported ([notebook.zoeblade.com, uPD650](https://notebook.zoeblade.com/UPD650.html)); the 606 image code |
| V4 | Did the mask program ever change? | unknown: only one dump is known, and no document names a second mask code | — |

The image has no header, checksum or version string; it is the uCOM-43 program from address `0x000`. Beyond the
2,000 bytes NEC rates the part for sits an unreached 49-byte tail (`0x7CF`–`0x7FF`) shared with the TR-606, see
[midi-undocumented.md](https://wiki.jamtronix.com/tr-808/midi-undocumented/index.md) K1–K4. Padding (NOP / `00`) fills many short gaps (`0x134`–`0x13E`,
`0x2F3`–`0x2F6`, `0x26F`–`0x27F`, `0x5FB`–`0x5FF` and more) (code).

## Boot sequence

### Reset

From `0x000` to `0x0B6`–`0x0F2`, read twice independently (code):

| ID | Step | Detail | Tag |
|---|---|---|---|
| R1 | Write line | /WE (PI0) high | code |
| R2 | Clear | internal RAM `$00`–`$1F` and the flags cleared | code |
| R3 | Defaults | INTRO/FILL IN selection = rhythm 13 (`$15` = 12); interrupt slot = 3; PH = 1111 (status gate open) | code |
| R4 | **Factory-loader test** | PB0 read at `0x0CF`; if high, the factory RAM loader runs and the sequencer never starts ([midi-undocumented.md](https://wiki.jamtronix.com/tr-808/midi-undocumented/index.md) L1–L8) | code; inferred (emulator run) |
| R5 | Parameter copy | the 48 per-rhythm parameter nibbles of RAM chip 3 (step counts and pre-scale) are copied into internal RAM `$20`–`$4F` (sub_72F, called only from here) | code |
| R6 | Start | interrupts enabled (`0x0EE`); a wait of about 10.6 ms | code |
| R7 | No RAM test | none at reset (see below) | code |

After R5 every write updates both copies, so a battery-RAM change made behind the CPU's back is not seen until the
next reset (inferred (emulator run)).

### Power-on keys and hidden modes

**None reachable from the panel.** Before the main loop the program reads only PB0, with no panel column driven,
so no key held at power-on is seen; the only key combinations decoded anywhere are the documented CLEAR uses and
TAP. There is no RAM test and no diagnostic LED pattern (code, `0x0B6`–`0x0F2`; inferred (emulator run, code
coverage)). The service notes' own procedure is analogue only: CPU clock at TP1 (2 µs), interrupt at TP2
(1.9 ms), tempo at TP3 (8.33 ms at maximum), noise at TP4 (130 mV rms), the hand-clap offset, the cowbell
frequencies, then a voice table and a troubleshooting order (supplies, switch scan, RAM, trigger pulse, CPU last)
(documented SN p.14).

The two hidden paths are not user-reachable: the factory RAM loader (a fixture on PB0 at reset) and the unreached
tail (no entry at all). Both are in [midi-undocumented.md](https://wiki.jamtronix.com/tr-808/midi-undocumented/index.md).

### Compared with the TR-606

Roland's TR-606 program (uPD650C-128) was read for comparison (code, not run). It shares the slot-dispatched
interrupt, the RAM strobe conventions, the same bit-test table (in reverse order), the same PB0 factory loader
(`0x0F7` → `0x7C0`, though it steps PF, PD, PE where the 808 steps PF, PE, PD) and the identical tail. It differs in that the 606's interrupt
detects the clock and TAP edges itself and **raises its trigger inside the interrupt** (`0x03F`–`0x051`), tying
its triggers to the 1.9 ms grid; the 808 does both in the main loop.

## Firmware update

**None.** The program is a mask ROM in the CPU: there is no loader for code, no update path and no recovery mode
(documented; code). The only loader in the image fills the pattern RAM, not the program.

Changing the program means replacing the CPU. Boards that drop into the uPD650C socket, for comparison only (none
examined here):

| ID | Product | Approach | Tag |
|---|---|---|---|
| U1 | [bjornlustic/SuperOS-808](https://github.com/bjornlustic/SuperOS-808) | an AT90USB1286 board with new firmware; a "combined" build emulates the owner's own -085 program; ships no Roland image | reported ([bjornlustic/SuperOS-808](https://github.com/bjornlustic/SuperOS-808)) |
| U2 | [Tubbutec TR-8oh8](https://tubbutec.de/tr-8oh8/) | a replacement CPU with MIDI and extra sounds | reported ([Tubbutec](https://tubbutec.de/tr-8oh8/)) |
| U3 | [sunflowr/recpu](https://github.com/sunflowr/recpu) (RE-CPU) | a D650C replacement for the TB-303, TR-606 and TR-808 that runs an emulator of the original program, uploaded by the user as SysEx | reported ([sunflowr/recpu](https://github.com/sunflowr/recpu)) |

## Open questions

| ID | Question | What would settle it |
|---|---|---|
| Q1 | Is the `0x7CF`–`0x7FF` tail NEC's test code? The TR-606 and TB-303 carry it too | compare the uPD553 images listed by [lmiori92/ucom43-tools](https://github.com/lmiori92/ucom43-tools) |
| Q2 | Was there ever a second mask code for the 808? | a dump from a late unit |
| Q3 | How Roland's fixture fed the factory loader (DIN SYNC plus a PB0 strobe is inferred) | trace PB0 on the schematic sheets; a board photo |
