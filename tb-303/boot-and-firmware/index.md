# Roland TB-303: boot and firmware

"emulated (MAME 0.289)" is explained in the [README](https://wiki.jamtronix.com/tb-303/index.md). Addresses are byte addresses in the
µPD650C-133 image.

## Firmware images

The program is a **mask ROM inside the CPU** (NEC µPD650C, mask code 133): 2 KB of µCOM-43 code, with no external
program memory and no way to change it short of replacing the chip.

| ID | Item | Detail | Tag |
|---|---|---|---|
| V1 | Mask code | µPD650C-**133** — the only 303 mask code known; no other OS revision is documented | reported (MAME) |
| V2 | Image | 2048 bytes. MAME's ROM set lists it as `d650c-133.ic8` (CRC32 `268a8d8b`, SHA-1 `7a4236b2bc9a5cd4c80c63ca1a193e03becfcb4c`), in [MAME's TB-303 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tb303.cpp). The copy read here matches those hashes | reported (MAME); hashes in [sources.md](https://wiki.jamtronix.com/tb-303/sources/index.md) |
| V3 | Siblings | the same family: TR-808 = µPD650C-085, TR-606 = µPD650C-128. The 303's unreached ROM tail is byte-identical to theirs but for the first byte (see the family comparison) | code; reported (MAME) |
| V4 | Header / version string | none: the image is the µCOM-43 program from `$000`, with no header, checksum or version text | code |

Beyond the code the program reaches sits an unreached block at `$7D0`–`$7FF` (the family's shared top-of-ROM
block, see [midi-undocumented.md](https://wiki.jamtronix.com/tb-303/midi-undocumented/index.md) K1–K2).

## Boot sequence

### Reset

From `$000`, read from the code and watched in MAME:

| ID | Step | Detail | Tag |
|---|---|---|---|
| R1 | Clear RAM | zero-fill internal RAM `$00`–`$1F` (the `$09A` loop, over both data-pointer banks) | code |
| R2 | Display/edit init | call `sub_426`, which clears RAM `$10`–`$14` and sets RAM `$12` = 1 | code |
| R3 | Scan seed | seed the scan-slot counter RAM `$1C` = 15; drive port H = 15, so the STATUS group is selected on port A | code |
| R4 | **Service-loader test** | test **port B bit 0** at `$0AB`: **low → `JMP $17F`** (the normal main loop); **held high → fall into the service loader at `$0AE`** ([midi-undocumented.md](https://wiki.jamtronix.com/tb-303/midi-undocumented/index.md) L1–L6) | code |
| R5 | Patterns persist | the reset does **not** wipe the external SRAM — the uPD444C memory is battery-backed, so patterns survive power-off | code; inferred |
| R6 | No RAM / LED test | boot reads only port B bit 0 before the main loop; there is no RAM test and no diagnostic LED pattern | code |

### Power-on keys and hidden modes

**None reachable from the panel.** Before the main loop the program reads only port B bit 0, with no panel column
driven, so no key held at power-on is seen, and there is no alternate key-combo boot, RAM test or LED self-test
(`$0AB`–`$0C9`; emulated (MAME 0.289), boot coverage). The one hidden path at reset is the **service loader**, entered
only if port B bit 0 is high at power-on. By the Service Notes' diagram that line is SYNC pin 2, which the unit itself ties to
ground through 22 ohms, so it takes a fixture on the SYNC jack; no panel key can raise it
([midi-undocumented.md](https://wiki.jamtronix.com/tb-303/midi-undocumented/index.md) L1–L6). The unreached tail (`$7D0`–`$7FF`) has no entry at all.

### Modes and LEDs

There is no stored mode: the program reads the MODE knob and the keys as it goes. From the stopped loop, PITCH MODE (RAM `$04`
bit 2) enters `loc_700` and TIME MODE (bit 3) enters `loc_770`, the pitch-write and time-write handlers. The mode LEDs are RAM
`$02`, sent out on port C: bit 3 NORMAL MODE, 2 PITCH MODE, 0 TIME MODE (bit 1 is the A# key). `sub_6BB` lights one of the 13
note-key LEDs, chosen by RAM `$1F` (0–12 = C to C'). (code; documented)

## Firmware update

**None.** The program is a mask ROM in the CPU: there is no loader for code, no update path and no recovery mode.
The only loader in the image fills pattern RAM, not the program (the service loader, which is write-only and
does not run code off the external RAM). Changing the program means replacing the CPU.

Boards that drop into the µPD650C socket, for comparison only (none examined here):

| ID | Product | Approach | Tag |
|---|---|---|---|
| U1 | [djphazer/OS-303](https://github.com/djphazer/OS-303) | replacement firmware for a µPD650C-socket board; its `pins.h` models the same scan matrix and corroborates the port map | reported ([djphazer/OS-303](https://github.com/djphazer/OS-303)) |
| U2 | [sunflowr/recpu](https://github.com/sunflowr/recpu) (RE-CPU) | a D650C replacement for the TB-303, TR-606 and TR-808 that runs an emulator of the original program, uploaded as SysEx | reported ([sunflowr/recpu](https://github.com/sunflowr/recpu)) |

## Open questions

| ID | Question | What would settle it |
|---|---|---|
| Q1 | What fixture Roland used with the service loader, and what it loaded | factory documents |
| Q2 | Is the `$7D0`–`$7FF` tail NEC's mask-ROM chip test, as the shared bytes suggest? | compare further µPD650 / µPD553 images for the same bytes (the family comparison) |
| Q3 | Was there ever a second 303 mask code? | a dump from another production run |
