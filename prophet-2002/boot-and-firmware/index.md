# Sequential Prophet 2002: boot and firmware

## Firmware images

The program is in one 27256 EPROM (32 KB), the "Operating ROM" U214 on the computer board; changing the software means
changing that chip, reached by lifting the keyboard on a 2000 (documented: [technical manual TM2000A](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Technical-Manual.pdf)).

| ID | Version | Seen | Tag |
|---|---|---|---|
| V1 | 2.1 | early production 2000s; the version current when the technical manual was printed (December 1985); reads only single-sided, 256 K-word disks | documented ([technical manual](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Technical-Manual.pdf), [operation manual](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Operation-Manual.pdf)); reported ([HxC forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=11455)) |
| V2 | 3.0 | released January 1986; every 2002 and every expanded unit; sold alone as an upgrade for 2.1 units. Adds 512 K-word memory and double-sided disks, the 88-key MIDI range, the editor SysEx commands, freer loop-point limits | documented ([operation manual](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Operation-Manual.pdf)) |
| V3 | 4.3B | called the latest; fitted with a 1 M-word memory expansion in one Plus unit offered for sale | reported ([HxC forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=11455), [Matrixsynth listing](https://www.matrixsynth.com/2021/10/sequential-circuits-prophet-2002-plus-w.html)) |
| V4 | builds read | 3.0 and a 4.x build for the keyboard, 4.3B for the rack: 32,768 bytes each, a 27256's contents ([B1–B3](https://wiki.jamtronix.com/prophet-2002/sources/index.md#firmware-builds-read)). The only text in each is Sequential's 1985 copyright with the model "2000", at `$879F`: no version string, no test or service words | code |
| V5 | how they differ | 3.0 and 4.x are byte for byte the same from `$8000` to `$9E57` (reset, display, CV DAC and panel scan code) and part from about `$9E8C`; the rack's 4.3B is the 4.x program moved up by about `$2B` bytes from `$8800`, with its direct-page variables moved, so the reset address is `$90F6` against `$90CB` on both keyboard builds. The MIDI interrupt code is the same in all three after the move | code |

No Sequential document for versions after 3.0 was found; the version check W1 reads a value on the panel, as no version text is in the program (code, V4). Aftertouch on the Prophet 2000 arrived with a later software
update (reported: [Sound On Sound](https://www.soundonsound.com/reviews/sequentials-prophet-2000-samplers)). Sequential did not issue
the images as files; copies of the EPROMs circulate among owners, and none is linked here.

### Telling the version

| ID | Check | Result | Tag |
|---|---|---|---|
| W1 | Power on (no disk needed), PRESET off, select COPY/APPEND (SAMPLE and LOAD lit), turn the value knob through its range | 1–16 only: 2.1. Also 1P–12P and 1M–8M or 9M–GM: 3.0 | documented |
| W2 | Power on, PRESET off, DELETE (SAMPLE and PRESETS 8) set to `AL`, EXECUTE; then SIZE (SAMPLE and PRESETS 3) through its range | up to 128: standard memory; up to 255 (the 2 shown as `+`): expanded, so also 3.0 with a double-sided drive | documented |
| W3 | Disk load time | about 19–20 s on a standard unit, twice that on an expanded one with a full disk | documented |

W2 deletes all sample memory.

### Code on the floppy

Formatting writes the software level of the unit onto the disk, and only reformatting changes it (documented: [operation manual](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Operation-Manual.pdf)).
This is the version byte of the 29-byte ID block in the short sector of track 0 (`0x10` or `0x30`; [file-formats.md](https://wiki.jamtronix.com/prophet-2002/file-formats/index.md#disk-id)), which also gives
three bytes of "extra code parameters" and counts the short sectors from track 1 on that hold extra code with its bootstrap
(reported: [p2000floppy](https://sourceforge.net/projects/p2000floppy/)). The technical manual says the program runs from ROM except when a diagnostic disk is
loaded, when it runs code from RAM (documented), so this is one known use of code on a disk; what the extra code on an
ordinary sound disk does was not found (open question Q1). An owner was told a unit failed for lack of "the right OS floppy
disk" (reported: [HxC forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=11455)).

| ID | Disk | On | Result | Tag |
|---|---|---|---|---|
| X1 | 2.1 (single-sided) | 3.0 unit | loads; saving to it keeps it a 2.1 disk; a compare may give a harmless `Er` until it has been saved to | documented |
| X2 | 3.0, each half 128 blocks or less | 2.1 unit | loads after an `iF` (incorrect format) error is overridden with EXECUTE; reliable only for one-sided data | documented |
| X3 | 3.0 | 2.1 unit | can't be saved to or compared | documented |
| X4 | 3.0 with data on side 2 | standard 3.0 unit | side 2 ignored without an error; a single sample over 128 blocks gives `nA` | documented |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | Power-on: reset starts the 6809 in ROM, which copies the preset program parameters into the scratchpad RAM | documented ([technical manual](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Technical-Manual.pdf)) |
| B2 | The unit starts in preset mode; a disk in the drive is loaded at once (autoload) | documented ([operation manual](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Operation-Manual.pdf)) |
| B3 | The extra code and bootstrap on the disk (see above) are presumably read during this load | inferred |
| B4 | It looks at both sides of the disk at start-up, so a one-sided disk on a two-sided unit may matter | reported ([HxC forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=11455)); untried |
| B5 | The reset handler (`$90F6` on 4.3B, `$90CB` on 3.0 and 4.x) sets the latches (`$2080` to `$30`, the four gate latches to `$02`) and the direct page to `$52`; if the word at `$6000` is `$55AA` it jumps to `$6002` in RAM; otherwise it clears `$5000`–`$7FFF` and copies start-up values from tables in ROM into RAM | code |
| B6 | Interrupts: FIRQ (`$E527` on 4.3B) serves the MIDI ACIA; IRQ (`$E56D`) jumps through the vector at `$5000`, which the program changes while it runs; NMI (`$CC25`) counts ticks; SWI, SWI2 and SWI3 return at once | code |
| B7 | No checksum of the ROM was seen in the reset path | code (not exhaustive) |

## Hidden modes

| ID | Mode | How | Tag |
|---|---|---|---|
| K1 | **Factory diagnostics** (Model 879 diagnostic disk, ordered from Sequential's service department) | power off, plug a footswitch into AUX (a second into ALTERNATE RELEASE if available), insert the disk, power on so that it autoloads; the display shows `??`; preset switches 1–8 choose: 1 counter/timer, 2 keyboard, 3 output filter, 4 voice DACs, 5 sample RAM, 6 LEDs, 7 switches, 8 footswitches. The AUX footswitch ends most tests; power off to leave | documented ([technical manual](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Technical-Manual.pdf)) |
| K2 | Diagnostics loaded with LOAD instead of autoload | the built-in waveshapes may disturb the filter test | documented |
| K3 | Sample RAM test (5) | sub-tests 1 and 2 write a pattern and its complement to the standard 256 K words, 3 and 4 to the expansion; a failure lights the failing bits on the preset LEDs and shows the first failing chip | documented |

| K4 | Warm start into RAM | at reset, `$55AA` at `$6000` sends the CPU to `$6002` before RAM is cleared (B5); no instruction in the three images stores to `$6000` directly (a byte search), so what puts the word there (a disk's code, the diagnostics) is open | code (the jump); inferred (its use) |

The display summary lists a code `rO` for a ROM diagnostic error (documented: [French manual, October 1985](https://medias.audiofanzine.com/files/prophet-2000-2002-manuel-fr-480435.pdf)).
No key combination at power-on is documented.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Replace the EPROM (U214) with a newer one; there is no loader over MIDI | documented ([technical manual](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Technical-Manual.pdf)); the absence inferred |
| U2 | Use disks formatted on a unit of the same software level, or follow the rules above | documented ([operation manual](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Operation-Manual.pdf)) |
| U3 | Memory: kit 877 (RAM and a double-sided drive, for the early serial numbers with single-sided drives) or 878 (RAM only) doubles each half to 256 K words, and comes with 3.0 | documented ([operation manual](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Operation-Manual.pdf)) |
| U4 | A later third-party 1 M-word board; "2002+" was also used for memory-upgraded units | reported ([Sound On Sound](https://www.soundonsound.com/reviews/sequentials-prophet-2000-samplers), [Matrixsynth listing](https://www.matrixsynth.com/2021/10/sequential-circuits-prophet-2002-plus-w.html)) |
| U5 | Hardware updates: board revisions and part changes (a 6 MHz clock for the custom chips, filter resistor values, kit UD2000-1) | documented ([technical manual](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Technical-Manual.pdf)) |
| U6 | Disk drive: replaced by USB floppy emulators (Gotek, HxC), which take `.hfe` images | reported ([HxC forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=5648), [polynominal.com](https://polynominal.com/sequential-circuits-prophet-2002)) |

## Ghidra quick start

All rows: code (our reading of the images), unless a row says otherwise. The read was done in radare2, not Ghidra.

| ID | Row | Value |
|---|---|---|
| J1 | Image | 4.3B for the rack, 32,768 bytes, SHA-256 in [sources.md](https://wiki.jamtronix.com/prophet-2002/sources/index.md#B1); a plain EPROM image, nothing to unpack. The labels file [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/prophet-2002/ghidra-labels.csv) is for this build, in run-time addresses; it is also a plain symbol list (address, name, kind, note) for any other tool |
| J2 | Language | radare2 with Capstone's m680x decoder in 6809 mode: `r2 -a m680x -b 8 -e asm.cpu=6809 -m 0x8000 IMAGE`. Ghidra 12.2 also has a built-in `6809:BE:16:default` language, which loads it the same way (not used for this read) |
| J3 | Memory blocks | the whole image at `$8000`–`$FFFF` (file offset 0 = `$8000`); RAM `$5000`–`$7FFF`; I/O at `$2000`–`$21FF` (write-only latches), `$3000`–`$3001` (ACIA) and `$4000`–`$4006` (inputs) ([memory map](https://wiki.jamtronix.com/prophet-2002/hardware/index.md#memory-map)) |
| J4 | Entry points | the vectors at `$FFF0`–`$FFFF`: reset `$90F6`, FIRQ `$E527` (MIDI), IRQ `$E56D` (through `[$5000]`), NMI `$CC25`, SWI, SWI2 and SWI3 `$D7EC` (a return) |
| J5 | Where to start | the MIDI receive loop at `$F83B` and its SysEx dispatch at `$FB32` (`7E` to `$FC21`, `01` to the Sequential commands: requests `$FBD4`, dumps `$FC60`, baud rate `$FB67`); the controller handler at `$F911`; the sample dump's send loop at `$F5BF`. Labels: [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/prophet-2002/ghidra-labels.csv) |
| J6 | Traps | the direct page is `$52`, so a two-byte operand such as `$83` means `$5283`; the bytes after a `BSR` can be data, and a table read as code gives false accesses (one apparent read of `$2080` is one); the 3.0 and 4.x images put most routines at other addresses (4.3B is moved up by about `$2B` from `$8800`), so these addresses are for 4.3B only |

## Open questions

| ID | Question |
|---|---|
| Q1 | What the extra code on an ordinary sound disk is: patches, or only the bootstrap a diagnostic disk needs |
| Q2 | Which versions came between 3.0 and 4.3B, what each changed, and the dates |
| Q3 | How the 879 disk's program is started: whether the AUX footswitch at power-on is what makes the ROM run code from the disk, and whether the warm start at `$6002` (K4) is part of it |
| Q4 | Which routine reads the AUX footswitch at power-on, and the address of the floppy controller it loads through |
