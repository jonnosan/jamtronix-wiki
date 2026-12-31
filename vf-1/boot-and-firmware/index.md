# BOSS VF-1: boot and firmware

This page covers the versions, the power-on key combinations (the two Roland document and the others the program
code has), the update procedure as Roland describe it, the update files' format and flash layout, the update loader as
we read it from the 1.13 program, what owners report about failed updates, and a Ghidra quick start. Nothing here has
been tried on a unit.

## Firmware images

### Versions

No release notes were ever published; Roland's readmes describe only the procedure [reported
([owners' group thread 293](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/293/))].

| ID | Version | What it changed | Distributed | Tag |
|---|---|---|---|---|
| V1 | 1.00 | as shipped in 1999: 36 algorithms, 4 banks of 100 patches | in the unit | documented |
| V2 | 1.10 | the SPEAKER MODELING algorithm, and a 101st patch in each bank (PA101, PB101, UA101, UB101): 404 patches. The MIDI Implementation v1.10 (April 2000) describes it | Roland US, as Standard MIDI Files | documented; reported ([owners' group thread 18](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/18/)) |
| V3 | 1.12 | the NRM(TAP) source mode for Assigns (tap tempo); patch dumps carry the common area twice; owners saw fewer freezes than on 1.10 | Roland US (2001, for Windows and Mac), Roland UK by e-mail on request | reported ([thread 18](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/18/), [thread 3](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/3/), [thread 1107](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1107/)) |
| V4 | 1.13 | per Roland US, relayed by an owner: no jump in volume when switching to a VOCAL MULTI patch | Roland Germany only | reported ([owners' group thread 1037](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1037/), [thread 519](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/519/)) |

BOSS's support page for the VF-1 lists no updates today [documented (absence), checked 18 Dec 2026]. No archived copy
of the makers' download pages was found.

### The update files (1.13)

Read from the fifteen files of an archived copy of Roland Germany's 1.13 package; sizes and hashes in
[sources.md](https://wiki.jamtronix.com/vf-1/sources/index.md). The 1.10 and 1.12 sets were not read.

| ID | Item | Value | Tag |
|---|---|---|---|
| F1 | Files | Standard MIDI Files `vf1-01.mid` … `vf1-14.mid` and `vf1-16.mid`, each 138,828 bytes | code |
| F2 | SMF | format 0, one track, 96 ticks a quarter note, 120 BPM, 4/4; no channel messages, only SysEx and three meta events | code |
| F3 | Messages | 513 SysEx in every file, all Roland DT1 under the VF-1's model ID: `F0 41 00 00 23 12`, device `00`. All 7,695 pass the Roland checksum | code |
| F4 | Address | **four bytes**, where the documented map uses three; the alignment of the data and of the last message only works with four | code |
| F5 | Data messages | 512 a file, 268 bytes each: 256 nibbles (high first) = 128 bytes of program. Addresses `10 00 00 00` to `10 07 7E 00`, rising by 256 nibble addresses (`10 00 02 00`, `10 00 04 00`, …) | code |
| F6 | Size | 64 KiB a file, 960 KiB in the fifteen | code |
| F7 | Same window | **every file writes the same SysEx addresses.** The address counts nibbles within the file's own 64 KiB flash block: file n is block n, and file 16 is block 0 (loader, vectors, flash routine) | code |
| F8 | Last message | to `10 08 00 00` (just past the window), 20 nibbles: five 16-bit values `0000`, `FFFF`, `001p`, `0000`, `cccc` | code |
| F9 | Piece number | the third value: `0011` … `001E` for files 01 … 14 and `0010` for file 16. The low digit is the file number, with 16 wrapping to 0 | code |
| F10 | Check value | the fifth value is the two's complement of the 16-bit sum of the file's 65,536 bytes, so the bytes plus the value add up to zero; true for all fifteen files. The first two values may be a start and end offset within the piece | code; inferred (meaning of `0000`, `FFFF`) |
| F11 | Timing | a message every 22 ticks (about 115 ms); a message takes about 86 ms at MIDI speed, so about 29 ms of silence follows each. The last message comes at about 59 s; the file then ends about 20 s later. That pause lets the unit erase and program the block (L3, L4) | code; inferred (the purpose) |
| F12 | Block 15 | nothing in the 1.13 program points, jumps or reads into block 15: the only operand in that range is a bit mask (an `and.l` at `0x02E9C8`). The program does not use the block | code |

**There is no file 15.** The archived 1.13 copy has files 01–14 and 16. Roland US's readme for the earlier sets
counts **15** files while naming the range 01 to 16, owners found the same gap in the 1.12 set and updated
successfully ([owners' group thread 77](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/77/)), and the piece
number of file 16 is `0` [documented; reported; code]. Roland Germany's own readme counts 16 files
[documented]. So flash block 15 (`0x0F0000`–`0x0FFFFF`) is never sent by an update, and the 1.13 program never
refers to it (F12) [code]: the gap is real, not a lost file. What a factory-programmed chip holds there is not known.

## Interesting strings

From the 1.13 flash image assembled from the update files ([B16](https://wiki.jamtronix.com/vf-1/sources/index.md#B16)); curated, not every string.
Addresses here are CPU addresses (the image runs at 0, [J2](#J2)), not SysEx addresses.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x8A5BC | version, date | VF-1 Ver 1.13, Aug 24 1999, 11:44:20 | the version screen ([K3](#K3)) and a compile date and time beside it; the date is earlier than 1.10's April 2000 documents, so it is very likely the date of that one source file, not of the build (inferred) |
| W2 | 0x85FF6 | version | BUILD#0030 | the build number 1.13 adds to the version screen ([K3](#K3)) |
| W3 | 0x5AA3 | loader | FLASH ERR  VERIFY, … ERASE, READ_ID, ADRS, Flash Erase Err!, Flash Write Err!, Flash Chksum Err, Now, initializing!, Run short of data!, ver. up from start., MIDI ChkSum Err!, Flash Update(FAST), Flash Verify | the loader's screens and errors in block 0 ([L7](#L7), [L8](#L8), [K2](#K2), [K6](#K6), [K7](#K7)) |
| W4 | 0x7F836 | updater | VF-1USER-AREA-DATA, VF-1USER-AREA-NEW | the markers around the user area's initialisation ([L8](#L8)) |
| W5 | 0x85F22 | test mode | TEST MODE, TEST LOOP, PROGRAM Dump(FAST)..., PROGRAM Dump..., now sending. [  /15], Factory Reset All Data., UserArea is damaged. | the start-mode screens: program dump ([K8](#K8)), factory reset ([K9](#K9)); TEST LOOP very likely belongs to the endless-loop mode ([K12](#K12), inferred) |
| W6 | 0x8A654 | test mode | Rewrite, JIG  MODE, VF-1 Hard Check, FLASH CHECK, FLASH CLEAR, Eeprom R/W, PROGRAM DUMP  ALL, FLASH LOAD, ICE<>ROM CHK | the Hard Check menu ([K11](#K11)); JIG MODE and ICE<>ROM CHK (comparing with an in-circuit emulator) point to factory use: their entry not found (inferred) |
| W7 | 0x8C07C | test mode | ** TEST MODE ***, ** TEST MODE2 **, DSP CHECK, IRAM0 CHECKING.., GRAM VERIFY ERR, DRAM CHECKING.. | the test menu's headings and its DSP memory checks ([K10](#K10)) |
| W8 | 0x8C222 | test mode | 0:AUTO Check, MEMORY Check, ESP Check, LCD Check, SW Check, ENCODER Check, EXPEDAL Check, MIDI Check, THRU Check, AUDIO Check | the ten test items ([K10](#K10)) |
| W9 | 0x8C40D | test mode | Return fm eepTest, SRAM NG, EEPROM NG, SRAM & EEP NG, Err:Check NG!, Please, RESET! | the memory test's results |
| W10 | 0x81AE6 | errors | MIDI RX ERROR!, MIDI TX ERROR!, MIDI RXBUF ERR!, MIDI TXBUF ERR!, CHECK SUM ERROR!, MIDI FORMAT ERR! | the MIDI error messages |
| W11 | 0x8020 | algorithms | GUITAR, MULTI 1, MULTI 2, ACOUSTIC, KEYBOARD, ROTARY, VOCAL, VOCODER, … TAPE ECHO 201, MIC SIMULATOR, … HUM CANCELER, SPEAKER MODELING | the algorithm names as word parts, joined on screen |

## Boot sequence

At reset (`0x43C0`) the program scans the keys, turns the ones held into a code and the code into a start mode
(`0x419E`, mode kept at `0x200994`) [code]. The loader in block 0 handles the Flash Update modes itself; for every
other mode it jumps through the pointer at `0x40CE` to the application at `0x010000`, which acts on the mode
(`0x025688`) [code]. The code is one bit a key: EFFECTS/ENTER `01`, EXIT `02`, WRITE `04`, UTILITY `08`, CATEGORY
`10`, PARAMETER ◄ `20`, PARAMETER ► `40` [code: the key names from the switch test's table at `0x8C314`; they give
K2 and K3 their documented keys]. A combination counts only if exactly those keys are held [code].

| ID | At power-on | What happens | Tag |
|---|---|---|---|
| K1 | nothing held | the output stays muted for a few seconds (a protection circuit), then Play mode with the last patch used | documented |
| K2 | **WRITE + PARAMETER ◄** (code `24`) | `Flash Update`: the unit waits for update files on MIDI IN (the loader: L1–L8) | documented (both readmes); code |
| K3 | **EFFECTS/ENTER** (push the knob; code `01`) | the version, `VF-1 Ver x.xx`, for about five seconds (1.13 also shows `BUILD#0030`); then normal start | documented (both readmes); code (the build string, then normal start) |
| K4 | CATEGORY | recalled by an owner as a cure for a blank screen; unconfirmed, and it didn't help the one who asked. CATEGORY alone (`10`) is not one of the codes the program acts on, so the unit starts as K1 | reported ([owners' group thread 1007](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1007/)); code |
| K5 | unnamed combinations | Roland support gave one owner button combinations by telephone; they are not recorded. K6–K13 are the ones the program has | reported ([owners' group thread 126](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/126/)); code |
| K6 | **EXIT + PARAMETER ►** (`42`) | `Flash Verify`: the update routine run with its verify flag, presumably comparing the files sent as for K2 with the flash | code; inferred (compare only) |
| K7 | EFFECTS/ENTER added to K2, K6 or K8 (`25`, `43`, `19`) | the same function marked `(FAST)` on screen (`Flash Update(FAST)`, `Flash Verify(FAST)`, `PROGRAM Dump(FAST)...`): a faster MIDI rate, probably 625 kbit/s, for a factory sender | code; inferred (the rate) |
| K8 | **UTILITY + CATEGORY** (`18`) | `PROGRAM Dump...`: the unit sends its own program over MIDI, piece by piece (`send next [ /15]`) | code; untested |
| K9 | **PARAMETER ◄ + PARAMETER ►** (`60`) | a factory reset, run at once: **no question was seen** in this path. **Destructive** | code |
| K10 | **CATEGORY + PARAMETER ►** (`50`) | `TEST MODE`: the factory test menu, ten items (`AUTO`, `MEMORY`, `ESP`, `LCD`, `SW`, `ENCODER`, `EXPEDAL`, `MIDI`, `THRU`, `AUDIO` Check), from the table at `0x08C1B0`; a second form shows `** TEST MODE2 **` | code |
| K11 | **EXIT + UTILITY** (`0a`) | `VF-1 Hard Check`: a menu whose items run on further key presses: a flash check, items that **erase and rewrite flash blocks** and then compare their sum over `0x100000`–`0x1EFFFF`, EEPROM read and write, a program dump. **Destructive** | code |
| K12 | UTILITY + PARAMETER ► (`48`) | the main program stops in an endless loop; perhaps a burn-in or a factory hold | code; inferred (the purpose) |
| K13 | WRITE + CATEGORY + PARAMETER ► (`54`); EFFECTS/ENTER + CATEGORY (`11`) | decoded to start modes of their own; what they do was not traced | code |

Neither K2 nor K3 is in the owner's manual; both are in Roland's update readmes. K4 to K13 are in no document or post
found [documented (absence)]. None of them can be started by a MIDI message: the mode comes only from the keys
[code]. The documented factory reset is a menu function (UTILITY, FACT RESET), with a question first [documented];
K9 has none [code].

## Firmware update

### Procedure

| ID | Step | Tag |
|---|---|---|
| P1 | Back up anything to keep with a bulk dump first. Roland Germany's readme says the update initialises the unit; an owner reported that updates left the user patches alone ([owners' group thread 1037](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1037/)). Assume they are lost | documented; reported |
| P2 | A sequencer's MIDI OUT to the VF-1's MIDI IN | documented |
| P3 | Switch on holding WRITE and PARAMETER ◄; the screen shows `Flash Update` | documented |
| P4 | Play the files in number order, one after another | documented |
| P5 | While they arrive the screen shows a digit for each piece (`1` … `E`) and some longer numbers; the MIDI indicator flickers | documented (Roland Germany's readme); reported ([owners' group thread 502](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/502/)) |
| P6 | After the last file: `NOW initializing! TURN OFF, After 40 seconds.` Wait at least 40 seconds, switch off, and on again | documented |
| P7 | Don't switch off while the update runs | documented |
| P8 | Check the version with EFFECTS/ENTER held at power-on (K3) | documented |

An owner updating to 1.12 saw `checksum: 8042` after the fourteenth file, with no error, and the unit worked
[reported ([owners' group thread 1159](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1159/))]. That fits the
longer numbers of P5 and the check value per piece (F10, L5) [inferred].

### The update loader

Read from the 1.13 program [code]. CPU addresses; the flash routines are in block 0, which file 16 carries.

| ID | Step | What the code does | Tag |
|---|---|---|---|
| L1 | Entry | reset (`0x43C0`) reads the keys (`0x419E`); for K2 (and its FAST form) it stays in block 0 and runs the update routine instead of starting the application | code |
| L2 | Flash driver to RAM | the update routine (`0x2B6E`) copies 6,096 bytes of flash driver from `0x4486` into SRAM at `0x20E700` and runs it there (entry `0x20F80A`), since the flash can't supply code while it is being erased | code; inferred (the reason) |
| L3 | Staging | the 512 data messages of a file fill a 64 KiB buffer; the last message's piece number (F9) picks the block. Erase and program go through the flash's second address range: block n at `0x100000` + n × 64 KiB, which runs at n × 64 KiB | code |
| L4 | Erase in place | the block is erased (sector-erase command with status polling, `0x4840`) and then programmed with the new 64 KiB. There is one copy of the program and no spare bank: until the block is programmed again it is empty | code |
| L5 | Sum check | the bytes of the piece and its check value (F10) must add up to zero; the check routine (`0x4E6E`) sums a range of bytes and reports whether the total is zero | code |
| L6 | Flash chip | the driver reads the chip's ID first (`0x44AC`, the read at `0x100002`) and handles a boot-sector part: sectors of 16, 8, 8 and 32 KB at the bottom, then 64 KB ones, so block 0 is four sectors | code |
| L7 | Errors | the screen messages are `Flash Erase Err!`, `Flash Write Err!`, `Flash Chksum Err`, `Run short of data!` (a file cut short), ` Verify Error ! `, `Keep Power ON!`, and `ver. up from start.`: start again from file 1 | code |
| L8 | After the last file | `Now, initializing!` and `wait a moment,please`; markers named `VF-1USER-AREA-DATA` and `VF-1USER-AREA-NEW` sit around this initialisation of the user area | code; whether user patches survive not settled (Q5) |

**What an abort leaves.** A failed or interrupted file leaves its block erased or half programmed, and there is no
second copy to start from [code], so the unit won't start normally [inferred]. Whether `Flash Update` can still be
started depends on block 0, which holds the reset code, the key check and the loader [code]. The files go 01 to 14
and file 16, block 0, comes last [documented], so a failure in files 01 to 14 leaves the loader whole and the update
can be sent again, as owners did (R1, R6) [inferred]. A failure during file 16 can leave no loader at all; then
`Flash Update` no longer starts, and only reprogramming the flash chip, or a new board as Roland's service said,
brings the unit back (R2) [inferred]. The sum check (L5) runs on a piece already received, so it catches a bad file
but does not protect the block it is written to [inferred].

### Failures and recovery

All reported by owners.

| ID | Report | Reported cause or fix | Tag |
|---|---|---|---|
| R1 | 1.12: a checksum error on file 3, then a blank start-up screen | playing the files again with Roland's own SMF player, instead of a sequencer, worked | reported ([thread 125](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/125/), [thread 126](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/126/)) |
| R2 | 1.00 straight to 1.13: a checksum error and a blank screen; afterwards `Flash Update` could no longer be started | Roland US service: a checksum error means a new main board | reported ([thread 1148](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1148/)) |
| R3 | 1.13 failed for another owner; 1.12 then worked. A third recalled that 1.00 must go to 1.12 before 1.13 (unconfirmed) | | reported ([thread 1148](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1148/)) |
| R4 | `MIDI FORMAT ERR!` and `Flash Chksum Err` with a FireWire MIDI interface | an uneven data rate overrunning the VF-1's buffer; a slow, old sender worked | reported ([thread 1699](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1699/)) |
| R5 | format and checksum errors from Roland's player on a 64-bit Windows with a USB cable | a SysEx sender playing one file at a time worked | reported ([thread 1121](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1121/)) |
| R6 | a blank unit after a computer crash during editing | re-sending the update files | reported ([thread 221](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/221/)) |

So `Flash Update` survives some failed updates (R1, R6) but not all (R2), as the loader's layout explains
([what an abort leaves](#the-update-loader)) [inferred]. The reported fixes all slow the sender down or keep the
files' timing (F11), which leaves time for each block's erase and program (L4) [inferred].

## Ghidra quick start

For your own session on your own copy of the 1.13 update files ([B1–B15](https://wiki.jamtronix.com/vf-1/sources/index.md#firmware-builds-read)); we
publish no image. The labels file is [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/vf-1/ghidra-labels.csv), a first-pass file naming the anchors
below, loaded by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | decode each update file's 512 data messages (F5: two nibbles to a byte, high first) into its 64 KiB piece, and join the pieces by piece number (F9): file 16 first (piece 0), then files 01 to 14, then 64 KiB of `FF` for block 15, which no file carries. 1,048,576 bytes, SHA-256 `f5f70d7d0634c4d47dc761f36f46e9e3364b0f82ca1e805c26f01d52d4287d7b` ([B16](https://wiki.jamtronix.com/vf-1/sources/index.md#firmware-builds-read)). Check each piece against F10 first | code |
| J2 | Language | `h8_300h:BE:32:advanced` (H8/300H, advanced mode), raw binary loader, base 0. Ghidra has no H8 of its own: use the [Ghidra-Rare module](https://github.com/aleph-void/AV-Ghidra-SLEIGH-Hitachi-H8/blob/ghidra-rare/GHIDRA-RARE.md) (H8/300, H8/300H, H8S; a community module). `h8s:BE:32:advanced` gives the same analysis, and the reachable code uses no H8S-only instruction | code |
| J3 | Memory blocks | flash `0x000000`–`0x0FFFFF`, the image; the same flash again at `0x100000`–`0x1FFFFF`, used only to erase and program (a byte-mapped block, or leave it out); SRAM from `0x200000` (about 128 KB; add a block at `0x20E700` holding the 6,096 bytes from `0x4486` to read the flash driver at its run address); the ESP DSP at `0x400000`–`0x402FFF`; on-chip registers from `0xFEE000` and on-chip RAM and I/O at `0xFFF720`–`0xFFFFFF` ([hardware.md](https://wiki.jamtronix.com/vf-1/hardware/index.md#memory-map)) | code |
| J4 | Entry points | the reset vector at `0x000000` gives `0x43C0`; the stack is set to `0xFFFC00`. The vector table has 64 four-byte entries; most point to short stubs that call the real handler, and the unused ones share the stub at `0x1000A`. The application starts at `0x010000`, through the pointer at `0x40CE` | code |
| J5 | Where to start | the SysEx parser `0x2700A` (state `0x204846`, buffer `0x2044E8`, device ID compared with `0xFFFC08`), its check `0x26E98` and dispatch `0x26F0C` behind the BULK LOAD flag `0x202C7C`, the DT1 writer `0x26C72`, the RQ1 reply `0x25FB4` and the screen reply `0x261AC`; the key scan `0x277E` (ports `0xFFFFD6`, `0xFFFFD7`); the start modes `0x419E` and `0x25688`; the updater `0x2B6E`; the test menu `0x2F53A` with its table `0x8C1B0`; the version text at `0x8A5BC` | code |
| J6 | Traps | nearly every function opens with a call to a register-save helper at `0x7BDA` and leaves through a matching restore, so the decompiler shows the arguments oddly and the helper looks busy; it is not an interrupt handler. The flash driver runs from RAM (J3). Block 15 is filler, not code. A call such as `(0xa0000, …)` to the text routines is a packed screen position, not an address | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | What does the loader do with a piece out of order? The last message of each file picks the block (L3), so the order may not matter to the flash writes, but `ver. up from start.` suggests it expects file 1 first [inferred]. |
| Q2 | What does a factory-programmed flash hold in block 15? The 1.13 program never refers to it (F12). |
| Q3 | Is the `checksum` number on screen (P5) the F10 value of the piece, or a total kept across the files? |
| Q4 | What do the start modes of K13 do, and which items of the Hard Check menu (K11) erase, on which keys? |
| Q5 | User patches are probably in the battery-backed SRAM [inferred]; does an update clear them (P1, L8)? |
