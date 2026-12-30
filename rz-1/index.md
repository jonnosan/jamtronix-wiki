# Casio RZ-1

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Casio |
| I2 | Model(s) covered | the RZ-1 Digital Sampling Rhythm Composer |
| I3 | Firmware studied | Casio's only known program, as in the MAME `rz1` set: the 4 KB mask ROM inside the µPD7811 and the 16 KB program mask ROM, both matching MAME's byte for byte ([R1, R2](https://wiki.jamtronix.com/rz-1/sources/index.md#firmware-builds-read)); the two sound ROMs were identified, not read. Read off line with Ghidra (code) |
| I4 | Units examined | none |
| I5 | Findings as of | 30 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1986 (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/rz1.cpp); [Vintage Synth Explorer](https://www.vintagesynth.com/casio/rz-1); reviewed from Apr 1986, e.g. [Electronics & Music Maker](https://www.muzines.co.uk/articles/beauty-and-the-beat/9279)) |
| I8 | Latest official firmware | not found: one mask-ROM program is known, with no version shown (reported); it is the program read here. Third-party firmware v2.0u exists ([R-Massive](https://zine.r-massive.com/casio-rz-1-custom-firmware/)) |
| I9 | Program storage | Mask ROMs: 4 KB inside the µPD7811 and 16 KB beside it at `4000` (reported: [V1](https://wiki.jamtronix.com/rz-1/boot-and-firmware/index.md#V1), [V2](https://wiki.jamtronix.com/rz-1/boot-and-firmware/index.md#V2)); the internal one was read out in 2018 through a substitute program ROM |
| I10 | Update path | none from Casio: both program parts are mask ROMs (reported: [U1](https://wiki.jamtronix.com/rz-1/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | Ghidra with the UPD78XX module of [aleph-void/Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare), not stock Ghidra (code: [quick start](https://wiki.jamtronix.com/rz-1/boot-and-firmware/index.md#ghidra-quick-start), [labels](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/rz-1/ghidra-labels.csv)); [MAME rz1](https://github.com/mamedev/mame/blob/master/src/mame/casio/rz1.cpp) runs the unit with sound, MIDI and tape (reported); [R-Massive's dump utility](https://zine.r-massive.com/casio-rz-1-midi-sysex/) and [tape encoder and decoder](https://zine.r-massive.com/casio-rz-1-mt-jack/) (reported) |
| I12 | Hazards | Fitting a program EPROM loses the samples and rhythms; back up first (reported: [U2](https://wiki.jamtronix.com/rz-1/boot-and-firmware/index.md#U2)); SysEx `7n 20` and `24` overwrite sample or rhythm memory ([U3](https://wiki.jamtronix.com/rz-1/midi-undocumented/index.md#U3)); a sample dump ending with bits 0–4 set reinitialises sample RAM at the next power-on ([F4](https://wiki.jamtronix.com/rz-1/file-formats/index.md#F4)) |
| I13 | How a custom build gets in | an EPROM in place of the 16 KB mask ROM, as [R-Massive's v2.0u](https://zine.r-massive.com/casio-rz-1-custom-firmware/) (reported: [U2](https://wiki.jamtronix.com/rz-1/boot-and-firmware/index.md#U2), [A1](https://wiki.jamtronix.com/rz-1/boot-and-firmware/index.md#A1)); the chip is desoldered and socketed, or piggy-backed; a µPD7810 swap also replaces the internal 4 KB ([U3](https://wiki.jamtronix.com/rz-1/boot-and-firmware/index.md#U3)); undone by refitting the mask ROM (inferred) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete from the owner's manual: notes with three velocity bands, clock, start/stop, continue, song select; its MIDI chart marks SysEx as sent and recognised but gives no format; the program's receiver handles the documented real-time messages (code) | [midi-documented.md](https://wiki.jamtronix.com/rz-1/midi-documented/index.md) |
| S2 | Undocumented MIDI | **a SysEx sample and rhythm dump with handshakes**, whose format Casio's owner's manual does not give, reported by [R-Massive](https://zine.r-massive.com/casio-rz-1-midi-sysex/); the program frames SysEx and sends with Casio's ID `44` (code); no remote panel over MIDI (code) | [midi-undocumented.md](https://wiki.jamtronix.com/rz-1/midi-undocumented/index.md) |
| S3 | Hardware and memory map | complete at chip and address level, reported by [MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/rz1.cpp), which emulates it with sound; the ROM placement checked in code | [hardware.md](https://wiki.jamtronix.com/rz-1/hardware/index.md) |
| S4 | Boot and firmware update | reset and vectors read in code; a RAM test at power-on (reported), with key and RAM test screens in the program (code); mask ROMs only; third-party firmware and a CPU swap; a Ghidra quick start | [boot-and-firmware.md](https://wiki.jamtronix.com/rz-1/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the sample format in ROM, RAM, on tape and over SysEx, reported; rhythm data not decoded | [file-formats.md](https://wiki.jamtronix.com/rz-1/file-formats/index.md) |
| S6 | Menu map | all seven modes from the owner's manual, with the panel drawn from its control-panel figure; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/rz-1/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Sample and rhythm memory can be dumped and loaded over SysEx**, though Casio's owner's manual gives no SysEx format (its MIDI chart only marks SysEx as sent and recognised): `F0 44 01 00 7n` with `10`/`14` to send samples or rhythms and `20`/`24` to receive, paced by `7n 31` and `7n 32` handshakes, data as nibbles. Worked out and tested by its author | reported ([R-Massive](https://zine.r-massive.com/casio-rz-1-midi-sysex/)) |
| F2 | **Holding EDIT/RECORD, DELETE, INSERT/AUTO-COMPENSATE and CHAIN/BEAT at power-on starts a RAM test**; the program holds a key test screen (`PUSH  KEY 01`) and a RAM test screen (`RAM 1** 2** 3**`), though the code that tests the keys at power-on was not traced | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/rz1.cpp)); the screens code |
| F3 | A NEC µPD7811 at 12 MHz runs a 4 KB program inside it and a 16 KB mask ROM outside; two NEC µPD934G percussion generators play 8-bit samples at 20 kHz from two 32 KB ROMs and two 8 KB battery RAMs into a 10-bit DAC | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/rz1.cpp); [R-Massive](https://zine.r-massive.com/casio-rz-1-firmware-hacking/)) |
| F4 | Third-party firmware on an EPROM in place of the program ROM adds pattern switching while playing, separate MIDI in and out channels, local off, sample reverse and OLED support; with a µPD7810 in place of the CPU, one EPROM carries both programs | reported ([R-Massive: firmware](https://zine.r-massive.com/casio-rz-1-custom-firmware/); [CPU replacement](https://zine.r-massive.com/casio-rz1-cpu-replacement/)) |
| F5 | The tape format is FSK, 2.4 kHz for 1 and 1.2 kHz for 0, about 1,800 baud, 8 bits and even parity in 128-byte blocks with a checksum; MAME reads RZ-1 tapes with its TRS-80 cassette code | reported ([R-Massive](https://zine.r-massive.com/casio-rz-1-mt-jack/); [MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/rz1.cpp)) |
| F6 | The owner's manual's note table seems to have its transmit and receive columns swapped: its pairs of notes fit the 35–64 receive range of the summary table, its single notes the 36–62 transmit range | documented (both tables); the swap inferred |
| F7 | The program starts in the CPU's internal ROM: reset jumps to `00C0`, and the interrupt vectors there jump on to `4003`, `4006`, `4009` and `400C` in the program ROM, which so sits at `4000`–`7FFF`, as [MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/rz1.cpp) maps it | code |
| F8 | One MIDI input routine (`6E03`) handles clock, start, continue and stop, as documented, and frames SysEx from `F0` to `F7` | code |
| F9 | The program holds the byte run `44 01 00` (Casio's ID and the reported header) at `5211` and `70DF`; it also holds display texts for MIDI send and receive, `MIDI DATA FULL`, `MIDI DATA ERROR!` and `MIDI=**/MT=**`, none of them among the owner's manual's screens; which state shows them was not traced | code |
| F10 | No remote panel: nothing over MIDI reads the display or presses a key | code |

Related: [TR-707](https://wiki.jamtronix.com/tr-707/index.md) and [DDD-1](https://wiki.jamtronix.com/ddd-1/index.md), drum machines of the same years; [FZ-10M](https://wiki.jamtronix.com/fz-10m/index.md), Casio's sampler, whose `F0 44 02 00 7n` header Casio documents ([V1](https://wiki.jamtronix.com/fz-10m/midi-documented/index.md#V1)) where the RZ-1's `F0 44 01 00 7n` is only reported.

## Sources

[sources.md](https://wiki.jamtronix.com/rz-1/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
