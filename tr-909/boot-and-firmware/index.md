# Roland TR-909: boot and firmware

Addresses are hexadecimal, for v4.0 unless marked v1. No unit was examined.

## Firmware images

The program is one 8 KB ROM at IC609: an M5M2764 EPROM or an M5M2364 mask ROM, mapped at `0000`–`1FFF`
[documented, SN p.2, p.7, p.8]. A new version is a new chip (see [Firmware update](#firmware-update)).

### Versions

| ID | Version | Fact | Tag |
|---|---|---|---|
| E1 | group A, "Revision 0" | a 2764 EPROM with no version on the label, early serial numbers. Has a bug in track 4 that needs a key sequence to clear (K3) | documented (SN p.7) |
| E2 | group B, "Ver. 1" | a 2764 labelled Ver. 1, or the 2364 mask ROM, in later units; the same program in both | documented (SN p.7) |
| E3 | "Ver. 2" | SN p.7 describes a software revision 2 that cures falling behind after STOP then CONTINUE on MIDI clock, available from the factory. **No Ver. 2 image is known.** The SN's table calls group B "Ver. 1" while its text calls the fix Ver. 2 | documented (SN p.7) |
| E4 | **v1.0** | the image read here (8,192 bytes; hashes in [sources.md](https://wiki.jamtronix.com/tr-909/sources/index.md)). Holds the factory-pattern loader and its data | code |
| E5 | **v4.0** | Roland Service Information **No. 100236** (6 Feb 1985): PROM Ver 1.0 → Ver 4.0, because the 909 occasionally misread an F8 arriving about 1 ms after Start (as an MPU-401 sends it). The image read here; two independent dumps are byte-identical | documented (bulletin 100236); code |
| E6 | "v5" (aftermarket) | the Revolution 909 replacement board (2024) carries new firmware and keeps v1/v4 selectable | reported ([Addictive Instruments](https://addictiveinstruments.fr/en/kits/1-revolution909.html)) |

## Boot sequence

### Reset sequence (v4.0 `02CD`; v1 `02CB`)

| ID | Step | Where | Tag |
|---|---|---|---|
| B1 | V = FF in both register banks, SP = FFFF, MM = 08; PA, PB, PF, MA, MB and ANM cleared; port C = FF; on-chip RAM `FF00`–`FFFF` cleared; **`2FFE`/`2FFF` and `3FFE`/`3FFF` zeroed** (nothing reads them) | `02CD`–`02FB` | code |
| B2 | about 0.6 s delay, then receive channel = 10, transmit channel = 11, mono count = 1; omni is on because the RAM clear left its bit at 0. These are the documented power-up defaults (SN p.15 notes 1 and 6) | `1509`, `02FF`–`0307` | code; documented |
| B3 | ring pointers, LED phase and other variables set up. **`0308` is also a warm-restart entry**, reached when a SysEx transfer is aborted by a key (K6) | `0308`–`031E` | code |
| B4 | timers, serial, A/D and interrupt masks set; the three display digits blanked | `0321`–`0345`, `0348` | code |
| B5 | **test-cartridge hook** (K4) | `034A`–`0369` (v1 `0348`–`0367`) | code |
| B6 | power-on keys (K1, K2) | `037F`–`038E` (v1 `037D`–`038C`) | code |
| B7 | **interrupted track edit**: one flag byte, `2FEF`, holds 5A (a Bank I edit was cut off) or A5 (Bank II). If set, the two edit pointers (`2FE6`, `2FF6`) are range-checked against the bank and the edit is finished (`108C`). `3FEF` is never read | `0395`–`03B8`; flag written `05DC`–`05E2`, cleared `10A1` | code |
| B8 | every track end of both banks is checked and clamped (`102F`), then the unit enters track play in **Bank I (`20`)**, the documented default (see the note below) | `03BB`–`03D9`, `0A10` | code; documented |

- **No checksum or signature of battery RAM** in the boot path `02CD`–`03D0` [code]. The rest of the image was not
  searched for one.
- **Reading the bank choice in the listing.** The cold path sets Bank II to clamp it, then does `CALF 0A10`. `0A10` holds two
  loads in a row, `MVI A,0x20` and `MVI A,0x30`, and the µPD7810 carries out only the first of a run of `MVI A`. So a call to
  `0A10` selects Bank I (`20`) and a call to `0A12` selects Bank II (`30`). Read without that rule, the listing looks as if it
  ended in Bank II. Both images also come up in Bank I when run in a simple CPU model [code].
- The MIDI channels, omni/mono, the sync mode, the selected bank and the mode are **not** kept in battery RAM;
  they reset at every power-on [code; agrees with SN p.15].

### Power-on keys and other entries

| ID | Entry | Documented | What the code does | Tag |
|---|---|---|---|---|
| K1 | hold **TRACK 1 + PATTERN 1** at power-on | reload the factory patterns into Bank I (SN p.7; Roland's [support article](https://support.roland.com/hc/en-us/articles/201937699-TR-909-How-to-Restore-the-Factory-Settings) says the same, reported) | fires only when the key row reads exactly those two keys, so any other key on that row (CLEAR, TRACK 2–4, PATTERN 2–3) defeats it. **v1.0 calls the factory loader (`1F2E`): it clears `2000`–`2FFF` and copies the factory bank from ROM. v4.0 calls `1DF4`, a bare `RET`, and its factory data area is erased (FF): the documented reload does nothing on v4.0** | documented; code |
| K2 | hold **TRACK 1** at power-on | version check: main key 2's LED blinks on a Ver. 2 ROM (SN p.7) | blinks a step LED, about once a beat, for as long as TRACK 1 is held: **step 1 on v1.0, step 4 on v4.0** (`0387`–`038E`, v1 `0388`). That key N means version N is inferred | documented; code; inferred |
| K3 | SHIFT + TRACK 4, ENTER, TRACK 4, SHIFT + BANK II, SHIFT + TRACK 4, ENTER | put a measure into track 4 of both banks: Roland's workaround for the Revision 0 bug, which needs an empty track 4 (SN p.7) | on v1.0 and v4.0, ENTER in track write stores the chosen pattern as the measure shown (`0DCF`); nothing else is initialised. The Revision 0 image has not been seen | documented; code |
| K4 | **test cartridge** (hardware) | **none**: neither document has a test, diagnostic or adjustment procedure | at reset the code runs `CALL 6000` before the rest of the init when three things hold: AN1 says a cartridge is present (CR1 < 40h); `7FFE`/`7FFF` read **`96 69`**; and FF written to `6000` does not read back, so the cartridge is ROM, not RAM. On return it resumes at `037F`, skipping the voice-latch init and a delay (`034A`–`0369`). An M-64C, being RAM, can never trigger it | code; the M-64C point inferred from the write test. [lemus-dev/lemus](https://github.com/lemus-dev/lemus/blob/808eb8c4a17daa7f8b06089e2448f827dd687f2c/machines/tr909/docs/research.md) also calls it a test cartridge (reported). No such cartridge is known |
| K5 | **MIDI System Reset `FF`, v1.0 only** | the chart and SN p.15 list System Reset as received | **v1.0** (`1783`–`178F`): passes FF on, finishes any track edit (`1079`) and jumps to the cold reset `02CB`: a remote reboot over MIDI. **v4.0: the dispatch entry only echoes FF** | documented; code |
| K6 | **step key 1** during a SysEx block transfer | — | the polling loop strobes the keys; during a transfer the key-matrix column is held to the step-1–8 row and `19F1` tests bit 0 only, so **only step key 1** aborts. It re-initialises from `0308` without clearing on-chip RAM (a warm restart), discarding the stacked context (`19E1`–`19FA`). Polled on every byte in both directions, so it aborts a dump-out as well as a load-in; it sends no abort/error message, so the host sees the transfer die mid-stream | code |

No SysEx sets a flag and reboots, and no MIDI path reaches K1, K2 or K4 [code: the whole SysEx dispatch].

### Test-cartridge hook, as a boot path

The hook runs code from outside the program ROM [code]. What it needs from a cartridge, from the code:

| ID | Condition | Tag |
|---|---|---|
| W1 | the cartridge-sense input AN1 reads below 40h (a cartridge is plugged in) | code |
| W2 | the bytes at `7FFE`, `7FFF` (the last two of the window) are `96`, `69` | code |
| W3 | `6000` is not writable (FF written, read back differs), i.e. ROM | code |
| W4 | code at `6000` is entered by `CALL` after the timer, serial and A/D setup (B4), and its return resumes the boot at `037F` | code |

Bytes `FFE`/`FFF` of both RAM banks are cleared at every reset and on tape entry, and a cartridge SAVE copies a RAM
bank into the window. One reading of the clear is that it keeps a cartridge saved from RAM from ever carrying the
`96 69` signature at `7FFE`; but that protection is redundant — the write-back test (W3) already rejects any
writable (RAM) cartridge whatever is at `7FFE`, and an M-64C SAVE target is necessarily RAM. So the clear looks
more like leftover or defensive zeroing than a signature defence [inferred; Q3].

## Firmware update

No update path was found in the firmware: Roland's updates (Ver. 2 ROMs from the factory, and bulletin 100236
for v1.0 → v4.0) replace the IC609 chip [documented]. Recovery is the same, fitting a known-good ROM [inferred].
The documented factory reload (K1) only works on images that keep the loader, which v4.0 does not [code].

### v1.0 → v4.0, every code difference

The images differ in 7,715 of 8,192 byte positions, mostly from relocation. At instruction level **44 regions
differ**. The panel scan, step/accent/flam/shuffle, the tempo formula, tape, cartridge, SysEx, track editing and all
tables are instruction-for-instruction the same, and **no constant changed inside matching code** (an
instruction-level diff written for this read). The changes are read from code; their effects are inferred unless a
row says otherwise. Each was given a second, adversarial read for this write-up.

| ID | Change (v1.0 → v4.0) | Effect | Tag |
|---|---|---|---|
| Y1 | **ticks counted, not flagged.** v1.0's tick sets a flag that the main loop consumes once a pass; v4.0 increments a counter (`FFD1`) that the main loop decrements (v1 `12B9`, `12F2`–`12F6` → v4 `12D1`, `1313`–`133A`) | v1.0 loses a tick whenever two arrive between passes, so it falls behind. This fits reports of v1.0 drifting when slaved ([lemus-dev/lemus research notes](https://github.com/lemus-dev/lemus/blob/808eb8c4a17daa7f8b06089e2448f827dd687f2c/machines/tr909/docs/research.md), reported) | code; inferred |
| Y2 | **FA/FB arm the clock inside the receive interrupt** in MIDI sync: v4.0 adds a new call site `17DA` (the arm block `17D3`–`17E2` restarts the external counter, ETM1 = FFFF, `FF5B` = FF), guarded by the external-sync flag. v1.0 has **no** arm call in its serial interrupt — it only posts a START request (v1 `1771`–`1778`) and arms later in the main loop | an F8 arriving about 1 ms after FA could reach the clock code before v1.0 had armed it — the bulletin-100236 window | code; inferred |
| Y3 | **a second real-time transmit slot** (`FFD0`). v1.0's single slot `FF4B` was overwritten by the next byte, and a received F8 in MIDI sync went straight into it (v1 `15EE`–`15F5` → v4 `0D08`, `15A7`–`15C5`, `1647`) | FA/FB/FC followed closely by F8 are no longer lost from MIDI OUT | code; inferred |
| Y4 | **stop rewritten.** v4.0 records the tick phase (`FFD2`), runs out the remaining ticks, keeps pending START/CONTINUE requests (v1.0 `12DF` wipes the whole request byte; v4.0 `131A` keeps bits 3:4), waits for the running flag to drop, returns tape sync to 1202 Hz and sends FC at the stop tick (`12BA`–`12DC`, `12F7`–`1334`, `131A`, `17E4`–`17F6`) | STOP then CONTINUE in quick succession is honoured, and the stop lands on the clock phase. This fits SN p.7's Ver. 2 fix (E3) | code; inferred |
| Y5 | the internal tempo tick queues F8 before the step, and sends none while a stop is pending (`00F4`–`00FE`) | F8 goes out ahead of the step it clocks | code; inferred |
| Y6 | a receive-channel change from the panel resets the mono channel count to 1 (`0488`) | after a received MONO M, v1.0 kept answering M channels from the new channel | code; inferred |
| Y7 | track write clears `FF67` bits 1:0 (`05AE`); track end posts a counted stop instead of STOP + START key flags (`13E3`, v1 `13A8`) | stale edit flags cleared | code; inferred |
| Y8 | version LED: step 1 → step 4 (`038A`) | K2 | code |
| Y9 | **factory loader and data removed** (`1DF4` is `RET`; `1DF5`–`1F7F` all FF) | K1 does nothing on v4.0 | code |
| Y10 | **System Reset handler removed** (dispatch entry F: v1 `1783` → v4 `16F1`) | K5 | code |

**Bulletin 100236's fix is Y2** (by static read; to confirm on an emulator). The bulletin's fault is receive-side
— the 909 misreading an F8 that arrives ~1 ms after Start. Y3 is transmit-only (its slots feed only MIDI OUT), so
it cannot change the 909's own clock locking and is ruled out. Y2 fits: v4.0 adds an arm call *inside* the FA/FB
receive interrupt (`17DA`) that v1.0 lacks entirely, closing the window between the FA interrupt and v1.0's later
main-loop arm. Tick counting (Y1) co-shipped as a general robustness change. It is a code-to-prose match, not
proof; running v1.0 and v4.0 on an emulator with FA then F8 at +1 ms would confirm it. The Ver. 2 STOP/CONTINUE
fix (E3) is Y4; with no Ver. 2 or Ver. 3 image, which change first shipped in which release cannot be told.

## Ghidra quick start

For your own session on your own copy of v4.0 ([B2](https://wiki.jamtronix.com/tr-909/sources/index.md#firmware-builds-read)). The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/tr-909/ghidra-labels.csv) (6 entries: the ROM, the reset and interrupt entries, the serial handler and
the battery RAM), loaded by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)). It is for
v4.0; v1.0 ([B1](https://wiki.jamtronix.com/tr-909/sources/index.md#firmware-builds-read)) loads the same way, with most routines a few bytes away.

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the 8,192-byte IC609 ROM, v4.0 ([B2](https://wiki.jamtronix.com/tr-909/sources/index.md#firmware-builds-read)); a flat image, loaded as it is, no container | code |
| J2 | Language | `upd78:LE:16:default`, the UPD78XX module of [aleph-void/Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare) (v1.1.0), raw binary loader, base 0. The µPD7811 runs here as a ROM-less µPD7810 | code |
| J3 | Memory blocks | ROM `0000`–`1FFF`, the image. Uninitialised: battery RAM `2000`–`3FFF` (Bank I, Bank II); I/O `4000`–`400A` (key read, accent DACs, trigger latches), volatile; the cartridge window `6000`–`7FFF`, volatile; on-chip RAM `FF00`–`FFFF` ([the memory map](https://wiki.jamtronix.com/tr-909/hardware/index.md#A1)) | code |
| J4 | Entry points | reset at `0000` (`JMP 02CD`); interrupt vectors at `0004`, `0010`, `0018`, `0020` (A/D: counts down to the panel scan) and `0028` (serial, to `162F`). `0008`–`000F` is an eight-byte bit-mask table, not a vector, and the SOFTI vector `0060` is not used | code |
| J5 | Where to start | the reset sequence `02CD` ([B1](#B1)–[B8](#B8)); the serial handler `162F`, with MIDI receive and the SysEx dispatch; the power-on keys `037F`–`038E`; the test-cartridge hook `034A`–`0369` ([K4](#K4)); the track checks `0395` and `102F`; the v1.0 → v4.0 changes ([Y1](#Y1)–[Y10](#Y10)) | code |
| J6 | Traps | reset sets V = FF in both register banks, so set V = FF in the program context or every `V`-relative operand points nowhere (they are `FFxx`); the µPD7810 carries out only the first of a run of `MVI A` (see the bank note under [the reset sequence](#reset-sequence-v40-02cd-v1-02cb)); the panel scan ends in a `JB` state dispatch at `01B2` and the serial code uses `TABLE ; JB` switches: give Ghidra their targets by hand or `01B3`–`02CC` stays undiscovered; mark the special registers as global, or the decompiler drops port writes it thinks dead | code |

## Open questions

| ID | Question | How to settle |
|---|---|---|
| Q1 | Confirm the static read that bulletin 100236's fix is Y2 (not Y3) and the Ver. 2 fix is Y4 | run both ROMs on an emulator of the board in external MIDI sync with FA then F8 at +1 ms, and compare first-beat lock |
| Q3 | Why are `FFE`/`FFF` of both banks cleared at every reset when nothing reads them? The signature-defence reading is weak (W3 already blocks a RAM cartridge), so this leans leftover/defensive; deciding it needs the older "Revision 0" image to see whether it reads those bytes | read the Revision 0 (group A) image if one surfaces |
| Q4 | Confirm the inferred timing effects: lost ticks (Y1), the mono-count reset (Y6) | emulator, both ROMs |
| Q5 | The µPD7811 suffix: the service notes give `-033-036`, [MAME's driver](https://github.com/mamedev/mame/blob/782b0468f98d4a28175ad349afe0afdeeb1ff3d6/src/mame/roland/roland_tr909.cpp) `037` | board photos |
| Q6 | What a test cartridge ran (K4): none is known | a surviving factory cartridge, or a service contact |
