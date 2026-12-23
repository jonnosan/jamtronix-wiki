# Behringer DSP2024P: boot and firmware

## Firmware images

| ID | Item | Value | Tag |
|---|---|---|---|
| F1 | Where it lives | a socketed 32-pin EPROM (Holtek HT27C010, 128 KB) on the board | reported (the dump's photo); inferred (the pin count, from the part type) |
| F2 | Distribution | **none** — no in-field update: no flash, no loader, no update file. Behringer never shipped DSP2024P firmware. A new program means burning a chip | code; inferred |
| F3 | Size / banks | 128 KB = two 64 KB banks chosen by port pin P3.2: **8051 code in bank 0, data in bank 1** ([hardware.md](https://wiki.jamtronix.com/dsp2024p/hardware/index.md#bank-1)) | code |
| F4 | On-chip format | plain 8051 code **once data bits 3 and 4 are un-crossed** (the board swaps them; see [hardware.md](https://wiki.jamtronix.com/dsp2024p/hardware/index.md)); no checksum, header or compression | code |
| F5 | Version | 1.01 by the dump's label; the unit itself shows `V 1.0` (B2 below) | reported; code |

## Boot sequence

Reset goes through `0x0044`, which selects EPROM bank 0, to the initialiser at `0x179D`, which [code]:

1. sets the stack pointer (`0xCE`) and the ports (P1 = `0xFF`, P2 = `0x80` to select the peripherals), and clears internal
   RAM;
2. stops the TMS57002, and sets up the interrupts and MIDI;
3. loads a small test program into the TMS57002;
4. **tests the DSP's delay memory**: a pattern is written, read back and compared. If it fails, the display shows **`ERR9`**
   and the unit stops there (`0x17C3`);
5. looks at the keys held, first for the version and then for the factory reset (below), then loads the current preset and enters the main loop at `0x0426`.

### Power-on key combinations

| ID | Keys held at power-on | What happens | Tag |
|---|---|---|---|
| B1 | PRESET + STORE | **factory reset**: shows `INIT`, then `R` and a number while it rewrites all 100 user presets from the EPROM. It also puts the settings back: MIDI off, Omni on, program change and controllers off, stereo in, internal mix, `SER1`. The keys are looked at once and need no long hold | code (`0x105D`); inferred (the key names) |
| B2 | STORE + COMPARE | **shows the version, `V 1.0`**, until the keys are released | code (`0x1C41`); inferred (the key names) |

These are the only two. The key names follow from what each key does and agree with the FX2000 manual, which gives the
same reset keys; they are not printed in the ROM [code; inferred].

## Firmware update

| ID | Item | Value | Tag |
|---|---|---|---|
| U1 | In-field update | none; the program cannot rewrite itself (no flash, no writable program memory) | code; inferred |
| U2 | Over MIDI | the SysEx carries preset/settings data only — there is no boot or flash command (unlike Behringer's later GD32 synths) | code |
| U3 | Custom firmware | feasible by **replacing the EPROM**: no checksum gates the image, and a patched image need only be re-scrambled (D3/D4 swapped) before burning. The same dual-image trick as the DSP1000P applies — a larger EPROM carrying stock in one half and a modified image in the other, the select line driven by a switch. **Native downloaded code is not possible** without added hardware (the CPU fetches code only from the EPROM; the 256-byte RAM is not executable) | code; inferred |

## Open questions

- Both key combinations are read from the code and not tried on a unit.
