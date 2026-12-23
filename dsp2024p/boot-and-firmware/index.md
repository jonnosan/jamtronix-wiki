# Behringer DSP2024P: boot and firmware

## Firmware images

| ID | Item | Value | Tag |
|---|---|---|---|
| F1 | Where it lives | a socketed 28-pin EPROM (Holtek HT27C010, 128 KB) on the board | reported (the dump's photo) |
| F2 | Distribution | **none** — no in-field update: no flash, no loader, no update file. Behringer never shipped DSP2024P firmware. A new program means burning a chip | code; inferred |
| F3 | Size / banks | 128 KB = **two 64 KB 8051 code banks**, bank-switched; the two banks differ | code |
| F4 | On-chip format | plain 8051 code **once data bits 3 and 4 are un-crossed** (the board swaps them; see [hardware.md](https://wiki.jamtronix.com/dsp2024p/hardware/index.md)); no checksum, header or compression | code |
| F5 | Version | 1.01 (from the dump's labelling; not a readable string in the image, which is not a debug build) | reported |

## Boot sequence

From reset at `0x0000` the MCU jumps to the initialiser at `0x179d`, which [code]:

1. sets the stack pointer (`0xCE`), drives the ports (P1 = `0xFF` inputs, P2 = `0x80` to select the peripherals),
   and clears internal RAM;
2. writes `0x7f` to the DSP host-port command register (XDATA `0x20`) and boots the TMS57002;
3. runs several init routines (display, panel, store);
4. **tests the DSP-ready flag (bit `0x19`)**: if set, it finishes init and jumps to the main loop at `0x0400`; if
   **not** set, it runs an error routine and then **stops in a tight loop** (`SJMP $`) — the unit hangs rather
   than run with a DSP that did not come up.

The main loop at `0x0400` initialises the display, loads the current preset into the DSP, and enters the panel/MIDI
service loop at `0x0d95` [code].

### Power-on key combinations

**Not yet traced in this image.** The sibling FX2000 has a documented factory restore, and the DSP1000P has a
power-on factory reset and an undocumented version display ([../dsp1000p/boot-and-firmware.md](https://wiki.jamtronix.com/dsp1000p/boot-and-firmware/index.md)),
so the DSP2024P very likely has at least a factory restore — but the specific keys were not confirmed here, so
none is asserted (see Open questions).

## Firmware update

| ID | Item | Value | Tag |
|---|---|---|---|
| U1 | In-field update | none; the program cannot rewrite itself (no flash, no writable program memory) | code; inferred |
| U2 | Over MIDI | the SysEx carries preset/settings data only — there is no boot or flash command (unlike Behringer's later GD32 synths) | code |
| U3 | Custom firmware | feasible by **replacing the EPROM**: no checksum gates the image, and a patched image need only be re-scrambled (D3/D4 swapped) before burning. The same dual-image trick as the DSP1000P applies — a larger EPROM carrying stock in one half and a modified image in the other, the select line driven by a switch. **Native downloaded code is not possible** without added hardware (the CPU fetches code only from the EPROM; the 256-byte RAM is not executable) | code; inferred |

## Open questions

- The power-on key combinations (factory restore, and whether there is a version display).
- Whether the second 64 KB bank is a second algorithm set, DSP microcode, or both.
- Whether the store is an I²C EEPROM as on the DSP1000P (very likely, not separately confirmed here).
