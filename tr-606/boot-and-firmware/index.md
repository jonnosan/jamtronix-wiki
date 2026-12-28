# Roland TR-606: boot and firmware

Read from the image; no unit. The image was run in a µCOM-43 model of the board (see the [README](https://wiki.jamtronix.com/tr-606/index.md)).

## Firmware images

The program is a **mask ROM inside the CPU** (NEC µPD650C, mask code 128): 2,048 bytes of µCOM-43 code, with no
external program memory and no way to change it short of replacing the chip (code; reported).

| ID | Item | Detail | Tag |
|---|---|---|---|
| V1 | Mask code | µPD650C-**128** is the only 606 build known; no document names a second | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp)) |
| V2 | Image | 2,048 bytes. MAME's 0.289 ROM set lists it as `d650c-128.ic4` (CRC32 `eee88f80`, SHA-1 `ae605ce2b95adc2e0bacde3cd7ed0f39ac88b981`), in [MAME's TR-606 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp). The copy read here matches those hashes; its SHA-256 is in [sources.md](https://wiki.jamtronix.com/tr-606/sources/index.md) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp)); hashes computed |
| V3 | Siblings | TR-808 = µPD650C-085 ([../tr-808/](https://wiki.jamtronix.com/tr-808/index.md)), TB-303 = µPD650C-133 (not read here). The three programs are compared in [../compare-upd650c-tr808-tr606-tb303.md](https://wiki.jamtronix.com/topics/compare-upd650c-tr808-tr606-tb303/index.md) | code (the 808 image); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp)) |

The image has no header, checksum or version string; it is the µCOM-43 program from address `$000`. Beyond the
2,000 bytes NEC rates the part for sits an unreached 49-byte tail (`$7CF`–`$7FF`) byte-identical to the TR-808
image, see [midi-undocumented.md](https://wiki.jamtronix.com/tr-606/midi-undocumented/index.md). Short `db` gaps (`$645`–`$655`, `$7B3`–`$7B9`, `$5FF`)
are not yet characterised (code).

## Boot sequence

### Reset

From `$000` (code):

| ID | Step | Detail | Tag |
|---|---|---|---|
| R1 | Clear | internal RAM `$0DE`–`$0E4` cleared | code |
| R2 | Defaults | seed RAM `$09` = 12, `$1D` = 1 and the interrupt scan-slot `$17` = 6 (`$0E5`–`$0F2`) | code |
| R3 | Status gate | drive port H = 15 (all columns high, the status gate open) | code |
| R4 | **Factory-loader test** | at `$0F7` the program tests **port B bit 0**. If it is **low** → `EI`; `STM $80` (start the timer); `JMP $211` into the normal foreground loop. If it is **high** → `JMP $7C0` into the factory loader, **with interrupts left disabled** (the `EI` is bypassed) | code |
| R5 | No RAM test | there is no power-on RAM test, LED self-test or key-combination test (see below) | code |

### Power-on keys and hidden modes

**None reachable from the panel.** Before the main loop the program reads only port B bit 0, with no panel column
driven, so no key held at power-on is seen; there is no RAM test and no diagnostic LED pattern (code). The 606's
own service procedure is analogue (clock, interrupt and tempo trimming), not a firmware mode.

The three hidden paths can't be reached from the panel and are all in [midi-undocumented.md](https://wiki.jamtronix.com/tr-606/midi-undocumented/index.md):

- the **factory RAM loader** (a fixture holding port B bit 0 high at reset; `$0F7` → `$0F9` `JMP $7C0`), which
  writes the pattern RAM one-way and then rejoins normal flow at `$133`. Port B bit 0 is wired to DIN SYNC pin 2;
- **two memory walks** entered from the SCALE switch's column by lines no switch drives, one of which overwrites all memory;
- the **unreached 49-byte tail** (`$7CF`–`$7FF`), which nothing jumps to.

### Compared with the TR-808

Roland's TR-808 program (µPD650C-085) was read beside this one ([../tr-808/](https://wiki.jamtronix.com/tr-808/index.md)). The two share the
slot-dispatched panel/sync interrupt, the RAM strobe conventions, the same PB0 factory loader and the identical
unreached tail. They differ in three ways visible at boot and run time:

| ID | Item | TR-606 | TR-808 | Tag |
|---|---|---|---|---|
| C1 | Loader address order | PF → PD → PE | PF → PE → PD | code |
| C2 | After the loader | clears flag F1 and **rejoins normal flow at `$133`** | **halts** in a one-instruction loop | code |
| C3 | Trigger timing | raised **inside the ~1.8 ms interrupt** (quantised to the scan grid) | pulsed from the main loop | code |

## Firmware update

**None.** The program is a mask ROM in the CPU: there is no loader for code, no update path and no recovery mode
(code; reported). The only loader in the image fills the pattern RAM, not the program. Changing the program means
replacing the CPU.

uPD650C-socket replacement boards (none examined here):

| ID | Product | Approach | Tag |
|---|---|---|---|
| U1 | [djphazer/OS-303](https://github.com/djphazer/OS-303) | replacement firmware in the µPD650C socket (a TB-303 project on the shared platform) | reported ([djphazer/OS-303](https://github.com/djphazer/OS-303)) |
| U2 | [bjornlustic/SuperOS-808](https://github.com/bjornlustic/SuperOS-808) | an AT90USB1286 board in the µPD650C socket with new firmware; a TR-808 project whose scan-matrix maps and emulator notes apply to the shared platform | reported ([bjornlustic/SuperOS-808](https://github.com/bjornlustic/SuperOS-808)) |
| U3 | [bjornlustic/SuperOS-606](https://github.com/bjornlustic/SuperOS-606) | an AT90USB1286 board in this machine's µPD650C socket with open firmware; a combined build also runs the stock program in an emulator, from the owner's own dump; updates over MIDI through a resident bootloader | reported ([bjornlustic/SuperOS-606](https://github.com/bjornlustic/SuperOS-606)) |
| U4 | [sunflowr/recpu](https://github.com/sunflowr/recpu) (RE-CPU) | a D650C replacement board for the TB-303, TR-606 and TR-808 that emulates the original program (RE-Emu); firmware updates as SysEx | reported ([sunflowr/recpu](https://github.com/sunflowr/recpu)) |
| U5 | [Tubbutec TR-6oh6](https://tubbutec.de/tr-6oh6/) | a commercial replacement CPU for this machine: the stock chip is desoldered and a socket fitted; adds MIDI and a larger sequencer, updates over SysEx | reported ([Tubbutec](https://tubbutec.de/tr-6oh6/)) |

## Open questions

| ID | Question | What would settle it |
|---|---|---|
| Q1 | Is the `$7CF`–`$7FF` tail NEC's test code? The TB-303 has all of it but the first byte | compare the related µPD553 images for the same bytes; see [../compare-upd650c-tr808-tr606-tb303.md](https://wiki.jamtronix.com/topics/compare-upd650c-tr808-tr606-tb303/index.md) |
| Q2 | Was there ever a second 606 mask code? | a dump from a late unit |
| Q3 | The levels and timing Roland's fixture used. Every line the loader uses is on the DIN SYNC socket (documented: schematic) | the fixture, or a Roland document |
