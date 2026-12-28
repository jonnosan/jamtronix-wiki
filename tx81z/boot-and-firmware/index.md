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

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the CPU starts from the reset vector of the bank selected at reset; each half carries its own vectors and bank-switch trampolines | reported ([OpenAM-TX81Z](https://github.com/alanmarcero/OpenAM-TX81Z/blob/main/docs/ARCHITECTURE.md)); the bank at reset not stated |
| B2 | a greeting message is shown; it lives in battery RAM and can be changed | reported ([mgregory22.me](https://mgregory22.me/tx81z/programmer/tx81z_notes.html), [OpenAM-TX81Z](https://github.com/alanmarcero/OpenAM-TX81Z/blob/main/docs/ARCHITECTURE.md)) |
| B3 | memory protect is set on, and Combine on | documented |
| B4 | the unit comes up in play mode | documented |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **both MASTER VOLUME keys** | shows the program version and date for a few seconds, then asks "Test Entry?"; DEC skips the test, INC starts it (K2) | no, unless INC is pressed | reported ([mgregory22.me](https://mgregory22.me/tx81z/programmer/tx81z_notes.html)) |
| K2 | the test program (the service manual names a MASTER VOLUME key with CURSOR for test 1, and another pair for test 5; the scan is unclear) | "Test Entry?" then INC loads the factory voice data into RAM and sets MIDI to omni, channel 1; then output levels, a RAM check, cassette and MIDI loop checks (MIDI THRU sends `AA FF 00 55` repeatedly), LCD, LEDs and every switch in order | **yes: user memory is replaced by the factory data** | documented (the tests); reported (the reset: [mgregory22.me](https://mgregory22.me/tx81z/programmer/tx81z_notes.html)) |
| K3 | **STORE** | an editor for the greeting message: CURSOR moves, DEC and INC change the character, PLAY leaves | the old greeting | reported ([mgregory22.me](https://mgregory22.me/tx81z/programmer/tx81z_notes.html)) |

## Firmware update

| ID | Route | Tag |
|---|---|---|
| U1 | **Replace the ROM at IC15.** There is no loader: nothing over MIDI or cassette writes the program | documented (the bulletins); no loader inferred |
| U2 | Up to 1.4 the ROM is in a socket; from 1.5 it is soldered, and from 1988 it is an OTP or mask ROM, so a socket has to be fitted first | documented (E-406, E-426) |
| U3 | A replacement is a 27C512-type EPROM holding the whole 64 KB, both banks in order | inferred (from the part and [MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymtx81z.cpp)'s image size); reported ([raybellis/TX81Z](https://github.com/raybellis/TX81Z): the two halves concatenated) |
| U4 | Back up first: bank I, the performances and setup by bulk dump ([B3](https://wiki.jamtronix.com/tx81z/midi-documented/index.md#B3), [B5](https://wiki.jamtronix.com/tx81z/midi-documented/index.md#B5)) or cassette; the battery RAM keeps them through a ROM change only while the cell holds | documented (the dumps); inferred (the rest) |

## Open questions

| ID | Question |
|---|---|
| Q1 | Which bank is selected at reset, and whether a build can live in one bank only |
| Q2 | The exact key pairs that start the test program at test 1 and at test 5 |
| Q3 | Whether any version checks the ROM (a checksum) at start-up |
| Q4 | Whether any pin of IC15 needs rewiring when a 27C512 EPROM replaces the OTP or mask ROM |
