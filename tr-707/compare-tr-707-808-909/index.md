# Roland TR-707, TR-808 and TR-909 compared

How far apart are Roland's three best-known 1980s drum machines inside? This page sets the three firmware reads
side by side: the TR-808 ([../tr-808/](https://wiki.jamtronix.com/tr-808/index.md)), the TR-909 ([../tr-909/](https://wiki.jamtronix.com/tr-909/index.md)) and the TR-707
([README.md](https://wiki.jamtronix.com/tr-707/index.md)). Each machine's folder holds the evidence: addresses, document pages and links. The TR-8,
which models these machines in software, has its own folder ([../tr-8/](https://wiki.jamtronix.com/tr-8/index.md)) and a section of its own at the
end. Cyclone's TT-606 clone runs firmware of its own, not Roland's, and is in [../tt606/](https://wiki.jamtronix.com/tt606/index.md).

All three were read off line, from Roland's documents and the firmware images, on 16 Dec 2026. **Nothing on this page
was tried on a real TR-707, TR-808 or TR-909.**

## How to read this page

- **Columns** run oldest first: 808, 909, 707.
- **Where to find the evidence.** Each section names the file in each folder that holds the detail behind its rows.
- **Provenance tags** follow the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance) and are taken over from each machine's
  folder: [documented], [code], [inferred], [reported]. Nothing here was tried on a unit. The TR-808 read also ran the
  stock 808 program on an emulator of the 808's main board built for this read; its results are tagged
  **[inferred: run on an emulator of the board]**, since an emulator is only as good as its model of the board.
- **Comparisons are inferences.** Where this page says two machines share a design or a habit, that is
  **[inferred]** from two separate code reads, even when each side is [code]. No Roland document states the
  lineage.
- Document short names: **SN** = the machine's service notes, **OM** = its owner's manual (details in each folder's
  `sources.md`).

## A. Hardware generation

Evidence: [../tr-808/hardware.md](https://wiki.jamtronix.com/tr-808/hardware/index.md), [../tr-909/hardware.md](https://wiki.jamtronix.com/tr-909/hardware/index.md),
[hardware.md](https://wiki.jamtronix.com/tr-707/hardware/index.md).

| ID | Item | [TR-808](https://wiki.jamtronix.com/tr-808/index.md) | [TR-909](https://wiki.jamtronix.com/tr-909/index.md) | [TR-707](https://wiki.jamtronix.com/tr-707/index.md) |
|---|---|---|---|---|
| A1 | Dates in the documents | service notes, 1st edition, 15 Jun 1981 [documented]; the launch year usually given (1980) was not checked here | owner's manual Dec 1983, service notes 15 Jun 1984, the v4.0 service bulletin Feb 1985 [documented] | service notes (TR-707/727), 1st edition, Jul 1985 [documented] |
| A2 | CPU | NEC µPD650C-085, a **4-bit** µCOM-43 with its program in its own mask ROM [documented: SN p.3] | NEC µPD7811 run ROM-less as an **8-bit** µPD7810 (both mode pins high) [documented: SN p.2, p.8] | Hitachi HD6303X, an **8-bit** 6801-family CPU with no on-chip ROM [documented: SN p.4] |
| A3 | Clock | 500 kHz (2 µs per clock) [documented: SN p.8, p.14]; about 8 µs per instruction cycle, assuming four clocks per machine cycle [inferred] | 12 MHz crystal [documented: SN p.2] | 4 MHz crystal, E = 1 MHz [documented: SN p.4] |
| A4 | Program ROM | 2 KB, inside the CPU [documented] | 8 KB EPROM or mask ROM [documented: SN p.2] | 16 KB EPROM or mask ROM, mirrored in the top 32 KB [documented: SN p.3; the mirror reported by [MAME's `roland_tr707.cpp`](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp)] |
| A5 | Pattern RAM (battery) | four 1K × 4 static RAMs = 4,096 nibbles (2 KB), on three 1.5 V cells [documented: SN p.4] | 8 KB SRAM holding two 4 KB banks, on two AA cells [documented: SN p.2] | 4 KB (two 2 KB chips), on two AA cells [documented: SN p.13; OM p.5] |
| A6 | The CPU's own RAM | 96 × 4 bits [documented] | 256 bytes (FF00-FFFF) [code] | 192 bytes [code] |
| A7 | Custom or special chips | none digital: an MC14051 decoder and CMOS gates [documented] | none custom: 74LS138 decoders, HD14174 latches with resistor-array DACs [documented] | an **RD63H114 gate array** (eight 13-bit sample address counters) and an HD61602 LCD driver [documented: SN p.6, p.3] |
| A8 | Voices | **all analogue**: 11 channels, 16 sounds through 5 voice switches [documented] | **hybrid**: BD, SD, three toms, RS and HC analogue; closed and open hi-hat, crash and ride **6-bit PCM** from three 32 KB ROMs, through analogue VCAs [documented: SN p.4-5] | **all PCM**: 15 voices; 8-bit for the 12 drum sounds (two 32 KB ROMs through one multiplexed DAC and eight sample-and-holds), **6-bit** for crash and ride (one ROM and DAC each) [documented: SN p.5-8] |
| A9 | Accent hardware | one common trigger whose **height** is the accent, for every voice in the step [documented] | **eight 6-bit accent DACs**, one per voice or voice pair [documented: SN p.4-5] | **one 6-bit accent DAC for all voices** [code] |
| A10 | Display | step LEDs and two RC-averaged lamps [documented] | step LEDs and a 3-digit 7-segment display [documented] | an LCD step grid (10 × 16) with 3 digits [code] |
| A11 | Tempo source | analogue oscillator, 40-300 BPM [documented] | **digital**: a timer period computed from the tempo pot's A/D value, 36.39-290.02 BPM [code] | analogue oscillator, timed by the CPU's input capture, 38-250 BPM [documented + code] |

The same family: Roland's **TR-606** runs on the 808's CPU family (µPD650C-128) [reported:
[Zoë Blade's µPD650 notes](https://notebook.zoeblade.com/UPD650.html)], and its program image shares the 808's
interrupt scheme, factory loader and unreached tail (G2, G6 below) [code; the 606 image was read, not run]. The
**TR-8** is two Roland ESC2 processors with SDRAM and a 4 MB flash, all voices modelled in DSP [reported:
[a 2015 teardown](https://synth-diy.org/pipermail/synth-diy/2015-June/149151.html); see [../tr-8/](https://wiki.jamtronix.com/tr-8/index.md)].

## B. Memory map style

Evidence: the memory maps in [../tr-808/hardware.md](https://wiki.jamtronix.com/tr-808/hardware/index.md),
[../tr-909/hardware.md](https://wiki.jamtronix.com/tr-909/hardware/index.md) and [hardware.md](https://wiki.jamtronix.com/tr-707/hardware/index.md).

| ID | Item | [TR-808](https://wiki.jamtronix.com/tr-808/index.md) | [TR-909](https://wiki.jamtronix.com/tr-909/index.md) | [TR-707](https://wiki.jamtronix.com/tr-707/index.md) |
|---|---|---|---|---|
| B1 | Bus | **no address bus**: the RAM chips hang off CPU ports, and the address lines are time-shared with the instrument data [documented: SN p.3, p.8] | a 64 KB bus that a 74LS138 cuts into **8 KB blocks**: ROM 0000, RAM 2000, I/O 4000, cartridge 6000 [documented: SN p.8] | a 64 KB bus in **4 KB blocks**: keys 0800, LCD 1000, RAM 2000, cartridge 3000, LEDs 4000, accent 5000, triggers 6000, voice select 7000, ROM 8000 [code; the block map as given by [MAME's `roland_tr707.cpp`](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp), reported] |
| B2 | Battery RAM address | port-addressed nibbles: chip, then A9-A0 [code] | 2000-2FFF (Bank I), 3000-3FFF (Bank II) [documented] | **2000-2FFF** [documented] |
| B3 | Cartridge window | none | 6000-7FFF, two banks [code] | 3000-3FFF, one bank at a time; the bank is chosen by address lines on a trigger write [code] |
| B4 | How a voice is fired | write the step's 12 bits to the ports and pulse one line for one instruction; a one-shot stretches it to about 1 ms [code + documented] | write an image in on-chip RAM; the panel scan copies it to the latches at 4001-400A with one block move [code] | **the data is in the address**: a write to 6000 plus a bit mask fires the voices, and the data byte is ignored [code] |
| B5 | Where the work happens | a slot-dispatched 1.9 ms interrupt (panel, sync lines); everything else in the main loop [code] | an A/D interrupt every 192 µs [reported: [lemus](https://github.com/lemus-dev/lemus/tree/808eb8c4a17daa7f8b06089e2448f827dd687f2c/machines/tr909) and [MAME's `roland_tr909.cpp`](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr909.cpp)], with the panel and voice scan on every 10th, and a serial interrupt for MIDI [code] | a 0.7 ms timer tick in four phases (fire triggers; sync and cartridge; release; parse MIDI), an input-capture interrupt per tempo clock, a serial interrupt [code] |

## C. Sequencer data model

Evidence: [../tr-808/file-formats.md](https://wiki.jamtronix.com/tr-808/file-formats/index.md), [../tr-909/file-formats.md](https://wiki.jamtronix.com/tr-909/file-formats/index.md),
[file-formats.md](https://wiki.jamtronix.com/tr-707/file-formats/index.md).

| ID | Item | [TR-808](https://wiki.jamtronix.com/tr-808/index.md) | [TR-909](https://wiki.jamtronix.com/tr-909/index.md) | [TR-707](https://wiki.jamtronix.com/tr-707/index.md) |
|---|---|---|---|---|
| C1 | Patterns | 12 BASIC and 4 INTRO/FILL IN rhythms, each with variations A and B (Roland counts 32) [documented + code] | 3 groups × 16 per bank, 2 banks (48 per bank, 96 in all) [documented] | 4 groups × 16 = 64 [code] |
| C2 | Steps per pattern | 1-16 in each of two parts (1ST and 2ND), so up to 32 [documented + code] | 1-16 [documented + code] | 1-16 [code] |
| C3 | Scale (step length) | PRE SCALE 1-4 = 8, 4, 6 or 3 tempo clocks per step (8th triplet, 16th triplet, 16th, 32nd) [code] | 16th, 32nd, 8th triplet, 16th triplet = 12, 6, 16, 8 ticks at 48 ppqn [code] | 16th, 32nd, 8th triplet, 16th triplet = 6, 3, 8, 4 clocks at 24 ppqn [code] |
| C4 | Accent | one AC bit per step (a row of its own), level from the AC LEVEL knob [code + documented] | **per voice** for BD, SD, the toms and the closed hat (a normal bit and an accent bit), plus a **TOTAL ACCENT** bit per step scaled by its knob [code] | one 2-bit accent per step (none / weak / strong), for all voices; level from the knob [code] |
| C5 | Flam | none [documented] | BD, SD, LT, MT, HT; stored as **both bits set**; 8 intervals per pattern; independent of tempo, about 15-50 ms [code + inferred]; 20-49 ms measured on a unit by [lemus](https://github.com/lemus-dev/lemus/tree/808eb8c4a17daa7f8b06089e2448f827dd687f2c/machines/tr909) [reported] | SD and the toms; stored as **both planes set**; 4 intervals per pattern, 19.6, 28, 39.2 and 53.2 ms; independent of tempo [code] |
| C6 | Shuffle | none [documented] | per pattern, 7 settings, 16th and 32nd scales only; even steps 12 + s ticks, odd 12 − s [code], so 50-75 % on 16ths [inferred: arithmetic] | per pattern, off and 4 amounts, 16th and 32nd scales only; odd steps delayed 1-4 clocks, so 58, 67, 75, 83 % on 16ths. **Timing only**, where the owner's manual describes a change of level [code] |
| C7 | How a step is stored | 12 bits across three 4-bit RAM chips, one bit per instrument row plus AC; the address is rhythm, step, part, variation [code] | 2 bytes of voice bits (2 bits per drum, 1 per RS, HC and each cymbal, 2 for the hat), 2 bytes of EXT INST note bits, and an accent pair kept in the track area [code] | 2 "plane" bytes (a bit per trigger line; plane 1 = the pair's second sound; both = flam) plus a nibble (accent, crash, ride) [code] |
| C8 | Pattern header | step counts and pre-scale in RAM chip 3, copied into CPU RAM at reset [code] | 2 bytes: chained, scale, last step; flam and shuffle [code] | 2 attribute bytes: last step, scale, chained; flam and shuffle [code] |
| C9 | Tracks / songs | 12 tracks × 64 measures (768); one nibble per measure, the rhythm number only (no variation) [code] | 4 tracks per bank sharing **896** measures, one byte each (pattern and group), contiguous; a tempo memory per track [code] | 4 tracks sharing **998** bars, one byte each (the pattern), contiguous; tempo not stored [code] |
| C10 | Validity check at boot | none: the step counts are copied, nothing is checked [code] | track ends clamped; an interrupted track edit is finished from a flag; no checksum [code] | the magic word 707A plus the track ends; on failure the MIDI settings are reset; no checksum [code] |

## D. Timing

Evidence: the timing sections of [../tr-808/hardware.md](https://wiki.jamtronix.com/tr-808/hardware/index.md),
[../tr-909/hardware.md](https://wiki.jamtronix.com/tr-909/hardware/index.md) and [hardware.md](https://wiki.jamtronix.com/tr-707/hardware/index.md).

| ID | Item | [TR-808](https://wiki.jamtronix.com/tr-808/index.md) | [TR-909](https://wiki.jamtronix.com/tr-909/index.md) | [TR-707](https://wiki.jamtronix.com/tr-707/index.md) |
|---|---|---|---|---|
| D1 | Internal resolution | **24 ppqn**: the analogue tempo clock's edges are counted [documented + code] | **48 ppqn** [code] | **24 ppqn** [code] |
| D2 | Service grid | a 1.9 ms interrupt: the sync lines every 1.9 ms, each key column every 7.6 ms [code] | a 1.92 ms panel and voice scan (the 192 µs A/D period, [reported: [lemus](https://github.com/lemus-dev/lemus/tree/808eb8c4a17daa7f8b06089e2448f827dd687f2c/machines/tr909)], × 10 [code]) | a 0.7 ms tick, a 2.8 ms full cycle, one key row per cycle [code] |
| D3 | When a hit sounds | the main loop needs one clock sample after a low one, then about 1.1-1.2 ms of work: **1.1-3.1 ms after the clock edge, mean 2.1 ms** [code; inferred: run on an emulator of the board]. [Tubbutec's timing write-up](https://tubbutec.de/blog/tr-808-timing-groove-and-jitter/) reports 2.9 ms plus 1.9 ms of jitter, measured on a unit [reported]; the code samples once, not twice, so two readings fit (an open question in [../tr-808/](https://wiki.jamtronix.com/tr-808/index.md)) | triggers go out on the scan, BD/SD/LT/MT and the other six voices on **alternate** scans [code], so a hit waits for its group's scan, up to about 3.8 ms [inferred] | built at the clock edge and fired at the next phase 0 of the free-running tick: **0-2.8 ms after the clock** [code]; the spread [inferred] |
| D4 | Trigger pulse | about 16 µs from the CPU, stretched to about 1 ms by a one-shot [code + documented] | one scan, about 1.92 ms [code] | 1.4 ms [code] |
| D5 | MIDI note in to sound | no MIDI | sets the trigger bit at once; out on its group's next scan [code]; the delay [inferred] | parsed every 2.8 ms, fired at the next phase 0: about 0.7-5.6 ms [inferred] |
| D6 | Flam timer | none | counted in group-B scans, so independent of tempo [code] | counted in 2.8 ms cycles, so independent of tempo [code] |

**Common to all three** [inferred from D2 and D3]: a hit lands on a free-running service grid of about 2-3 ms that has
nothing to do with the tempo, so each machine has a small built-in timing spread. Roland's TR-606 goes further and
raises its trigger inside its 1.9 ms interrupt [code; the 606 image was read, not run].

## E. Sync and MIDI

Evidence: [../tr-808/midi-documented.md](https://wiki.jamtronix.com/tr-808/midi-documented/index.md),
[../tr-909/midi-documented.md](https://wiki.jamtronix.com/tr-909/midi-documented/index.md), [../tr-909/midi-undocumented.md](https://wiki.jamtronix.com/tr-909/midi-undocumented/index.md),
[midi-documented.md](https://wiki.jamtronix.com/tr-707/midi-documented/index.md), [midi-undocumented.md](https://wiki.jamtronix.com/tr-707/midi-undocumented/index.md).

| ID | Item | [TR-808](https://wiki.jamtronix.com/tr-808/index.md) | [TR-909](https://wiki.jamtronix.com/tr-909/index.md) | [TR-707](https://wiki.jamtronix.com/tr-707/index.md) |
|---|---|---|---|---|
| E1 | DIN sync | **in or out** (a rear switch); 5 pins: start/stop and clock, and also reset-and-start and fill-in on pins 4 and 5, where the owner's manual lists only pins 1-3 [documented: SN p.8 + code] | **in only**; the clock on INT1, 24 ppqn [inferred], each clock = two internal ticks [code] | **in and out**; out only in internal sync; 24 ppqn [code] |
| E2 | Tape sync (FSK) | none | out and in: **1,202 / 2,404 Hz**, one change per tick [code] | out and in: **1,196 / 2,392 Hz** [code; the frequencies inferred from E = 1 MHz] |
| E3 | Trigger out | CB, CP and AC jacks, +15 V, 20 ms [documented] | RS, +14 V, 20 ms [documented] | RS, about 20 ms; also fires on the tap-write guide click [code] |
| E4 | MIDI ports | none on a stock unit [documented + code] | 1 in, 2 out [documented] | 1 in, 1 out [documented] |
| E5 | Channels | — | receive 10 (omni), send 11; **reset at every power-on** [code] | one channel for both, default 10; **kept in battery RAM** with OMNI and the note map [code] |
| E6 | Notes in | — | fixed, 35-51; velocity halved into the voice's accent DAC [code] | a **user map** over 35-98 (the factory map is below); velocity halved into the shared accent DAC; only in Track Play, and **a note becomes a press of main key n** [code] |
| E7 | Notes out | — | EXT INST mode: 16 extra step rows per pattern sent as notes 36-51, velocity 64-95 (the maximum [inferred]; the documents give 96); the 909's own voices keep playing [code] | transmit-notes mode: the pattern goes out as notes (table A or B) and **the internal voices go silent**; velocity 40-112, 118 on a flam, where the chart gives 124 [code] |
| E8 | Mode CCs (omni and the like) | — | 7C-7F; 7C, 7D and 7F only with value 0, and **only on exactly the receive channel** [code] | 7C and 7D only; value 0; **only on the basic channel, even in OMNI, and only in Track Play** [code] |
| E9 | Real time out | — | F8 FA FB FC; **F8 also while stopped** [code] | F8 FA FB FC; **F8 also while stopped** (while the oscillator runs) [code] |
| E10 | Real time in | — | F8 only in MIDI sync; each F8 = two ticks (48 ppqn) [code]; FF: v1.0 reboots, v4.0 ignores it [code] | F8 FA FB FC only in MIDI sync; each F8 = one tick [code] |
| E11 | Song position / select | — | SPP honoured to the 16th, inside a measure too; Song Select 0-7 = the Bank I and II tracks [documented + code] | SPP honoured below bar resolution; Song Select 0-3 [code] |
| E12 | Thru | — | a **software merge of everything**: every channel message, and SysEx, which the service notes say is not passed [code] | only real-time bytes, only in MIDI sync [code] |
| E13 | SysEx | none | the bank dump: `F0 41` plus opcodes 50-55, 70 and 71; format byte **01**; 16 blocks of 256 bytes [code + documented] | the **same opcode set**; format byte **02**; 15 blocks of 256 bytes (the MIDI settings page is left out) [code + documented] |
| E14 | SysEx details both share | — | no device or model ID; each byte sent as two nibbles, low first; checksum (−sum) & 7F; blocks accepted **singly and in any order**, and written **as they arrive** [code] | the same four points [code] |
| E15 | SysEx details that differ | — | a dump includes the **cartridge** when the 909 is playing from it; the load mode **stays open** after the handshake; a transfer runs inside the serial interrupt and a key aborts it [code] | a request **always dumps internal RAM**; a load is refused while a cartridge bank is selected; **no timeouts**, so a lone request freezes the panel [code] |

**The MIDI drum note map.** The 707's factory receive map (35/36 BD, 37 RS, 38/40 SD, 39 HC, 41/43 LT, 42/44 CH,
45/47 MT, 46 OH, 48/50 HT, 49 crash, 51 ride, 54 tambourine, 56 cowbell) [code] contains the 909's fixed receive
notes [documented] and every note the TR-8 sends with the 7X7 expansion [documented; see
[../tr-8/midi-documented.md](https://wiki.jamtronix.com/tr-8/midi-documented/index.md)]. The same numbers are the General MIDI drum map's for those
instruments [inferred; the GM map was not read from a document here]. One consequence [inferred]: a TR-8 kick
(note 36) plays the 707's **BD2**, not BD1 (35). Two cautions: a 707 plays received notes only in Track Play, and
the map is user-editable and kept in battery RAM, so a unit's map may no longer be the factory one [code].

**Will a 909 dump load into a 707?** No, by the 707's code: it insists on format byte 02 [code], and the 909 sends
01 [code]. Whether a 909 would take a 707's blocks was not read (Q1). Even if a load were accepted, the two banks
are laid out differently (C7-C9), so the result would be garbage [inferred].

## F. Storage

Evidence: [../tr-808/file-formats.md](https://wiki.jamtronix.com/tr-808/file-formats/index.md), [../tr-909/file-formats.md](https://wiki.jamtronix.com/tr-909/file-formats/index.md),
[file-formats.md](https://wiki.jamtronix.com/tr-707/file-formats/index.md).

| ID | Item | [TR-808](https://wiki.jamtronix.com/tr-808/index.md) | [TR-909](https://wiki.jamtronix.com/tr-909/index.md) | [TR-707](https://wiki.jamtronix.com/tr-707/index.md) |
|---|---|---|---|---|
| F1 | Battery RAM | yes, the only store [documented] | yes, two banks [documented] | yes [documented] |
| F2 | Tape | none [documented + code] | SAVE / VERIFY / LOAD: a 500 µs cell = 1, 125 µs = 0; a 6 s pilot; 6.7-18.9 s of data depending on content; always a RAM bank [code; the durations inferred by computation] | SAVE / LOAD / VERIFY: FSK at the tape-sync frequencies, about 598 bit/s, a 6.85 s pilot, about 71 s in all; always internal RAM [code] |
| F3 | Cartridge (M-64C, 8 KB) | none | two banks, **played in place**; SAVE verifies all 4,096 bytes, LOAD does not [code] | two banks (2 and 3), **played and edited in place**; no verify, no checksum, the protect switch not sensed [code] |
| F4 | SysEx | none [documented] | the bank dump (E13) [code + documented] | the bank dump (E13) [code + documented] |
| F5 | Cartridges across models | — | the same M-64C fits both [documented]; but a 909 bank (4,096 bytes) and a 707 bank (3,840 bytes) are laid out differently, so **a cartridge written by one model is not usable on the other** [inferred from C7-C9] | as for the 909 |

## G. Service and test modes

Evidence: [../tr-808/boot-and-firmware.md](https://wiki.jamtronix.com/tr-808/boot-and-firmware/index.md),
[../tr-909/boot-and-firmware.md](https://wiki.jamtronix.com/tr-909/boot-and-firmware/index.md), [boot-and-firmware.md](https://wiki.jamtronix.com/tr-707/boot-and-firmware/index.md).

| ID | Item | [TR-808](https://wiki.jamtronix.com/tr-808/index.md) | [TR-909](https://wiki.jamtronix.com/tr-909/index.md) | [TR-707](https://wiki.jamtronix.com/tr-707/index.md) |
|---|---|---|---|---|
| G1 | Panel test mode | **none** [code] | **none** [code + documented] | **yes, documented**: hold PATTERN CLEAR + INST SELECT at power-on (an LED walk, all on, a key and accent check, accent trim); no exit but power-off; changes nothing [code + documented: SN p.8] |
| G2 | Hidden boot path fed from outside (data or code) | a **factory RAM loader** (data, not code): with a fixture holding one CPU input high at reset, the CPU writes all 4,096 RAM nibbles from the sync lines and halts; undocumented; the TR-606 has the same loader [code; inferred: run on an emulator of the board] | a **test-cartridge hook**: a **ROM** cartridge signed `96 69` at 7FFE is called at reset; undocumented [code] | **cartridge boot**: the test-mode keys **with a cartridge in** jump to code in the cartridge RAM at 3000; undocumented [code] |
| G3 | Factory data restore | none (the loader above needs a fixture) | TRACK 1 + PATTERN 1 at power-on [documented]; **does nothing on v4.0** (the loader is a bare return) [code] | TRACK + GROUP A at power-on restores the demo [documented]; it **keeps the MIDI settings** (undocumented) [code] |
| G4 | Other power-on keys | none [code] | TRACK 1 = a **blinking** version LED (step 1 on v1.0, step 4 on v4.0) [code] | none [code] |
| G5 | Reboot over MIDI | no MIDI | **v1.0 only**: System Reset (FF) reboots [code] | none; there is no soft reboot anywhere [code] |
| G6 | Unreached code | a 49-byte tail that reads like a chip test, identical in the TR-606 [code]; its purpose [inferred] | — | a dead timer handler and a few dead fragments, none a hidden mode [code] |

The TR-8 has power-on service entries (one of them the updater), a test-mode parameter screen and a boot RAM test
[code; see [../tr-8/boot-and-firmware.md](https://wiki.jamtronix.com/tr-8/boot-and-firmware/index.md)].

## H. Remote panel and other undocumented behaviour

Evidence: [../tr-808/midi-undocumented.md](https://wiki.jamtronix.com/tr-808/midi-undocumented/index.md),
[../tr-909/midi-undocumented.md](https://wiki.jamtronix.com/tr-909/midi-undocumented/index.md), [midi-undocumented.md](https://wiki.jamtronix.com/tr-707/midi-undocumented/index.md).

| ID | Item | [TR-808](https://wiki.jamtronix.com/tr-808/index.md) | [TR-909](https://wiki.jamtronix.com/tr-909/index.md) | [TR-707](https://wiki.jamtronix.com/tr-707/index.md) |
|---|---|---|---|---|
| H1 | Read the screen | **absent** [code] | **absent** [code] | **absent** [code] |
| H2 | Inject a key | **absent**; only the four sync and pedal lines [code] | **absent**; FA, FB and FC only post transport requests [code] | **partial**: a MIDI note is a press of main key 1-16, in Track Play only [code] |
| H3 | Where the code contradicts Roland's documents | the trigger pulse never runs while stopped, where the service notes say it does; the service notes' interrupt timings fit no single clock; a TAP in beat 1 starts the fill at beat 2 [code] | v4.0 ignores System Reset; SysEx is passed through; an A/D input listed as unused is the cartridge sense; the factory reload is a no-op on v4.0; total accent can be written in tap write; START and STOP/CONT work in MIDI and DIN sync [code] | the receive table's `F0 41 42` is a misprint for 52; the top velocity is 112 (118 on a flam), not 124; shuffle changes timing, not level; OMNI and note assignment only from Track Play [code] |
| H4 | Other undocumented behaviour (a selection) | one step write per step; fills of one beat or less never end; PLAY runs the compose code; CLEAR of variation B arms the intro; DIN pin 4 is a level-held measure reset [code; inferred: run on an emulator of the board] | the cartridge can be dumped over SysEx; blocks load in any order and the load mode stays open; SCALE clears shuffle; EXT notes are skipped while thru is busy [code] | a random-access block load, written before the checksum is checked; a lone request freezes the unit; START/STOP is dead in DIN or MIDI sync; stop in tape sync reverts to internal sync; a real-time soft thru [code] |

The TR-8's chart says it has no SysEx; its firmware answers an Identity Request and has an undocumented channel
into the audio DSP's memory and a host-sync message [code; see [../tr-8/midi-undocumented.md](https://wiki.jamtronix.com/tr-8/midi-undocumented/index.md)].

## J. Firmware revisions

Evidence: [../tr-808/boot-and-firmware.md](https://wiki.jamtronix.com/tr-808/boot-and-firmware/index.md),
[../tr-909/boot-and-firmware.md](https://wiki.jamtronix.com/tr-909/boot-and-firmware/index.md), [boot-and-firmware.md](https://wiki.jamtronix.com/tr-707/boot-and-firmware/index.md); the
builds' sizes and SHA-256 are in each folder's `sources.md`.

| ID | Item | [TR-808](https://wiki.jamtronix.com/tr-808/index.md) | [TR-909](https://wiki.jamtronix.com/tr-909/index.md) | [TR-707](https://wiki.jamtronix.com/tr-707/index.md) |
|---|---|---|---|---|
| J1 | Versions in the documents | one mask code (-085), with no change listed [documented] | Revision 0, Ver. 1, a Ver. 2 described, then **v4.0** (service bulletin 100236, Feb 1985) [documented] | Ver. 0, Ver. 1 and Ver. 2: a 27128 EPROM for Ver. 0 or 1, mask ROM HN613128PE95 for Ver. 1, HN613128PG24 for Ver. 2 [documented: SN p.3] |
| J2 | Builds read | the one known dump; [MAME's `roland_tr808.cpp`](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr808.cpp) lists it as `d650c-085.ic4` (2,048 bytes) [code] | v1.0 and v4.0 (8,192 bytes each) [code] | a Ver. 0 dump shared on a public archive; the unlabelled image in [MAME's `roland_tr707.cpp`](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp) (Ver. 2 or later [inferred], not confirmed); and TR-727 v1.0 [code] |
| J3 | What the revisions fixed | — | MIDI clock and transport: F8 just after Start, STOP then CONTINUE; ticks counted instead of flagged; a **second transmit slot for real-time bytes** [code] | MIDI clock and transport: a step-end test that could run away (Ver. 0); STOP deferred during a clock tick; **master F8 given its own transmit slot** [code] |
| J4 | Aftermarket | replacement CPUs with MIDI ([SuperOS-808](https://github.com/bjornlustic/SuperOS-808), [Tubbutec TR-8oh8](https://tubbutec.de/tr-8oh8/), [RE-CPU](https://github.com/sunflowr/recpu)) and a MIDI retrofit ([Kenton](https://kentonuk.com/product/roland-tr-808-midi-retrofit-kit/)) [reported] | a new board with its own firmware that keeps v1.0 and v4.0 selectable ([Addictive Instruments Revolution 909](https://addictiveinstruments.fr/en/kits/1-revolution909.html)) [reported] | expansion boards with extra sound banks ([HKA Design](https://hkadesign.org.uk/tr707expansion.html)) [reported] |

The TR-8 read is of system program v1.61 ([../tr-8/](https://wiki.jamtronix.com/tr-8/index.md)).

## K. What the TR-8 reproduces

The TR-8 models the sounds of the 808 and 909, and with the 7X7 expansion those of the 707, 727 and 606
([../tr-8/README.md](https://wiki.jamtronix.com/tr-8/index.md)). Its sequencer is its own design. The TR-8 facts below are from the public
read [yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re), much of it checked on a unit there, and from
Roland's TR-8 documents as restated in [../tr-8/midi-documented.md](https://wiki.jamtronix.com/tr-8/midi-documented/index.md).

| ID | Feature | TR-8 | Against the originals |
|---|---|---|---|
| K1 | Steps, variations | up to 16 steps; variations A and B, and A+B alternating [reported: [yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re)] | the A/B variations and the A+B alternation are the 808's; there are no 1ST/2ND parts, so no 32-step pattern as on the 808 (C2) [inferred] |
| K2 | Scale | the same four (16th, 32nd, 8th triplet, 16th triplet) at **24 ticks per quarter: 6, 3, 8, 4 per step** [reported: [yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re), checked on a unit there] | identical to the 707's table (C3); the 909 uses 48 ppqn; the 808 has the same four note values [inferred] |
| K3 | Accent | a global accent row with a level, plus per-instrument accent masks and a weak accent [reported: [yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re)] | covers both the 808's and 707's per-step accent and the 909's per-voice accent: a mix, not a copy of one machine (C4) [inferred] |
| K4 | Flam | per-instrument flam masks [reported: [yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re)] | the 808 has none; the 909 and 707 have fixed per-pattern intervals counted on the scan grid (D6). How the TR-8 times its flam was not read |
| K5 | Shuffle | one setting (CC 9) [documented], 0-100 [reported: [yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re)]; flam and shuffle hits go through a delay queue [reported: [yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re)] | the 808 has none; the 909 and 707 move whole steps by clock ticks (C6). A queue suggests finer steps than a tick [inferred] |
| K6 | MIDI clock in | each F8 is one tick [reported: [yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re), checked on a unit there]; **no Song Position Pointer** [documented] | like the 707 (one tick per F8), unlike the 909 (two); the 909 and 707 both honour SPP (E10, E11 above) |
| K7 | Thru | echoes everything it receives, SysEx included [reported: [yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re), checked on a unit there] | like the 909's software merge, not the 707's real-time-only echo (E12) |
| K8 | Sync | MIDI over DIN and USB only [documented] | no DIN sync, tape sync or trigger out (E1-E3) |
| K9 | Storage | kits and patterns as `.PRM` files over USB mass storage [documented; see [../tr-8/file-formats.md](https://wiki.jamtronix.com/tr-8/file-formats/index.md)] | the originals keep battery RAM, tape, cartridge and (909, 707) the SysEx bank dump (F1-F4) |

## How much difference

**Short answer: the 808 is a different machine; the 909 and 707 are close relatives.**

**What is genuinely different.**

- **How the sound is made.** The 808 is all analogue, the 909 is analogue drums with sampled hats and cymbals, and
  the 707 is all samples (A8). That is the big audible difference. The 707's owner's manual describes no tune or
  decay control [documented], so its voices are fixed recordings; the TR-8 has tune and decay controls for every
  instrument [documented; see [../tr-8/midi-documented.md](https://wiki.jamtronix.com/tr-8/midi-documented/index.md)], so its 707 sounds can be
  tuned and shortened too [inferred].
- **The 808 is a generation older inside.** A 4-bit CPU with a 2 KB program, no address bus, no MIDI, no tape, no
  cartridge, no data port (A2, B1, F1-F4). Its sequencer works in rhythms with two 16-step parts and A/B variations,
  has auto fill-in, and has no flam or shuffle (C1-C6). The 909 and 707 are 8-bit machines with MIDI, tape, the
  M-64C cartridge and a SysEx bank dump.
- **Accent.** The 808 and 707 have one accent for the whole step (the 707 in two strengths); the 909 alone has an
  accent per voice, with a DAC for each (A9, C4).
- **Resolution.** The 909 counts at 48 ppqn, the 808 and 707 at 24 (D1). So the 909's shuffle moves in finer
  steps, and the 707's goes further (to 83 % against 75 %) in coarser ones (C6).
- **The 707 is the more digital of the two later machines.** An LCD step grid where the 909 has per-voice knobs and
  a 7-segment display (A10), one shared accent DAC (A9), a DIN sync **output**, which the 909 lacks (E1), more
  patterns (64 against 48) and bars (998 against 896) than one 909 bank in the same 4 KB, though the 909's two
  banks hold more in all (A5, C1, C9), and its MIDI settings kept through power-off (E5). It drops
  the 909's per-voice accent, tempo per track, EXT INST rows and software MIDI thru (C4, C9, E7, E12).

**What looks like shared lineage** (all [inferred], from comparing the separate code reads):

- **The 909 and 707 look like one design team's work, two years apart.** Both have battery RAM at 2000; both store
  a pattern as 16 consecutive step bytes with the group above the pattern in the address; both store a song as one
  byte per bar, packed contiguously; and both keep two header bytes per pattern. In the first, last step − 1 sits
  in bits 0-3 and the scale in bits 4-5 on both, with a chain bit above (bit 7 on the 909, bit 6 on the 707); the
  second holds flam and shuffle, laid out differently (B2, C7-C9). Both code a flam as the otherwise-unused "both
  bits set" step (C5), and both count it on the scan grid, so it does not follow the tempo (D6).
- **Their SysEx is one protocol.** The same opcodes, the same two-nibble encoding and checksum, no device ID, and a
  random-access block load written before its checksum is checked (E13, E14). Only the format byte, the block count
  and the gating differ, so the dumps do not cross over (E15). Their MIDI habits match too: F8 sent even while
  stopped, received velocity halved to set the accent, and the omni CCs accepted only with value 0 and only on the
  basic channel (E6, E8, E9).
- **Their revisions fixed the same class of bug.** Both repaired MIDI clock and STOP/CONTINUE races, and both did
  it partly by giving real-time bytes their own transmit slot (J3).
- **Each has a hidden boot path fed from outside**, and none is reachable over MIDI: the 808 loads its pattern RAM
  from a fixture, the 909 calls a signed ROM cartridge, the 707 jumps into the cartridge's RAM (G2). It looks like
  a Roland factory habit carried across three different designs.
- **All three fire their voices on a free-running 2-3 ms service grid**, not on the clock edge, so each has a small
  timing spread of its own (D2, D3).
- **The four step scales** (16th, 32nd and the two triplets) run from the 808's PRE SCALE through the 909 and the
  707 to the TR-8 (C3, K2). The 909's MIDI drum notes, kept by the 707 and the TR-8, are the same numbers as the
  later General MIDI map (see "The MIDI drum note map", after table E).

**For the 707 in particular:** most of what makes a 909 pattern a 909 pattern (steps, scale, flam, shuffle, chains,
tracks) exists on the 707 in nearly the same form. What does not carry over is the per-voice accent, the EXT INST
rows, tempo per track and the sound itself. An 808 pattern carries over only in its basics: the 707 stops at 16
steps (the 808's second part has no counterpart), its A and B variations become separate patterns [inferred], and
the 707 read found nothing like the 808's intro/fill-in and auto fill-in logic [code], nor does the 707's owner's
manual describe any [documented].

## Open questions for the comparison

| ID | Question | What would settle it |
|---|---|---|
| Q1 | Does a 909 accept a 707's data blocks (format byte 02), or reject them as the 707 rejects the 909's? | Read the 909's data-block receive code for a format-byte test |
| Q2 | The 909's hit delay on its group scans (D3) has not been computed the way the 808's was | Run the 909 ROM in an emulator such as [lemus](https://github.com/lemus-dev/lemus/tree/808eb8c4a17daa7f8b06089e2448f827dd687f2c/machines/tr909) against a clock |
| Q3 | Is the 707's step and header layout a direct descendant of the 909's (shared source), or the same team's habits? Both readings fit | A side-by-side read of the two sequencer routines. The 909's programmer is named in an [Attack Magazine interview](https://www.attackmagazine.com/features/interview/atsushi-hoshiai-the-man-behind-the-tr-909/) [reported]; the 707's is not |
| Q4 | Did Roland's TR-606 have the timing, flam or shuffle behaviour compared here? Only its boot, interrupt and loader were compared | Read the 606 image the way the 808 was read |

## Sources

Every fact on this page comes from the three machines' folders, each with its documents, firmware builds and prior
art: [../tr-808/sources.md](https://wiki.jamtronix.com/tr-808/sources/index.md), [../tr-909/sources.md](https://wiki.jamtronix.com/tr-909/sources/index.md),
[sources.md](https://wiki.jamtronix.com/tr-707/sources/index.md); and for the TR-8, [../tr-8/sources.md](https://wiki.jamtronix.com/tr-8/sources/index.md) and
[yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re). The TR-606 comparison rests on one more image,
read here and in no other folder:

All rows: code (the hash, of MAME's ROM-set file), unless a row says otherwise.

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | Roland TR-606 program, µPD650C-128 mask ROM | 2,048 bytes | `4c1041440e19d7dbf60bd42cbb93a66e6c75da5ca2c6b392ae59f6abfe7d29d0` | MAME's ROM set lists it as `d650c-128.ic4` ([MAME's `roland_tr606.cpp`](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp)) |
