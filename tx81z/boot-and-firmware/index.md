# Yamaha TX81Z: boot and firmware

## Firmware images

The whole program is one 64 KB ROM at IC15, which the CPU sees as two 32 KB banks at `0x8000`–`0xFFFF`, switched by
port 6 bit 3 (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymtx81z.cpp),
[raybellis/TX81Z](https://github.com/raybellis/TX81Z)). Every version was a replacement chip; Yamaha's bulletins
([copy at mgregory22.me](https://mgregory22.me/tx81z/files/TX81Z_Service_News.pdf)) say what each one fixed.

| ID | Version | Part | Date | What changed | Tag |
|---|---|---|---|---|---|
| V1 | 1.0 | ROM | 1987 | the first; its setup dump size and several checksums are wrong ([X1](https://wiki.jamtronix.com/tx81z/midi-documented/index.md#X1), [X2](https://wiki.jamtronix.com/tx81z/midi-documented/index.md#X2)) | documented (bulletin E-399) |
| V2 | 1.1 | ROM XB186003 | May 1987 | bulk-transfer fixes, notes in running status, master tune after a cassette load | documented (E-399) |
| V3 | 1.2 | ROM XB186004 | May 1987 | cassette loads of the program change table, controllers reset on entering effect 2, LFO sync in performances, micro-tuned notes with delay; 20 bytes taken from the MIDI receive buffer | documented (E-400) |
| V4 | 1.3 | ROM XB186005 | May 1987 | fixed-frequency range by parameter change; performance name case | documented (E-400) |
| V5 | 1.4 | ROM XB186006 | June 1987 | EG bias sensitivity in performance edit; a foreign parameter change moving the cursor. **The last version fitted in a socket** | documented (E-405, E-406) |
| V6 | 1.5 | EPROM XB186007 | June–July 1987 | volume no longer reset to full on a voice change in single play; the ROM socket deleted | documented (E-406, E-408) |
| V7 | 1.5 | OTP ROM XB186008, then mask ROM XB186009 | January 1988 | none: the same program in cheaper parts | documented (E-426) |
| V8 | 1.6 | ROM XB186J00 | July 1989 | five MIDI faults ([X6](https://wiki.jamtronix.com/tx81z/midi-documented/index.md#X6)); issued for servicing only | documented (E-537) |

MAME lists all seven builds, 1.0 to 1.6, each 65,536 bytes (reported:
[MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymtx81z.cpp)). Yamaha never published an image.

In the 1.6 image the first 32 KB of the file is the low half and the second the high half. Both hold code. The high
half is mostly the engine: MIDI and SysEx, voices and performances, the panel. The low half is about half code (the
self-test, note start and stop, the menu and parameter handlers, cassette, preset sending) and half data (the preset
voice and performance banks, the screen strings and the table of value-display routines). Both halves carry the same
vectors (code). Control crosses between them only through a trampoline at the same address in each half: the caller
puts a call number in RAM `0x40` and calls it; it flips port 6 bit 3, so the other half is mapped in, calls the
entry with that number in that half's jump table, flips the bit back and returns (code; the names `XROM_CALL` and
`XROM_VEC` are [raybellis/TX81Z](https://github.com/raybellis/TX81Z)'s, reported).

## Interesting strings

From 1.6 ([R1](https://wiki.jamtronix.com/tx81z/sources/index.md#R1)); curated, not every string. Both 32 KB halves run at `0x8000`–`0xFFFF`, so each address
is written as the half (low: the first 32 KB of the file; high: the second) and its CPU address ([J1](#J1),
[J3](#J3)). Some strings end in a control byte that picks a value display ([J6](#J6)); those bytes are left out here.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | high:0xF041 | version, date | V1.6  03-Feb-88 | the version and date shown by the power-on key check ([K1](#K1), [K4](#K4)) |
| W2 | high:0xC6A8 | version | * YAMAHA TX81Z * | the unit's name screen |
| W3 | low:0x80BF, high:0x80BF | status | INIT VOICE, Memory Protected, <Good morning!!> | the same block in both halves: the initial voice name, the protect warning and the greeting shown by one of the other key pairs ([K5](#K5)) |
| W4 | low:0xABFD | test mode | Test entry? | the test program's prompt ([K1](#K1), [K2](#K2)) |
| W5 | low:0x963C | test mode | HP(L), HP(R), Check LVL, IC   is NG !, ERROR MIDI!, ERROR CASS.!, Check MIDI THRU, Check LED1-4, Push Switch | the self-test's stages: output levels, a chip fault, MIDI and cassette loops, LEDs, switches ([K2](#K2), [K4](#K4)) |
| W6 | high:0xD897 | status, errors | Midi Received, Midi CSUM Error, Transmitting!!, Midi Buffer Full, Midi Data Error! | the bulk-dump messages |
| W7 | high:0xE3E1 | parameters | LM  8976PE, LM  MCRTE0, LM  MCRTE1, LM  8976S0 … LM  8976S2 | the ASCII headers of the `7E` dump formats, kept for sending and checking ([midi-documented V5](https://wiki.jamtronix.com/tx81z/midi-documented/index.md#V5), [B4 to B9](https://wiki.jamtronix.com/tx81z/midi-documented/index.md#B4)) |
| W8 | low:0x8F1D | menu | :ready?, Verify, Save, Verify Tape, Tape to INT, … Search Tape, Load Completed, PGMCNG, SYSTEM, EFFECT, MICTUN | the cassette pages and what they save |
| W9 | low:0xA849 | menu | Mem Str ?, EG Copy OP  OP ?, Feedback(OP4), LFO? … Micro Tune?, Octave ?, … Reverb Rate | the edit and utility prompts, one block |
| W10 | low:0xAEE6 | parameters | Equal, Pure(major), Pure(minor), Mean tone, Pythagorean, Werckmeister, Kirnberger, Vallotti&young, 1/4 Shift eql, 1/4 Tone, 1/8 Tone | the built-in micro-tuning scales |
| W11 | low:0xD1F9 | voices | GrandPiano, Uprt piano, Deep Grd, HonkeyTonk … Snare 2, Hand Drum, Synballs, Efem Toms | the factory voice names, 10-character fields inside the voice data the test loads into memory ([K2](#K2)) |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the reset vector of both halves points to `0x8000`; at that address each half first sets port 6 bit 3, which brings in the high half, so the half selected at reset doesn't matter. Active vectors: serial (MIDI) `0xFFF0` → `0x8023`, timer output compare `0xFFF4` → `0x800D`, IRQ1 (from the YM2414) `0xFFF8` → `0x802E`; every other vector → `0x8000` | code (1.6); that bit 3 set selects the high half inferred (the start-up code is there) |
| B2 | a greeting message is shown; it lives in battery RAM and can be changed | reported ([mgregory22.me](https://mgregory22.me/tx81z/programmer/tx81z_notes.html), [OpenAM-TX81Z](https://github.com/alanmarcero/OpenAM-TX81Z/blob/main/docs/ARCHITECTURE.md)) |
| B3 | memory protect is set on, and Combine on | documented |
| B4 | the unit comes up in play mode | documented |
| B5 | a routine lights the LEDs in turn during start-up (its place in the order not traced) | code (1.6) |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **both MASTER VOLUME keys** | shows the program version and date for a few seconds, then asks "Test Entry?"; DEC skips the test, INC starts it (K2) | no, unless INC is pressed | reported ([mgregory22.me](https://mgregory22.me/tx81z/programmer/tx81z_notes.html)); code (1.6: the key check records this pair, and later in start-up a check in the low half on that record enters the self-test, [K4](#K4)) |
| K2 | the test program (the service manual names a MASTER VOLUME key with CURSOR for test 1, and another pair for test 5; the scan is unclear) | "Test Entry?" then INC loads the factory voice data into RAM and sets MIDI to omni, channel 1; then output levels, a RAM check, cassette and MIDI loop checks (MIDI THRU sends `AA FF 00 55` repeatedly), LCD, LEDs and every switch in order | **yes: user memory is replaced by the factory data** | documented (the tests); reported (the reset: [mgregory22.me](https://mgregory22.me/tx81z/programmer/tx81z_notes.html)) |
| K4 | how the code does it | at power-on a routine in the high half reads the held keys and records which pair (RAM `0xA6`: 1, 2 or 3) and shows the version, "V1.6  03-Feb-88"; later in start-up the low half tests that record, and on 3 (both MASTER VOLUME keys) sets a step counter (RAM `0xD8`) and enters the self-test, a sequence of stages stepped by that counter and the panel keys ("Check LED1-4", "Check Lvl" among them) | as K1 and K2 | code (1.6) |
| K5 | **CURSOR with MASTER VOLUME up, or with MASTER VOLUME down** | the key check records 1 or 2, which only the version and greeting display reads: these pairs show a different version or greeting screen (one is a "good morning" greeting) and start normally. The only test gate in 1.6 checks for 3; the one other compare of that record, against 2 in the low half, is inside the wait loop of the cassette error message. The service manual names a CURSOR pair for test 1 ([K2](#K2)): in 1.6 no code enters a test from these pairs ([Q2](#Q2)) | no | code (1.6); documented (the test-1 pair) |
| K3 | **STORE** | an editor for the greeting message: CURSOR moves, DEC and INC change the character, PLAY leaves | the old greeting | reported ([mgregory22.me](https://mgregory22.me/tx81z/programmer/tx81z_notes.html)) |

## Firmware update

| ID | Route | Tag |
|---|---|---|
| U1 | **Replace the ROM at IC15.** There is no loader: nothing over MIDI or cassette writes the program | documented (the bulletins); no loader inferred |
| U2 | Up to 1.4 the ROM is in a socket; from 1.5 it is soldered, and from 1988 it is an OTP or mask ROM, so a socket has to be fitted first | documented (E-406, E-426) |
| U3 | A replacement is a 27C512-type EPROM holding the whole 64 KB, both banks in order | inferred (from the part and [MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymtx81z.cpp)'s image size); reported ([raybellis/TX81Z](https://github.com/raybellis/TX81Z): the two halves concatenated) |
| U4 | Back up first: bank I, the performances and setup by bulk dump ([B3](https://wiki.jamtronix.com/tx81z/midi-documented/index.md#B3), [B5](https://wiki.jamtronix.com/tx81z/midi-documented/index.md#B5)) or cassette; the battery RAM keeps them through a ROM change only while the cell holds | documented (the dumps); inferred (the rest) |

## Ghidra quick start

| ID | Row | What it says | Tag |
|---|---|---|---|
| J1 | Image | 1.6, 65,536 bytes, SHA-256 `ecd71519bd6d41a3b57cfdbd466133b3d30fedb933ca1acca93a5bb2d38f38de` (SHA-1 `208a72c0dc615825c442240e520a6a3c5fe860ea`, as in [MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymtx81z.cpp)). Split it in two: the second 32 KB is the high half, the first the low half; both hold code | code |
| J2 | Language | `HD6301:BE:16:default` from the community [HC11 module](https://github.com/aleph-void/AV-Ghidra-SLEIGH-Motorola-HC11/blob/ghidra-rare/GHIDRA-RARE.md) (it covers the HD6303X), raw binary loader | code |
| J3 | Memory blocks | the high half at `0x8000`–`0xFFFF`; the low half as a second program (or an overlay) at `0x8000`; CPU registers `0x0000`–`0x001F`, internal RAM `0x0040`–`0x00FF`, YM2414 `0x2000`, LCD `0x4000`/`0x4001`, battery RAM `0x6000`–`0x7FFF` ([memory map](https://wiki.jamtronix.com/tx81z/hardware/index.md#memory-map)) | code |
| J4 | Entry points | reset `0x8000`; serial (MIDI) interrupt `0x8023`; timer output compare `0x800D`; IRQ1 from the YM2414 `0x802E` (vectors `0xFFEE`–`0xFFFF`, big-endian) | code |
| J5 | Where to start | the serial interrupt `0x8023`, the SysEx dispatcher `0xCB3F` and the message handlers it reaches at `0xD18B`; the running-status byte in RAM `0x00BD`. The labels file is [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/tx81z/ghidra-labels.csv) (high half, RAM and I/O). For the low half, start from the cross-half trampoline and its jump table (`0x8264` in the high half; call number in RAM `0x40`). [raybellis/TX81Z](https://github.com/raybellis/TX81Z) names far more: its source reassembles to this image | code; reported |
| J6 | Traps | the low half's code is reached only through the cross-half jump table, so analysis from the reset vector finds almost none of it: seed it from that table's entries; both halves occupy the same addresses, so a pointer into the low half's strings looks like one into code; the display routine reads strings ended by a control byte that indexes a table of value-display routines in the low half, and bytes from `0x80` up stand for other strings | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether a build can live in one half only, with the other half left as data |
| Q2 | The service manual names a CURSOR pair for test 1 and another pair for test 5; in 1.6 only both MASTER VOLUME keys enter the test. Whether those pairs belong to another version, or name steps inside the one test, is open |
| Q3 | Whether any version checks the ROM (a checksum) at start-up |
| Q4 | Whether any pin of IC15 needs rewiring when a 27C512 EPROM replaces the OTP or mask ROM |
| Q5 | Each stage of the self-test in the code, by step number, against the service manual's list of tests |
| Q6 | The layout of each half's jump table for cross-half calls (in the high half near `0x8264`) |
