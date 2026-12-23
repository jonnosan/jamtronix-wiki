# BOSS VF-1: boot and firmware

The system software has not been disassembled. This page covers the versions, the two power-on key combinations, the
update procedure as Roland describe it, the update files' format as we read it from the 1.13 files, and what owners
report about failed updates.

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
| F7 | Same window | **every file writes the same addresses.** So the address is a window into a receive buffer, not a flash address; where a piece goes must come from its order or from the piece number in F8 | code; inferred |
| F8 | Last message | to `10 08 00 00` (just past the window), 20 nibbles: five 16-bit values `0000`, `FFFF`, `001p`, `0000`, `cccc` | code |
| F9 | Piece number | the third value: `0011` … `001E` for files 01 … 14 and `0010` for file 16. The low digit is the file number, with 16 wrapping to 0 | code |
| F10 | Check value | the fifth value is the two's complement of the 16-bit sum of the file's 65,536 bytes, so the bytes plus the value add up to zero; true for all fifteen files. The first two values may be a start and end offset within the piece | code; inferred (meaning of `0000`, `FFFF`) |
| F11 | Timing | a message every 22 ticks (about 115 ms); a message takes about 86 ms at MIDI speed, so about 29 ms of silence follows each. The last message comes at about 59 s; the file then ends about 20 s later. That pause probably lets the unit write its flash | code; inferred (the purpose) |

**There is no file 15.** The archived 1.13 copy has files 01–14 and 16. Roland US's readme for the earlier sets
counts **15** files while naming the range 01 to 16, owners found the same gap in the 1.12 set and updated
successfully ([owners' group thread 77](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/77/)), and the piece
number of file 16 is `0` [documented; reported; code]. Roland Germany's own readme counts 16 files
[documented]. So one 64 KiB piece of the flash, number 15, is probably never sent by an update: it may hold the
loader, user data, or nothing [inferred]. For the same reason the fifteen pieces can't be put together into a flash
image without knowing where each goes; the firmware read that would settle it has not been done.

## Boot sequence

| ID | At power-on | What happens | Tag |
|---|---|---|---|
| K1 | nothing held | the output stays muted for a few seconds (a protection circuit), then Play mode with the last patch used | documented |
| K2 | **WRITE + PARAMETER ◄** | `Flash Update`: the unit waits for update files on MIDI IN | documented (both readmes) |
| K3 | **EFFECTS/ENTER** (push the knob) | the version, `VF-1 Ver x.xx`, for about five seconds; then normal start | documented (both readmes); inferred (then normal start) |
| K4 | CATEGORY | recalled by an owner as a cure for a blank screen; unconfirmed, and it didn't help the one who asked | reported ([owners' group thread 1007](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1007/)) |
| K5 | unnamed combinations | Roland support gave one owner button combinations by telephone; they are not recorded | reported ([owners' group thread 126](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/126/)) |

Neither K2 nor K3 is in the owner's manual; both are in Roland's update readmes. No test or diagnostic mode is
described in any document or post found [documented (absence)]. Factory reset is a menu function (UTILITY, FACT
RESET), not a power-on combination [documented].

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
longer numbers of P5 and a check value per piece (F10) [inferred].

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

So `Flash Update` survives some failed updates (R1, R6) but not all (R2): the loader, or something it depends on,
may lie in a part an update can damage [inferred]. The reported fixes all slow the sender down or keep the files'
timing (F11) [inferred].

## Open questions

| ID | Question |
|---|---|
| Q1 | Does the loader place each piece by its number (F9) or by its order, and what does it do with a piece out of order? |
| Q2 | What is in flash piece 15, which no update sends? |
| Q3 | Does the loader check the value of F10 for each piece, and is that the `checksum` number on screen? |
| Q4 | Is there a test or diagnostic mode behind other power-on keys (K4, K5)? |
| Q5 | Where are the user patches kept (flash or battery-backed RAM), and does an update clear them (P1)? |
