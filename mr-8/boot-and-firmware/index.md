# Fostex MR-8: boot and firmware

## Firmware images

| ID | Fact | Tag |
|---|---|---|
| G1 | v1.21 ships as one file, `mr08_mv1.21`: Motorola S-records (S3), header text `rtest   mot`, entry `0x80000000`. It loads 0x84000 bytes of program to `0x80000000`–`0x80083FFF`, plus 24 bytes to `0xA00FC000`. The build stamp `05/07/20 V1.21` (20 Jul 2005) is in the image at `0x80044720` | code |
| G2 | The flash copy is **not** run in place. A boot copy relocates the program into SDRAM at `0x8C400000` and runs it there, which is why every internal pointer is a `0x8C4xxxxx` address. The decoded program image and its SHA-256 are listed in [sources.md](sources.md) | code |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | The flash boot stub at `0x80000000` sets the status register and the exception vector base (VBR = `0x8C400000`), runs four initialisation routines (hardware setup and the copy of the program into SDRAM), sets the stack pointer, and jumps to the relocated `main` at `0x8C4007B8`. `main` walks a null-terminated table of seven start-up tasks at `0x8C442BE4` and enters a small multitasking kernel (scheduler at `0x8C400F40`, a task-control-block list with context switching). The MR-8's screens and modes are kernel tasks | code |
| B2 | **Power-on key combinations: none found, and a factory test mode is present but unreachable.** The image contains `KEY PCB TEST` (a red/green LED test, a key-matrix scan showing each key code with `OK`/`NG`, at `FUN_8c41fa26`), a `Test Mode 1` screen and a `Service` item. Their shared entry loop at `0x8C482a5c` is **orphaned in v1.21**: no word in the image equals that address, nothing branches or jumps to it, and the boot stub holds no pointer to it, so on this build there is almost certainly no way to reach it. It reads as factory bring-up code left in but not wired up. (A static search cannot exclude an address built by arithmetic rather than stored as a constant, so one hands-on power-on-combo check is still worth doing to be sure.) | code; inferred |
| B3 | `Beta Version!` is a boot banner, not a hidden mode: it is shown during the "Initial…" splash only when the loaded version string's 11th character is `9` (a beta build), at `FUN_8c40b886` | code |

## Firmware update

| ID | Fact | Tag |
|---|---|---|
| U1 | The MR-8 updates itself from the CompactFlash card. It looks for a file matching `mr08_mv?.*`, shows `-- Version Up --`, and on confirmation (RECORD + YES) erases and writes flash. It reports `No Ver Up File!` when the file is absent and `Flash Erase/Write/Verify ERR!` on a flash error | code |
| U2 | Recovery from a failed update was not determined off line: whether the flash boot stub is protected from erasure during an update (so a bad write could be redone) was not established from the image alone | code; inferred |

## Related models

The MR-8mkII and MR-8HD are a **different platform**, not a later build of this firmware. Their shared update
(`MR8mk2_V105.zip`, v1.05, 1 Nov 2007) is an **ARM** image based at `0x60000000` — one image serves both the mkII
and the MR-8HD (both product names are in it). It keeps the same feature surface as the red MR-8 (the same MIDI
sync menu and a red/green-LED factory test) and additionally carries `Test Mode 1`, `Service(1/1)` and a
`Service Mode` string, which hint at a reachable service UI; confirming that would need a separate ARM read. So the
red MR-8's orphaned test mode (B2) cannot be judged from the siblings — they are different code on a different CPU.

## Custom firmware (feasibility only)

The MR-8 updates itself from the card (U1) and runs a small multitasking kernel (B1), and the tempo/MIDI-clock math
is already present (the Song-Position-Pointer converter), so a custom build could add a task cleanly. What it could
do, by cost and risk:

| ID | Feature | How feasible | Tag |
|---|---|---|---|
| C1 | **MIDI Clock (`0xF8`) output.** Stock firmware sends none (see [undocumented MIDI](midi-undocumented.md)), so the MR-8 can't clock gear that follows only 24-PPQN clock + Start/Stop. Software only: emit `0xF8` at 24 PPQN on the existing tempo tick, reusing the MIDI-clock-count machinery already built for SPP. The most useful, lowest-risk change | strong: the code paths exist | inferred |
| C2 | **Re-enable the factory test mode.** Add the orphaned test task (B2) to the start-up task table, or gate it on a power-on key combination. A cheap first demonstration | strong | inferred |
| C3 | **Remote panel and/or sync-slave.** Needs a hardware change first — the MR-8 has **no MIDI IN jack**, so the serial receive pin must be wired to a standard opto-isolated DIN input. Then firmware could read the screen and inject key presses over SysEx (the key-matrix scanner already exists, in the orphaned test code), and/or follow external MTC/MMC/clock | medium: needs the input mod and a receive parser, which stock firmware lacks | inferred |
| C4 | **Audio features** (new effects, a higher sample rate, more tracks, USB-audio streaming). Gated on reverse-engineering the codec/DSP audio path, which was not mapped | unknown | inferred |

Two things bound this. The card-update image may be checksummed or signed — that was not examined, and a custom
build would have to satisfy it. And anything the MR-8 *receives* (C3) needs the MIDI-input hardware change above,
since the stock unit has no MIDI IN. The clock-out feature (C1) needs neither.

## Open questions

| ID | Question |
|---|---|
| Q1 | The exact SuperH part and the flash/SDRAM chips (board photos or a service manual) |
| Q2 | Whether any power-on key combination reaches the orphaned test mode on a real unit |
| Q3 | Update recovery: is the boot stub write-protected during an update? |
