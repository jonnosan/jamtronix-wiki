# Novation A-Station: menu map

How to get to every page and mode of an A-Station running **OS 2.1.02**. Page names, page order, the values shown
and what every key does in every mode were read from the firmware, and compared with the user guide (written for
OS 1.1) and the OS 2.1.02 notes. The map is complete for the running OS and the two power-on procedures. Almost
nothing of it has been tried on a unit; the few rows that have are tagged measured.

**The FUNCTION switch decides what the keypad is**: at NORMAL it selects programs, at SHIFT it opens ten menus, 84
pages in all. MODE SELECT steps through the five modes. The format is explained in
[the template](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/menu-map.md); `python3 menumap.py route a-station STATE` prints a route.

## Panel

The display has two seven-segment characters, each with a dot. Beside it, from the top, are five mode LEDs: PROGRAM,
MIDI RX CH, MIDI TX CH, UTILITY, SAVE. Nothing on the panel can be pressed over MIDI; "Remote" is what does the same
job.

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | FUNCTION | a slide switch, NORMAL or SHIFT. Its LED shows SHIFT, **but in Save and Utility it shows that memory protect is off** | none; it is not sent either | documented; code (0x38BC, 0x392E) |
| C2 | MODE SELECT | (marked MODE and SELECT) next mode: Program, Save, Utility, MIDI TX CH, MIDI RX CH, Program. There is no step back | none | documented; code |
| C3 | KEY 0 to KEY 9 | digits; with SHIFT the menus printed under the keys; in Utility the dumps and two menus | none | documented |
| C4 | `+`, `-` | next or previous program. Save: write, compare. Utility: memory protect off, on; confirm a restore | none | documented |
| C5 | DEMO | (marked AUDITION and DEMO) plays a note. In a menu: **previous page**. In Utility: the demo | a note | documented |
| C6 | PORTA/DATA | portamento; on a menu page or a channel mode, the value | CC 5; or the page's message | documented; code |
| C7 | VOLUME | output volume; with SHIFT the program's level | CC 7; CC 119 | documented; code |
| C8 | FREQUENCY, RESONANCE | with SHIFT: filter overdrive, resonance normalise | CC 105, 106; CC 104, 103 | documented; code |
| C9 | PULSE WIDTH | width, or LFO 2 or (with SHIFT) mod envelope depth when PWM SOURCE is at LFO 2 | CC 45; CC 46, 47 for osc 1 | documented; code |
| C10 | WAVEFORM | with SHIFT: sine and triangle instead of saw and square | in CC 70 | documented; code |
| C11 | OSC SELECT, LFO SELECT, mixer SOURCE, PWM SOURCE | which oscillator, LFO, source and PWM depth the shared knobs edit. They don't change the sound or the display | sent as NRPN 26, all four in one value; receiving it doesn't move them | documented; code (0x4906, 0x4484) |
| C12 | The other knobs and switches | edit the sound directly; they have no second function | their CC, see [midi-documented.md](https://wiki.jamtronix.com/a-station/midi-documented/index.md), N5 | documented; code |

## Overview

```mermaid
stateDiagram-v2
    off --> program: power-on
    program --> menu: FUNCTION to SHIFT
    menu --> program: FUNCTION to NORMAL
    program --> save: MODE SELECT
    menu --> save: MODE SELECT
    save --> program: + writes
    save --> utility: MODE SELECT
    utility --> tx_channel: MODE SELECT
    tx_channel --> rx_channel: MODE SELECT
    rx_channel --> program: MODE SELECT
    utility --> global: KEY 0
    utility --> restore: KEY 9
    utility --> demo: DEMO
    demo --> utility: DEMO
    global --> utility: KEY 5
    restore --> confirm: +
    confirm --> confirm_2: + (banks)
    confirm --> program: + overwrites
    confirm_2 --> program: + overwrites
    off --> os_update: hold MODE SELECT
    off --> os_restore: hold DEMO
```

`menu` stands for ten groups, one per key; a key of one opens another directly. MODE SELECT also leaves `global`,
`restore` and `confirm` for `tx-channel`.

## States

"You see": on a menu page the **name and the value take turns**, about half a second each (`↔`); the name comes first,
and the value stays while you turn PORTA/DATA. Letters are given in the shape the segments make: an `i` is a single
short bar, `S` looks like `5` and `g` like `9`. **A dot after a number means add 100, or a minus sign if the page can
go negative**: `27.` is 127 on a 0–127 page and −27 on a ± page; −1 to −9 have a real minus. Two dots mean add 200
[documented; code].

"Set by MIDI" is the message the page sends and obeys. "in CC 65" means it shares that message with other settings;
see N6 for how to set one alone.

| ID | State | You see | Path | Set here | Set by MIDI | Tag |
|---|---|---|---|---|---|---|
| S1 | `program` | the last two digits of the program number; only the PROGRAM LED is lit, and it goes dark once, twice, three or four times a cycle for bank 1–4; FUNCTION LED off; left dot = edited | (home) | the program (three digits, 100–499, or `+`/`-`) | CC 32 (1–4), then program change | documented; code |
| S2 | `menu.vel-trig-sync.vel-amp` | `uA` ↔ `64.` to `63` | FUNCTION=SHIFT | velocity to amp envelope level | CC 112 | documented; code |
| S3 | `menu.vel-trig-sync.vel-mod` | `uE` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 0 to page | velocity to mod envelope level | CC 118 | documented; code |
| S4 | `menu.vel-trig-sync.vel-fm` | `uF` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 0 to page | velocity to FM envelope level | NRPN 2 | documented; code |
| S5 | `menu.vel-trig-sync.voice-mode` | `nn` ↔ `nA` `Ag` `P1` `P2` | FUNCTION=SHIFT, KEY 0 to page | voice mode: mono, mono with autoglide, poly 1, poly 2 | in CC 67 | documented; code |
| S6 | `menu.vel-trig-sync.porta-type` | `Pt` ↔ `E` `L` | FUNCTION=SHIFT, KEY 0 to page | portamento curve: exponential or linear | in CC 70 | documented; code |
| S7 | `menu.vel-trig-sync.env-trig` | `Et` ↔ `nE` `AE` `FE` `bE` | FUNCTION=SHIFT, KEY 0 to page | which envelopes restart on legato notes (mono modes): none, amp, mod + FM, all | in CC 65 | documented; code |
| S8 | `menu.vel-trig-sync.ext-trig` | `EE` ↔ `oF` `tr` `Fd` `td` | FUNCTION=SHIFT, KEY 0 to page | what the audio input does: nothing, triggers the envelopes, goes straight to the effects; `td` = both (the menu pages of the manual leave `td` out; its packed-parameter table has the two as separate bits) | in NRPN 23 | documented; code |
| S9 | `menu.vel-trig-sync.lfo-delay-trig` | `Ld` ↔ `nL` `1L` `2L` `bL` | FUNCTION=SHIFT, KEY 0 to page | which LFO delays restart on legato notes: none, 1, 2, both | in CC 78 | documented; code |
| S10 | `menu.vel-trig-sync.lfo1-lock` | `L1` ↔ `--` `k-` `ko` `-L` `kL` `k0` | FUNCTION=SHIFT, KEY 0 to page | LFO 1 key sync (`k-`), with offset (`ko`), lock of all voices (`-L`, `kL`, `k0`) | in CC 79 | documented; code |
| S11 | `menu.vel-trig-sync.lfo2-lock` | `L2` ↔ the same six | FUNCTION=SHIFT, KEY 0 to page | the same for LFO 2 | in CC 79 | documented; code |
| S12 | `menu.vel-trig-sync.lfo1-sync` | `y1` ↔ `oF`, then `3t` (32nd triplet) to `12` (12 bars) | FUNCTION=SHIFT, KEY 0 to page | LFO 1 clock sync | CC 81 | documented; code |
| S13 | `menu.vel-trig-sync.lfo2-sync` | `y2` ↔ the same | FUNCTION=SHIFT, KEY 0 to page | LFO 2 clock sync | CC 84 | documented; code |
| S14 | `menu.delay.level` | `dL` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 1 | delay level | CC 92 | documented; code |
| S15 | `menu.delay.time` | `dt` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 1, KEY 1 to page | delay time | CC 19 | documented; code |
| S16 | `menu.delay.feedback` | `dF` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 1, KEY 1 to page | delay feedback (the manual's table: 64.–63) | CC 21 | documented; code |
| S17 | `menu.delay.sync` | `dy` ↔ `oF`, then `3t` to `2b` (2 bars) | FUNCTION=SHIFT, KEY 1, KEY 1 to page | delay clock sync | CC 20 | documented; code |
| S18 | `menu.delay.width` | `dS` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 1, KEY 1 to page | stereo width | CC 22 | documented; code |
| S19 | `menu.delay.ratio` | `dr` ↔ `11` (1:1) to `01` (0:1) | FUNCTION=SHIFT, KEY 1, KEY 1 to page | left to right time ratio, 13 choices | CC 23 | documented; code |
| S20 | `menu.delay.wheel` | `du` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 1, KEY 1 to page | mod wheel to delay level (the manual's tables disagree with each other: 0–27 here, ± in the CC list) | CC 18 | documented; code |
| S21 | `menu.reverb.level` | `rL` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 2 | reverb level | CC 91 | documented; code |
| S22 | `menu.reverb.type` | `rt` ↔ `Ec` `Sr` `Sh` `Lr` `Lh` `gh` | FUNCTION=SHIFT, KEY 2, KEY 2 to page | echo chamber, small room, small hall, large room, large hall, grand hall | in NRPN 21 | documented; code |
| S23 | `menu.reverb.decay` | `rd` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 2, KEY 2 to page | decay time | CC 25 | documented; code |
| S24 | `menu.reverb.wheel` | `ru` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 2, KEY 2 to page | mod wheel to reverb level (the manual's tables disagree with each other: 0–27 here, ± in the CC list) | CC 24 | documented; code |
| S25 | `menu.chorus.level` | `cL` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 3 | chorus or phaser level | CC 93 | documented; code |
| S26 | `menu.chorus.type` | `ct` ↔ `ch` `Ph` | FUNCTION=SHIFT, KEY 3, KEY 3 to page | chorus or phaser | in NRPN 21 | documented; code |
| S27 | `menu.chorus.rate` | `cr` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 3, KEY 3 to page | LFO rate | CC 27 | documented; code |
| S28 | `menu.chorus.sync` | `cy` ↔ `oF`, then `3t` (32nd triplet) to `12` (12 bars) | FUNCTION=SHIFT, KEY 3, KEY 3 to page | LFO clock sync | CC 28 | documented; code |
| S29 | `menu.chorus.depth` | `cd` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 3, KEY 3 to page | mod depth | CC 30 | documented; code |
| S30 | `menu.chorus.centre` | `cc` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 3, KEY 3 to page | mod centre | CC 31 | documented; code |
| S31 | `menu.chorus.feedback` | `cF` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 3, KEY 3 to page | feedback | CC 29 | documented; code |
| S32 | `menu.chorus.lfo-start` | `ck` ↔ `oF` `Lt` `ct` `rt` | FUNCTION=SHIFT, KEY 3, KEY 3 to page | where the LFO starts after a sync event: off, left, centre, right | in NRPN 22 | documented; code |
| S33 | `menu.chorus.wheel` | `cu` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 3, KEY 3 to page | mod wheel to chorus level (the manual's tables disagree with each other: 0–27 here, ± in the CC list) | CC 26 | documented; code |
| S34 | `menu.distort-pan-eq.dist-level` | `dd` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 4 | distortion drive | CC 90 | documented; code |
| S35 | `menu.distort-pan-eq.dist-comp` | `dc` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 4, KEY 4 to page | distortion compensation | CC 17 | documented; code |
| S36 | `menu.distort-pan-eq.dist-wheel` | `du` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 4, KEY 4 to page | mod wheel to distortion (the manual's tables disagree with each other: 0–27 here, ± in the CC list) | CC 16 | documented; code |
| S37 | `menu.distort-pan-eq.pan-position` | `PP` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 4, KEY 4 to page | pan position | CC 10 | documented; code |
| S38 | `menu.distort-pan-eq.pan-depth` | `Pd` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 4, KEY 4 to page | auto-pan depth | CC 94 | documented; code |
| S39 | `menu.distort-pan-eq.pan-rate` | `Pr` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 4, KEY 4 to page | auto-pan rate | CC 12 | documented; code |
| S40 | `menu.distort-pan-eq.pan-sync` | `Py` ↔ `oF`, then `3t` (32nd triplet) to `12` (12 bars) | FUNCTION=SHIFT, KEY 4, KEY 4 to page | auto-pan clock sync | CC 13 | documented; code |
| S41 | `menu.distort-pan-eq.pan-start` | `Pk` ↔ `oF` `Lt` `ct` `rt` | FUNCTION=SHIFT, KEY 4, KEY 4 to page | where the pan LFO starts after a sync event | in NRPN 22 | documented; code |
| S42 | `menu.distort-pan-eq.eq-amount` | `EA` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 4, KEY 4 to page | output EQ filter: low-pass, flat, high-pass | CC 33 | documented; code |
| S43 | `menu.distort-pan-eq.eq-freq` | `EF` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 4, KEY 4 to page | its frequency | CC 34 | documented; code |
| S44 | `menu.distort-pan-eq.eq-depth` | `Ed` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 4, KEY 4 to page | its LFO depth | CC 37 | documented; code |
| S45 | `menu.distort-pan-eq.eq-rate` | `Er` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 4, KEY 4 to page | its LFO rate | CC 35 | documented; code |
| S46 | `menu.distort-pan-eq.eq-sync` | `Ey` ↔ `oF`, then `3t` (32nd triplet) to `12` (12 bars) | FUNCTION=SHIFT, KEY 4, KEY 4 to page | its LFO clock sync | CC 36 | documented; code |
| S47 | `menu.distort-pan-eq.eq-start` | `Ek` ↔ `oF` `LF` `cF` `hF` | FUNCTION=SHIFT, KEY 4, KEY 4 to page | where its LFO starts after a sync event: off, low, centre, high (the manual prints Lo, CE, Hi) | in NRPN 22 | documented; code |
| S48 | `menu.vocoder.balance` | `ub` ↔ `oF`, `1` to `27.` | FUNCTION=SHIFT, KEY 5 | balance: off (the manual prints 0), vocoder (64), modulator only | CC 95 | documented; code |
| S49 | `menu.vocoder.sib-level` | `uL` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 5, KEY 5 to page | sibilance level | CC 15 | documented; code |
| S50 | `menu.vocoder.sib-type` | `ut` ↔ `hP` `no` | FUNCTION=SHIFT, KEY 5, KEY 5 to page | sibilance from a high-pass or from noise | in NRPN 23 | documented; code |
| S51 | `menu.vocoder.width` | `uS` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 5, KEY 5 to page | stereo width | CC 14 | documented; code |
| S52 | `menu.arpeggiator.condition` | `Ac` ↔ `oF` `on` `ok` `oL` `ob` | FUNCTION=SHIFT, KEY 6 | off; on; on + key sync; latched; latched + key sync | in CC 89 | documented; code |
| S53 | `menu.arpeggiator.rate` | `Ar` ↔ `64` to `91.` | FUNCTION=SHIFT, KEY 6, KEY 6 to page | arp rate, which is also the internal tempo: 64–191 BPM | CC 9 | documented; code |
| S54 | `menu.arpeggiator.octaves` | `Ao` ↔ `1` to `4` | FUNCTION=SHIFT, KEY 6, KEY 6 to page | range in octaves | in CC 89 | documented; code |
| S55 | `menu.arpeggiator.gate` | `Ag` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 6, KEY 6 to page | gate time | CC 88 | documented; code |
| S56 | `menu.arpeggiator.pattern` | `AP` ↔ `uP` `dn` `Ud` `ud` `LP` `rd` | FUNCTION=SHIFT, KEY 6, KEY 6 to page | up, down, up/down, up/down with the ends repeated, as played, random | CC 3 | documented; code |
| S57 | `menu.arpeggiator.sync` | `Ay` ↔ `3t` to `1b` | FUNCTION=SHIFT, KEY 6, KEY 6 to page | step length: 32nd triplet to 1 bar. There is no `oF` in this OS; the manual's menu page has one, its CC list doesn't | CC 87 | documented; code |
| S58 | `menu.arpeggiator.destination` | `Ad` ↔ `1` `E` `1E` `EP` | FUNCTION=SHIFT, KEY 6, KEY 6 to page | where the notes go: internal, MIDI OUT, both, MIDI OUT + the held notes inside | in CC 89 | documented; code |
| S59 | `menu.oscillators.unison` | `un` ↔ `oF`, `2` to `8` | FUNCTION=SHIFT, KEY 7 | voices per note | in CC 67 | documented; code |
| S60 | `menu.oscillators.detune` | `ud` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 7, KEY 7 to page | unison detune | CC 68 | documented; code |
| S61 | `menu.oscillators.drift` | `dr` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 7, KEY 7 to page | oscillator drift | CC 69 | documented; code |
| S62 | `menu.oscillators.preglide` | `Pg` ↔ `12.` to `12` | FUNCTION=SHIFT, KEY 7, KEY 7 to page | preglide, ±12 semitones | CC 8 | documented; code |
| S63 | `menu.oscillators.start-phase` | `oP` ↔ `oF`, `1` to `15` | FUNCTION=SHIFT, KEY 7, KEY 7 to page | start phase: free, or 15 fixed ones (24° apart; the manual's menu page has 14, its parameter table 15) | in CC 65 | documented; code |
| S64 | `menu.oscillators.fm-level` | `FL` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 7, KEY 7 to page | osc 2 to 3 FM, fixed amount | NRPN 0 | documented; code |
| S65 | `menu.oscillators.fm-env` | `FE` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 7, KEY 7 to page | osc 2 to 3 FM, envelope amount | NRPN 1 | documented; code |
| S66 | `menu.oscillators.fm-attack` | `FA` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 7, KEY 7 to page | FM envelope attack | NRPN 3 | documented; code |
| S67 | `menu.oscillators.fm-decay` | `Fd` ↔ `0` to `27.` | FUNCTION=SHIFT, KEY 7, KEY 7 to page | FM envelope decay | NRPN 4 | documented; code |
| S68 | `menu.wheels.bend-osc1` | `b1` ↔ `12.` to `12` | FUNCTION=SHIFT, KEY 8 | pitch bend range of osc 1, ±12 semitones | CC 42 | documented; code |
| S69 | `menu.wheels.bend-osc2` | `b2` ↔ `12.` to `12` | FUNCTION=SHIFT, KEY 8, KEY 8 to page | the same for osc 2 | CC 50 | documented; code |
| S70 | `menu.wheels.bend-osc3` | `b3` ↔ `12.` to `12` | FUNCTION=SHIFT, KEY 8, KEY 8 to page | the same for osc 3 | CC 58 | documented; code |
| S71 | `menu.wheels.pitch` | `PA` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 8, KEY 8 to page | mod wheel to pitch | NRPN 5 | documented; code |
| S72 | `menu.wheels.vibrato` | `PL` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 8, KEY 8 to page | mod wheel to LFO 1 on pitch | NRPN 8 | documented; code |
| S73 | `menu.wheels.filter` | `FA` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 8, KEY 8 to page | mod wheel to cutoff | NRPN 12 | documented; code |
| S74 | `menu.wheels.wah` | `FL` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 8, KEY 8 to page | mod wheel to LFO 2 on cutoff | NRPN 15 | documented; code |
| S75 | `menu.wheels.amp` | `AL` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 8, KEY 8 to page | mod wheel to level | NRPN 18 | documented; code |
| S76 | `menu.touch-breath.touch-pitch` | `AP` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 9 | aftertouch to pitch | NRPN 6 | documented; code |
| S77 | `menu.touch-breath.touch-vibrato` | `AL` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 9, KEY 9 to page | aftertouch to LFO 1 on pitch | NRPN 9 | documented; code |
| S78 | `menu.touch-breath.touch-filter` | `AF` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 9, KEY 9 to page | aftertouch to cutoff | NRPN 13 | documented; code |
| S79 | `menu.touch-breath.touch-wah` | `An` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 9, KEY 9 to page | aftertouch to LFO 2 on cutoff | NRPN 16 | documented; code |
| S80 | `menu.touch-breath.touch-amp` | `AA` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 9, KEY 9 to page | aftertouch to level | NRPN 19 | documented; code |
| S81 | `menu.touch-breath.breath-pitch` | `bP` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 9, KEY 9 to page | breath to pitch | NRPN 7 | documented; code |
| S82 | `menu.touch-breath.breath-vibrato` | `bL` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 9, KEY 9 to page | breath to LFO 1 on pitch | NRPN 10 | documented; code |
| S83 | `menu.touch-breath.breath-filter` | `bF` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 9, KEY 9 to page | breath to cutoff | NRPN 14 | documented; code |
| S84 | `menu.touch-breath.breath-wah` | `bn` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 9, KEY 9 to page | breath to LFO 2 on cutoff | NRPN 17 | documented; code |
| S85 | `menu.touch-breath.breath-amp` | `bA` ↔ `64.` to `63` | FUNCTION=SHIFT, KEY 9, KEY 9 to page | breath to level | NRPN 20 | documented; code |
| S86 | `save` | the program number (the destination); SAVE LED lit as well as PROGRAM; FUNCTION LED lit = memory unprotected | MODE SELECT | the destination, three digits; `+` writes, `-` compares | none | documented; code |
| S87 | `utility` | the program number; UTILITY LED lit as well as PROGRAM; FUNCTION LED lit = memory unprotected | MODE SELECT, MODE SELECT | `+` memory protect off, `-` on; keys 1–4, 6, 7 and 8 send dumps | none | documented; code |
| S88 | `global.tuning` | `tu` ↔ `64.` to `63` | MODE SELECT, MODE SELECT, KEY 0 | master tuning in cents (the manual says ±50) | NRPN 40 | documented; code; measured 14 Dec 2026 |
| S89 | `global.local` | `Lo` ↔ `oF` `on` | MODE SELECT, MODE SELECT, KEY 0, KEY 0 to page | Local Control | CC 122 | documented; code |
| S90 | `global.clock-source` | `cS` ↔ `A` `1` `E` `1S` `ES` | MODE SELECT, MODE SELECT, KEY 0, KEY 0 to page | auto, internal, external; `1S` and `ES` also send clock. Seen on a unit 10 Dec 2026 | NRPN 38 | documented; code; measured 10 Dec 2026 |
| S91 | `global.clock-inspector` | `ci`: the name shows for an instant only, then the source (`1` internal, `E` external, `F` external but the clock has stopped) alternates with the tempo; one dot = +100, two dots = +200. The manual says it shows `--` when no clock arrives; the code never does | MODE SELECT, MODE SELECT, KEY 0, KEY 0 to page | nothing: it shows the tempo | none | documented; code (what it shows) |
| S92 | `global.clock-sync-type` | `St` ↔ `nk` `Pc` `SS` | MODE SELECT, MODE SELECT, KEY 0, KEY 0 to page | what restarts the chorus, pan and EQ LFOs: first note after all keys are up (in the manual's parameter lists, not on its menu page), first note after a program change, MIDI Start | NRPN 45 | documented; code |
| S93 | `global.pot-persistence` | `PP` ↔ `0` to `27.` | MODE SELECT, MODE SELECT, KEY 0, KEY 0 to page | how long a knob value stays on the display: about 8 ms a step plus 0.2 s; `0` = never | NRPN 46 | documented; code |
| S94 | `global.velocity-curve` | `uc` ↔ `St` `hd` | MODE SELECT, MODE SELECT, KEY 0, KEY 0 to page | soft or hard | NRPN 41 | documented; code |
| S95 | `global.menu-initial` | `id` ↔ `oF` `on` | MODE SELECT, MODE SELECT, KEY 0, KEY 0 to page | what a menu key opens: the first page (`oF`) or the page last used (`on`) | NRPN 47 | documented; code |
| S96 | `global.input-sensitivity` | `iS` ↔ `Lo` `hi` | MODE SELECT, MODE SELECT, KEY 0, KEY 0 to page | audio input gain; **the mode LEDs become its level meter** | NRPN 42 | documented; code |
| S97 | `global.input-trim` | `it` ↔ `10.` to `20` | MODE SELECT, MODE SELECT, KEY 0, KEY 0 to page | input trim in dB; **the mode LEDs become its level meter** | NRPN 43 | documented; code |
| S98 | `global.input-trigger` | `iL` ↔ `0` to `127` (over 99 the hundreds are not marked) | MODE SELECT, MODE SELECT, KEY 0, KEY 0 to page | input level that triggers the envelopes | NRPN 44 | documented; code |
| S99 | `restore.one-program` | `1P`, steady | MODE SELECT, MODE SELECT, KEY 9 | nothing yet. Would overwrite the selected program, from the factory program with the same last two digits (banks 3 and 4 use factory banks 1 and 2) | none | documented; code |
| S100 | `restore.bank-1` | `b1`, steady | MODE SELECT, MODE SELECT, KEY 9, KEY 9 to page | nothing yet. Would overwrite the whole bank of the selected program, from factory bank 1 | none | documented; code |
| S101 | `restore.bank-2` | `b2`, steady | MODE SELECT, MODE SELECT, KEY 9, KEY 9 to page | nothing yet. Would overwrite the whole bank of the selected program, from factory bank 2 | none | documented; code |
| S102 | `restore.globals` | `gL`, steady | MODE SELECT, MODE SELECT, KEY 9, KEY 9 to page | nothing yet. Would overwrite all global settings, to their defaults | none | code (undocumented) |
| S103 | `confirm.one-program` | `1P` flashing on and off | MODE SELECT, MODE SELECT, KEY 9, + | `+` does it | none | documented; code |
| S104 | `confirm.bank-1` | `b1` flashing on and off | MODE SELECT, MODE SELECT, KEY 9, KEY 9 to page, + | `+` asks once more | none | documented; code |
| S105 | `confirm.bank-2` | `b2` flashing on and off | MODE SELECT, MODE SELECT, KEY 9, KEY 9 to page, + | `+` asks once more | none | documented; code |
| S106 | `confirm.globals` | `gL` flashing on and off | MODE SELECT, MODE SELECT, KEY 9, KEY 9 to page, + | `+` does it | none | code (undocumented) |
| S107 | `confirm-2.bank-1` | `b1` alternating with both dots | MODE SELECT, MODE SELECT, KEY 9, KEY 9 to page, +, + | `+` overwrites the bank | none | documented; code |
| S108 | `confirm-2.bank-2` | `b2` alternating with both dots | MODE SELECT, MODE SELECT, KEY 9, KEY 9 to page, +, + | `+` overwrites the bank | none | documented; code |
| S109 | `demo` | the program number, presumably following the factory programs the demo picks; the demo plays; UTILITY LED lit | MODE SELECT, MODE SELECT, DEMO | VOLUME; nothing else works | none | documented; code; inferred (the number) |
| S110 | `tx-channel` | the channel, `1` to `16`; MIDI TX CH LED lit as well as PROGRAM | MODE SELECT x3 | MIDI transmit channel, with PORTA/DATA | NRPN 33 | documented; code |
| S111 | `rx-channel` | the channel, `1` to `16`; MIDI RX CH LED lit as well as PROGRAM | MODE SELECT x4 | MIDI receive channel, with PORTA/DATA | NRPN 32 | documented; code |
| S112 | `os-update.new-os` | `nu` ↔ `oS` | power-on: MODE SELECT | nothing yet | none | documented; code |
| S113 | `os-update.send` | `SE` ↔ `nd` | power-on: MODE SELECT, DEMO | waits for an OS file on MIDI IN | none | documented; code |
| S114 | `os-update.receiving` | a rising percentage of the blocks received, then of the pages written | power-on: MODE SELECT, DEMO, send the file | nothing | none | documented; code |
| S115 | `os-update.done` | `tn` ↔ `oF` | power-on: MODE SELECT, DEMO, send the file, wait | nothing: switch off and on | none | documented; code; measured 5 Dec 2026 |
| S116 | `os-update.block-error` | `PA` ↔ `Er` | power-on: MODE SELECT, DEMO, send the file, a bad block | nothing; the installed OS is untouched. Switch off | none | code |
| S117 | `os-update.sum-error` | `cS` ↔ `Er` | power-on: MODE SELECT, DEMO, send the file, a bad total | the same | none | code |
| S118 | `os-restore.factory-os` | `FA` ↔ `oS`, staying on while DEMO is held | power-on: DEMO | nothing yet | none | code (undocumented) |
| S119 | `os-restore.sure` | `Su` ↔ `rE` | power-on: DEMO, DEMO+MODE SELECT | nothing yet; MODE SELECT alone goes ahead | none | code (undocumented) |

## Moves

Paths and routes count from power-on. After that, **two things depend on history**: FUNCTION to SHIFT shows the page
last open, and the key of the menu that is already open steps to its next page. So read the name before relying on a
count.

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `program` | the stored power-up program (H8; the manual says the last one selected). It first shows the OS version for 0.4 s (`2.1`). FUNCTION at NORMAL; at SHIFT it starts on the first page of KEY 0 | none | documented (the mode); code (0x17D2) |
| M2 | `off` | power-on: KEY 3 | `program` | also shows the last part of the version (`02.`); the code takes any of keys 1–4 | none | documented; code (0x17D2) |
| M3 | `program` | three digits | same | selects a program: 1–4 for the bank, then two more. The digits typed so far show; here, an unfinished number is dropped by `+`, `-` or FUNCTION; MODE SELECT carries it over into Save (H11) | CC 32, then program change | documented; code (0x409C) |
| M4 | `program`, `menu.*` | + | same | next program, 499 to 100; held 0.4 s: nine further, then ten more every 0.3 s | none | documented; code (0x3E78) |
| M5 | `program`, `menu.*` | - | same | the same downwards. On a menu page the number shows for 0.4 s, then the page comes back | none | documented; code (0x3E78) |
| M6 | `program`, `tx-channel`, `rx-channel` | DEMO | same | plays a note while held, six semitones higher each time | none | documented; code |
| M7 | `program` | FUNCTION=SHIFT | `menu.vel-trig-sync.vel-amp` | the first time after power-on; later **the page last open** | none | code (0x38BC) |
| M8 | `menu.*` | FUNCTION=NORMAL | `program` |  | none | documented; code (0x38BC) |
| M9 | `menu.delay.*`, `menu.reverb.*`, `menu.chorus.*`, `menu.distort-pan-eq.*`, `menu.vocoder.*`, `menu.arpeggiator.*`, `menu.oscillators.*`, `menu.wheels.*`, `menu.touch-breath.*` | KEY 0 | `menu.vel-trig-sync.vel-amp` | from another menu. With page `id` at `on`: the page last used in this menu | none | documented; code (0x3A84) |
| M10 | `menu.vel-trig-sync.*`, `menu.reverb.*`, `menu.chorus.*`, `menu.distort-pan-eq.*`, `menu.vocoder.*`, `menu.arpeggiator.*`, `menu.oscillators.*`, `menu.wheels.*`, `menu.touch-breath.*` | KEY 1 | `menu.delay.level` | from another menu. With page `id` at `on`: the page last used in this menu | none | documented; code (0x3A84) |
| M11 | `menu.vel-trig-sync.*`, `menu.delay.*`, `menu.chorus.*`, `menu.distort-pan-eq.*`, `menu.vocoder.*`, `menu.arpeggiator.*`, `menu.oscillators.*`, `menu.wheels.*`, `menu.touch-breath.*` | KEY 2 | `menu.reverb.level` | from another menu. With page `id` at `on`: the page last used in this menu | none | documented; code (0x3A84) |
| M12 | `menu.vel-trig-sync.*`, `menu.delay.*`, `menu.reverb.*`, `menu.distort-pan-eq.*`, `menu.vocoder.*`, `menu.arpeggiator.*`, `menu.oscillators.*`, `menu.wheels.*`, `menu.touch-breath.*` | KEY 3 | `menu.chorus.level` | from another menu. With page `id` at `on`: the page last used in this menu | none | documented; code (0x3A84) |
| M13 | `menu.vel-trig-sync.*`, `menu.delay.*`, `menu.reverb.*`, `menu.chorus.*`, `menu.vocoder.*`, `menu.arpeggiator.*`, `menu.oscillators.*`, `menu.wheels.*`, `menu.touch-breath.*` | KEY 4 | `menu.distort-pan-eq.dist-level` | from another menu. With page `id` at `on`: the page last used in this menu | none | documented; code (0x3A84) |
| M14 | `menu.vel-trig-sync.*`, `menu.delay.*`, `menu.reverb.*`, `menu.chorus.*`, `menu.distort-pan-eq.*`, `menu.arpeggiator.*`, `menu.oscillators.*`, `menu.wheels.*`, `menu.touch-breath.*` | KEY 5 | `menu.vocoder.balance` | from another menu. With page `id` at `on`: the page last used in this menu | none | documented; code (0x3A84) |
| M15 | `menu.vel-trig-sync.*`, `menu.delay.*`, `menu.reverb.*`, `menu.chorus.*`, `menu.distort-pan-eq.*`, `menu.vocoder.*`, `menu.oscillators.*`, `menu.wheels.*`, `menu.touch-breath.*` | KEY 6 | `menu.arpeggiator.condition` | from another menu. With page `id` at `on`: the page last used in this menu | none | documented; code (0x3A84) |
| M16 | `menu.vel-trig-sync.*`, `menu.delay.*`, `menu.reverb.*`, `menu.chorus.*`, `menu.distort-pan-eq.*`, `menu.vocoder.*`, `menu.arpeggiator.*`, `menu.wheels.*`, `menu.touch-breath.*` | KEY 7 | `menu.oscillators.unison` | from another menu. With page `id` at `on`: the page last used in this menu | none | documented; code (0x3A84) |
| M17 | `menu.vel-trig-sync.*`, `menu.delay.*`, `menu.reverb.*`, `menu.chorus.*`, `menu.distort-pan-eq.*`, `menu.vocoder.*`, `menu.arpeggiator.*`, `menu.oscillators.*`, `menu.touch-breath.*` | KEY 8 | `menu.wheels.bend-osc1` | from another menu. With page `id` at `on`: the page last used in this menu | none | documented; code (0x3A84) |
| M18 | `menu.vel-trig-sync.*`, `menu.delay.*`, `menu.reverb.*`, `menu.chorus.*`, `menu.distort-pan-eq.*`, `menu.vocoder.*`, `menu.arpeggiator.*`, `menu.oscillators.*`, `menu.wheels.*` | KEY 9 | `menu.touch-breath.touch-pitch` | from another menu. With page `id` at `on`: the page last used in this menu | none | documented; code (0x3A84) |
| M19 | `menu.vel-trig-sync.*` | KEY 0 | next, wraps |  | none | documented; code (0x3A84) |
| M20 | `menu.delay.*` | KEY 1 | next, wraps |  | none | documented; code (0x3A84) |
| M21 | `menu.reverb.*` | KEY 2 | next, wraps |  | none | documented; code (0x3A84) |
| M22 | `menu.chorus.*` | KEY 3 | next, wraps |  | none | documented; code (0x3A84) |
| M23 | `menu.distort-pan-eq.*` | KEY 4 | next, wraps |  | none | documented; code (0x3A84) |
| M24 | `menu.vocoder.*` | KEY 5 | next, wraps |  | none | documented; code (0x3A84) |
| M25 | `menu.arpeggiator.*` | KEY 6 | next, wraps |  | none | documented; code (0x3A84) |
| M26 | `menu.oscillators.*` | KEY 7 | next, wraps |  | none | documented; code (0x3A84) |
| M27 | `menu.wheels.*` | KEY 8 | next, wraps |  | none | documented; code (0x3A84) |
| M28 | `menu.touch-breath.*` | KEY 9 | next, wraps |  | none | documented; code (0x3A84) |
| M29 | `menu.*` | DEMO | prev, wraps | FUNCTION at SHIFT: the key steps back instead of playing a note | none | documented; code (0x3A5A) |
| M30 | `menu.*` | PORTA/DATA | same | sets the value of the page | none | documented; code (0x3B34) |
| M31 | `program`, `menu.*`, `save`, `utility`, `global.*`, `restore.*`, `confirm.*`, `confirm-2.*`, `tx-channel`, `rx-channel` | any other knob | same | changes the sound and shows its value for about 0.7 s (page `PP`), then what was there before | none | documented; code (0x364C) |
| M32 | `program`, `menu.*` | MODE SELECT | `save` |  | none | documented; code (0x34F0) |
| M33 | `save` | MODE SELECT | `utility` | nothing is saved | none | documented; code (0x34F0) |
| M34 | `utility`, `global.*`, `restore.*`, `confirm.*`, `confirm-2.*` | MODE SELECT | `tx-channel` | closes any menu, abandons a restore; stores the globals | none | documented; code (0x34F0, 0x4976) |
| M35 | `tx-channel` | MODE SELECT | `rx-channel` | stores the globals | none | documented; code (0x34F0, 0x4976) |
| M36 | `rx-channel` | MODE SELECT | `program` | stores the globals. FUNCTION at SHIFT: the menu page last open | none | documented; code (0x34F0, 0x4976) |
| M37 | `save` | three digits | same | sets the destination | none | documented; code |
| M38 | `save` | + | `program` | **overwrites the destination program**; let go of `-` first and finish the number (H11, H12). With FUNCTION at SHIFT you land on the menu page last open. Both dots flash (the right one alone if nothing had changed). Memory protected: the FUNCTION LED flashes for a second, nothing is stored, and the mode goes back to Program all the same | none | documented; code (0x423C, 0x4328: protected) |
| M39 | `save` | hold - | same | while held: the stored program at the **destination number**, so it also previews what would be overwritten | none | documented; code (0x3FDA: the destination) |
| M40 | `save` | DEMO | same | while held: plays a note with that stored program | none | code (0x4056) |
| M41 | `utility`, `global.*` | + | same | memory protect off (FUNCTION LED on). Works with the Global menu open too | none | documented; code (0x3EEA) |
| M42 | `utility`, `global.*` | - | same | memory protect on (FUNCTION LED off) | none | documented; code (0x3EEA) |
| M43 | `utility` | KEY 1–4, 6, 7 or 8 | same | sends a dump: a bank, all banks, the current sound, the globals. By the code the display counts programs (the manual: the bank number flashes); keys and knobs wait. KEY 5 does nothing | none | documented; code (0x2C72) |
| M44 | `utility` | DEMO | `demo` | only with no menu open. **Drops unsaved edits**: the program is loaded again afterwards | none | documented; code (0x4C10) |
| M45 | `demo` | DEMO | `utility` | or when the demo ends. MODE SELECT does nothing in the code, though the manual says it stops the demo too | none | documented; code (0x4C10) |
| M46 | `utility` | KEY 0 | `global.tuning` | with page `id` at `on`: the page last used. **If this menu was closed with M51 since Utility was entered: the page after that one** | none | documented; code (0x3F38) |
| M47 | `global.*` | KEY 0 | next, wraps |  | none | documented; code |
| M48 | `global.*`, `restore.*` | DEMO | prev, wraps |  | none | documented (backwards in menus); code (0x3A5A, 0x3F12) |
| M49 | `confirm.*` | DEMO | prev, wraps | **still armed**, now for the page it steps to | none | code (0x3A5A, 0x3F12) |
| M50 | `restore.*`, `confirm.*`, `confirm-2.*` | KEY 0 | `global.tuning` | with page `id` at `on`: the page last used | none | code (0x3F38) |
| M51 | `global.*`, `restore.*`, `confirm.*`, `confirm-2.*` | KEY 5 | `utility` | any of keys 1–8 closes the menu without sending anything; a second press sends. KEY 5 never sends. Closed from `ci`, the display keeps showing the tempo, and from `iS` or `it` the LEDs stay an input meter, until MODE SELECT or another page | none | code (0x3F20) |
| M52 | `utility`, `global.*` | KEY 9 | `restore.one-program` | with page `id` at `on`: the page last used. After closing with M51: as in M46 | none | documented; code (0x3F48) |
| M53 | `restore.*` | KEY 9 | next, wraps |  | none | documented; code (0x3F48) |
| M54 | `confirm.*`, `confirm-2.*` | KEY 9 | `restore.*` | the next page, no longer armed | none | code (0x3F48) |
| M55 | `restore.*` | + | `confirm.=` |  | none | documented; code (0x3F5E) |
| M56 | `confirm.bank-1`, `confirm.bank-2` | + | `confirm-2.=` |  | none | documented; code (0x3F72) |
| M57 | `confirm.one-program` | + | `program` | **overwrites the selected program** with the factory one, and loads it | none | documented; code (0x43AC) |
| M58 | `confirm.globals` | + | `program` | **resets every global setting**: both channels 1, memory protect on | none | code (0x4440, 0xA326) |
| M59 | `confirm-2.*` | + | `program` | **overwrites 100 programs**. The old sound stays in use until you select a program, and saving it would write the old sound back | none | documented; code (0x43E4) |
| M60 | `tx-channel` | KEY 4+KEY 6 | same | held together, KEY 5 up: sends the factory OS from MIDI OUT (X6 in [midi-undocumented.md](https://wiki.jamtronix.com/a-station/midi-undocumented/index.md)); only sends | none | code (0x3432) |
| M61 | `tx-channel`, `rx-channel` | PORTA/DATA | same | sets the channel. The number keys, `+` and `-` do nothing here | none | documented; code (0x35D0, 0xA240) |
| M62 | `save`, `utility`, `global.*`, `restore.*`, `confirm.*`, `confirm-2.*`, `tx-channel`, `rx-channel` | FUNCTION=SHIFT | same | only changes the second functions of the knobs; also drops an unfinished number | none | code (0x3888) |
| M63 | `off` | power-on: MODE SELECT | `os-update.new-os` |  | none | documented; code (0x12F8) |
| M64 | `os-update.new-os` | DEMO | `os-update.send` | after releasing MODE SELECT; any other key starts the unit normally | none | documented; code (0x1372) |
| M65 | `os-update.send` | send the file | `os-update.receiving` | Novation's `.syx` | the update file | documented; code |
| M66 | `os-update.receiving` | wait | `os-update.done` | every check passed, and the OS is written | none | documented; code (0x1440) |
| M67 | `os-update.receiving` | a bad block | `os-update.block-error` | it stops there; nothing has been written | none | code (0x1794) |
| M68 | `os-update.receiving` | a bad total | `os-update.sum-error` | the same | none | code (0x17A6) |
| M69 | `off` | power-on: DEMO | `os-restore.factory-os` |  | none | code (0x12F8) |
| M70 | `os-restore.factory-os` | DEMO+MODE SELECT | `os-restore.sure` | DEMO still held; letting go of it starts the unit normally | none | code (0x133A) |
| M71 | `os-restore.sure` | MODE SELECT | `os-update.done` | after releasing both: **writes the factory OS over the installed one**; any other key starts the unit normally | none | code (0x1358) |
| M72 | `os-update.*`, `os-restore.*` | switch off | `off` | not while a percentage is counting after the file has arrived: the OS is being written then | none | documented (the end); code |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Select a program | `program` | three digits: bank 1–4, then 00–99 | documented |
| T2 | Edit an effect, the arpeggiator or a wheel depth | its `menu` page | PORTA/DATA; then FUNCTION=NORMAL | documented |
| T3 | Keep an edited sound | `utility` | `+` (the FUNCTION LED comes on), MODE SELECT x4 to `save`, all three digits of the destination, hold `-` to hear what is there now, **let go of `-`**, `+` | documented; code (what `-` plays) |
| T4 | Set the MIDI channels | `rx-channel`, `tx-channel` | PORTA/DATA, **then MODE SELECT**, which stores it | documented; code |
| T5 | Follow an external clock | `global.clock-source` | `A` or `E`; `global.clock-inspector` shows whether a clock arrives | documented; code |
| T6 | Back up the sounds | `utility` | record MIDI OUT, then KEY 6 for all banks, KEY 8 for the globals. The OS notes say KEY 7 for all banks; the code agrees with the manual | documented; code |
| T7 | Receive a bank | `utility` | `+` for memory protect off; go to `program` and select any program of the bank to overwrite; send a single-bank dump. A dump made with KEY 6 (all banks) goes back over banks 1–4 whatever is selected | documented; code |
| T8 | Set the audio input level | `global.input-trim` | with sound coming in, turn until all LEDs but PROGRAM light often | documented |
| T9 | Get one factory sound back | `restore.one-program` | select the program first; memory protect must be off | documented; code (the protection) |
| T10 | Read the OS version | `off` | hold KEY 3 while switching on | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | M38 | overwrites the destination program, with no second question, once memory protect is off | documented; code |
| H2 | M57, M58, M59 | the last `+` of a restore: overwrites one program, all global settings, or 100 programs. With memory protect on nothing is written, but the program or the stored globals are still loaded again, so unsaved changes go | documented; code |
| H3 | M49, and DEMO at the second confirmation | steps to another page but leaves the confirmation armed, so the next `+` acts on the page now shown. At the second one the source is then wrong: from `b1`, `1P` copies whatever lies outside the sound memory over the whole bank, `gL` copies your bank 1 over it, and from `b2` you get `b1`. Memory protect blocks it. **Use KEY 9 or MODE SELECT, never DEMO** | code (0x3F8A, 0x43E4); inferred (what `1P` copies) |
| H4 | `os-update.*`, `os-restore.*`, M71 | replace the installed OS. The restore puts back the OS the unit was made with, which may be older and store things differently ([boot-and-firmware.md](https://wiki.jamtronix.com/a-station/boot-and-firmware/index.md), K1 and K2) | documented (update); code |
| H5 | Anything that loads a program | unsaved edits go without a question: a digit entry, `+` and `-`, a program change over MIDI, **and the demo** | code (0x41D8, 0x4D00) |
| H6 | Save mode, while MIDI is arriving | a program change received there loads a program **and changes the destination** | code (0x4196) |
| H7 | Utility and its Global menu | `+` and `-` switch memory protect even when a menu page is showing; that is where a stray press unprotects the memory | code (0x3EEA) |
| H8 | Leaving Utility, MIDI TX CH or MIDI RX CH | stores all the globals at once, whatever memory protect says. With protect off, the selected program also becomes the one that loads at power-on | documented (channels); code (0x4976) |
| H9 | Local Control off | panel edits are sent but not heard, and on most pages the value shown doesn't move either. A program chosen on the panel is sent but not loaded | code (0x4A98) |
| H10 | The demo | reads no MIDI while it plays | code (0x4C78) |
| H11 | The + key in Save with one or two digits typed | writes to the **previous** destination, not to the number on the display. Digits typed in Program and left unfinished carry over into Save. Type all three | code (0x423C) |
| H12 | The + key in Save while - is still held | writes the stored program over itself, and your edit is lost: the preview and the save share one buffer | code (0x3FDA, 0x423C); inferred (that both keys register) |
| H13 | Sounds and globals arriving over MIDI | with memory protect off, program, bank and globals dumps overwrite the memory **without asking**; a received current sound replaces the one being edited | documented; code |
| H14 | A sequence of moving segments instead of the display | a panel switch stands between two positions, and the keys are ignored. Push the switches fully over | documented; code |

## Remote navigation

**No.** No message presses a key, opens a page or moves the FUNCTION switch, and none reads the display, the mode or the
page [code: the whole receive map and every SysEx type, see [midi-undocumented.md](https://wiki.jamtronix.com/a-station/midi-undocumented/index.md), M1–M5 and S3].
**It is hardly needed**: all 84 menu pages and all of the Global menu but the clock inspector can be set by message.
Only saving to a chosen place (a program dump does it), memory protect, restores and the demo need hands.

| ID | Rule | Tag |
|---|---|---|
| N1 | **Set a page without opening it**: send its message from "Set by MIDI". Ranges and the byte behind each are in [midi-undocumented.md](https://wiki.jamtronix.com/a-station/midi-undocumented/index.md) ("One map for every CC and NRPN") and the manual's lists. If the page is open, its value changes on the display | code (0x4B24, 0x4B62); measured 10 Dec 2026 (68 CCs) |
| N2 | **Read values back** with a dump request for the current sound or the globals ([midi-documented.md](https://wiki.jamtronix.com/a-station/midi-documented/index.md), D1). The globals come from the stored copy, so a change made by NRPN shows only after the mode is left by hand | measured 5 Dec 2026 (the requests); code |
| N3 | **Watch where a person is**: turning PORTA/DATA on a page sends that page's message. Moving OSC SELECT, SOURCE, PWM SOURCE or LFO SELECT sends NRPN 26: bits 0–1 the oscillator, 2–3 the source, 4–5 the PWM source, 6 the LFO, each from 0; the same byte is in a dump of the current sound | code (0x4906, 0x4A54) |
| N4 | **Make the menu keys predictable**: NRPN 47 = 0 sets the `id` page to `oF`, so that the key of another menu always opens its first page. On channel 1: `B0 62 2F 06 00`. The manual gives `oF` as the factory setting; this OS's built-in defaults have `on` | code (0x3A94, 0xA326); documented |
| N5 | NRPN 46 sets how long a knob's value hides the page (`PP`); 0 keeps the display still for a camera | documented; code |
| N6 | **One setting out of a shared message**: NRPN 104–107 carry the field and its value ([midi-undocumented.md](https://wiki.jamtronix.com/a-station/midi-undocumented/index.md), P1–P4) | code |
| N7 | **Know the mode from the lowest LED that is lit.** PROGRAM is lit in every mode and blinks the bank number; the mode's own LED is lit as well. The manual speaks of one LED per mode | code (0xC4E, 0xD62); documented |
| N8 | **LEDs that lie for a moment**: MIDI RX CH and MIDI TX CH flicker in any mode: RX with any channel message on the receive channel and with the unit's own audition notes, TX with panel dumps and with every arpeggiator step, even one that isn't sent. On `iS` and `it` all five are an input meter, filling from SAVE upwards | documented (RX, meter); code (0xC68, 0xD12, 0xD3A) |
| N9 | **Dots that lie**: in `program` the left dot (EDIT) means edited, **but for half a second after a knob turn it means "back at the stored value"**. The right one (WRITE) flashes whenever flash is written, also on leaving a global mode | documented (the two dots); code (0x39CE, 0x3A06, 0x42D8) |
| N10 | **Two names for one thing**: `AL` (KEY 8, KEY 9), `AP` (KEY 6, KEY 9), `FA` (KEY 7, KEY 8), `FL` (KEY 7, KEY 8), `PP` (KEY 4, utility KEY 0), `b1` (KEY 8, utility KEY 9), `b2` (KEY 8, utility KEY 9), `dr` (KEY 1, KEY 7), `du` (KEY 1, KEY 4). Which one you have depends on the key pressed | code |
| N11 | Seen in passing: `rS` = a sound arrived over MIDI, `rg` = globals arrived, a running number = programs arriving or being sent, `uP` then `ud` = sounds being converted on the first start of a new OS, `FA` ↔ `oS` at power-on = running the factory OS. The manual has `--` for an arriving sound | code (0x2A28, 0x2A56, 0x4E60); documented |
| N12 | **When lost**: press MODE SELECT until only PROGRAM is lit (four presses at most), then FUNCTION=NORMAL. That also drops a half-made restore. If MODE SELECT does nothing, the demo is playing: press DEMO | code |
| N13 | **To reach a page from an unknown one**: press the key of some other menu, then the key you want, and go on pressing it until the name shows | documented; code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Only the tuning and clock source pages, the dump requests and the OS update have been used on a unit. Most worth a look: the PROGRAM LED in other modes (N7), the DEMO key during a restore (H3, with a worthless bank only), `td` on page `EE` |
| Q2 | What a restore shows while it waits: the code flashes the page's name; the manual says the number of the destination |
| Q3 | The manual ends the demo with MODE SELECT too; the code reads only DEMO |
| Q4 | The manual's names for two pages are `cI` and `PI` (LFO start); the code has `ck` and `Pk`. It shows program 108 as `08`; the code leaves the first digit blank |
