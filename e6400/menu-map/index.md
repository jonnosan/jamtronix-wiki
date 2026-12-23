# E-mu E6400: menu map

Every screen, soft-key row and dialog we know of on the E-mu E6400 Classic, for **EOS 4.62**, the last Classic OS. The
first two levels (about 100 screens) were walked on a unit by remote key presses on 17 Dec 2026; that unit ran the
patched build [EOS 4.63](https://wiki.jamtronix.com/e6400/eos-4.63/index.md). Its menus show no difference: the labels seen agree with 4.62's own menu table
wherever that has them, and only the version number and the free preset memory differ. Rows dated 11, 12 or 16 Dec are
from the same unit on 4.62 itself. Deeper pages are from E-mu's EOS 4.0 manual and its 4.01 and 4.6 addenda (tag
`documented`) and from 4.62's menu table (tag `code`); **those have not been pressed**. The Ultra models have more:
effects pages, Beat Munger, MIDI triggers.

The format is explained in [the template](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/menu-map.md); `python3 menumap.py route e6400 STATE` prints a
route with the bytes to send. Sources: [sources.md](https://wiki.jamtronix.com/e6400/sources/index.md).

## Panel

Codes are decimal, for the press message in N3 of [Remote navigation](#remote-navigation). Every key there can be
pressed by SysEx; nothing in stock EOS stops a remote key from doing what the real one does, erasing included.

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Preset Manage, Sample Manage, Preset Edit, Sample Edit, Master, Disk | the six modules. The key lights; the same key again leaves | codes 88, 89, 90, 91, 92, 93 | measured 17 and 23 Dec 2026 (leaving: Master and Disk only); documented |
| C2 | F1–F6 | the soft keys: what the bottom line of the screen says. They **change when a ▲ key is pressed**. On a settings page with no labels they jump to its fields | codes 98, 100, 102, 104, 106, 108 | measured 17 Dec 2026; documented (the fields) |
| C3 | Exit | back one level, or out of a dialog without acting. On the main screen it does nothing | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026; documented |
| C4 | Enter | in the disk browser one level down; confirms a typed number; held while turning the wheel: fine steps on waveform pages | `F0 18 7F 00 00 40 6D 00 01 F7 F0 18 7F 00 00 40 6D 00 00 F7` | documented |
| C5 | Previous Page, Next Page | the pages of a group; their LEDs show whether there is one. On the single-preset screen ten presets back or on | codes 105, 107 | documented |
| C6 | cursor keys | from field to field. In a name: up adds a space, down deletes one. On waveform pages left and right find the next zero crossing | codes 110 up, 111 left, 112 right, 113 down | measured 11 Dec 2026; documented |
| C7 | data wheel | the field's value, or the preset or sample shown | one step up `F0 18 7F 00 00 41 00 00 01 00 F7`, one down `F0 18 7F 00 00 41 00 00 7F 01 F7` | documented; code (remote) |
| C8 | DEC/No, INC/Yes | the same, one step; values stop at their ends | codes 114, 115 | measured 11 Dec 2026; documented |
| C9 | keypad 0–9 | a number for the field, or letters in a name. A preset number needs three digits or Enter | codes 126, 116–124 | measured 17 Dec 2026 (1, 3, 5 and 8); documented |
| C10 | +/− (Lock) | on the preset screen: fixes the first digits, so that two or one are enough | code 125 | documented |
| C11 | decimal point (Set/Shift) | held: the second function of the Assignable Keys, of Save, of some keypad keys; picks a voice with a played key in Preset Edit | code 127 | documented |
| C12 | Assignable Keys 1–3 | each opens one screen of your choice, another with the decimal point held. **Held alone for 2 s: takes the screen showing.** From the factory, with the point: Sequencer, Effects, SoundSprint | codes 95, 96, 99 | documented |
| C13 | Audition | plays the Audition Key with the preset, or the raw sample on a sample screen | code 101 | documented |
| C14 | Volume | analogue outputs | none | documented |
| C15 | floppy drive | banks, MIDI, WAVE and AIFF files, OS updates | none | documented |

### How the soft keys work

The bottom line holds six labels, F1 to F6. In the labels below, `–` is a blank key and `·` only separates.

- **▲ changes the row and nothing else.** The page above stays the same. Exit brings the old row back.
- **… opens a dialog**, as a rule. Three exceptions: Dump… in Preset Manage acts at once, with no dialog [measured 17 Dec 2026], and
  New… for a voice and NewSZ… for a zone add one at once [documented].
- **No dots**: a page, or an action at once. Nothing on the screen says which.
- **Dialogs** have Cancel on F1 and OK, Save, Load or Dump on F6; questions with three answers have Yes on F6, No on F5 and
  Cancel on F1 [documented; code]. Exit is Cancel [measured 17 Dec 2026].
- **The EOS 4.0 manual's text gives wrong F numbers in places** (its pictures of the screens agree with the code), so read the
  label on the screen before you press [documented; code].
- **The main mixer shows no row** until F6, the left arrow, is pressed. F2 did nothing before that
  [measured 17 Dec 2026].

In 4.62's menu table (0x46032, 219 records of 18 bytes) the items of a row stand in the order of the screen, F1 first.
But a row can start anywhere in the table's counting by sixes: in Master, Preset Manage, Sample Manage, Sample Edit
and the two sequencer screens Utils▲ falls on the fourth to sixth place, yet it is F1 on the screen [code;
measured 17 Dec 2026 (but for Sequence Manage)]. So count from the module's first item, not in sixes. The main screen's rows,
SZone▲ and the Disk rows aren't in the table at all [code].

## Overview

```mermaid
stateDiagram-v2
    off --> main_multi: power on
    off --> power_update: OS floppy in the drive
    main_multi --> main_row: F6 arrow
    main_row --> main_mode: F6 Mode
    main_mode --> main_single: F1 Whole
    main_mode --> main_arp: F5 Arp
    main_row --> bank_load: F4 Load
    main_row --> bank_save: F5 Save
    main_multi --> master: Master
    main_multi --> preset_manage: Preset Manage
    main_multi --> sample_manage: Sample Manage
    main_multi --> preset_edit: Preset Edit
    main_multi --> sample_edit: Sample Edit
    main_multi --> disk: Disk
    master --> setup: F3 Setup
    master --> midi: F6 MIDI
    master --> flash: F2 Bank then F6 Flash
    master --> tests: F1 Utils then F5 Tests
    tests --> running_test: a test key
    master --> seq: F5 Seq
    seq --> main_multi: Exit
    seq --> seq_setup: F3 Setup
    sample_manage --> sampling: F3 New
    preset_edit --> voice_edit: F6 EditVce
    sample_edit --> sample_tool: a tool key
    disk --> bank_load: F4 Load
    disk --> bank_save: F5 Save
```

Exit leads back from each module to the main screen, and pressing the module's key again does too. `main.single` takes
the place of `main.multi` in Omni and Poly mode.

## States

`main.multi` is the main screen of a unit in Multi mode, as walked. In the paths, `F1 Utils▲` means press F1, which
then reads Utils▲. A path that begins with Sample Edit needs one Exit more if the notice comes up. `Next Page to
page`: press it until the page shows.

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `main.multi` | the mixer: channels 1–16 with submix, pan and volume; bottom line: the channel's preset (`Disabled` if none), `V:`, `P:`, `M:` and a left arrow in the F6 box | (home) | preset, volume, pan and submix of the channel | measured 17 Dec 2026; documented |
| S2 | `main.row` | the mixer with `Seq · SetBCh · View · Load… · Save… · Mode▲` instead of the bottom line | F6 arrow | – | measured 17 Dec 2026 |
| S3 | `main.mode` | `Whole · Layer · Split · – · Arp · Multi`; F4 blank | F6 arrow, F6 Mode▲ | how the keyboard and MIDI channels are used | measured 17 Dec 2026 |
| S4 | `main.mode-split` | the same row with SetSplit on F4 | F6 arrow, F6 Mode▲, F3 Split, F6 Mode▲ | as `main.mode` | documented; inferred (that it shows only in Split mode) |
| S5 | `main.single` | one preset, number and name large, its neighbours in the top corners. F4 Load, F5 Save, F6 Mode; Sprint on F2 or F3 (the manual gives both) | F6 arrow, F6 Mode▲, F1 Whole | the preset. This is the main screen in Omni and Poly mode, after power-on too | documented |
| S6 | `main.layer` | two presets, the one being edited in bold | F6 arrow, F6 Mode▲, F2 Layer | both presets and their transposition (left and right cursor) | documented |
| S7 | `main.split` | two presets, upper above lower, the one being edited in bold | F6 arrow, F6 Mode▲, F3 Split | as Layer | documented |
| S8 | `main.split-key` | a request to play a key | F6 arrow, F6 Mode▲, F3 Split, F6 Mode▲, F4 SetSplit | the lowest key of the upper preset | documented; inferred (the second F6) |
| S9 | `main.arp` | the arpeggiator's soft keys: off, octaves, direction, division, tempo, go back; in Multi mode a window with the same functions | F6 arrow, F6 Mode▲, F5 Arp | octaves 0–3, direction, note division; triplets in Multi mode only | documented |
| S10 | `main.arp-tempo` | the tempo, with Done, tap, resync and OK | F6 arrow, F6 Mode▲, F5 Arp, F5 Tempo… | tempo, Key Sync or Free Run. The clock is the sequencer's | documented |
| S11 | `mix-list.main` | `Multimode`, the mixer as a list of channels; `Seq · SetBCh · View · Load… · Save… · Mode▲` always shows | F6 arrow, F3 View | preset, volume, pan, submix; the wheels and controllers further right | measured 17 Dec 2026; documented |
| S12 | `mix-list.second` | controllers A–L of each channel. On the RFX models, by the code, the effects mixer | F6 arrow, F3 View, Next Page | – | measured 17 Dec 2026; code; inferred (the RFX models) |
| S13 | `mix-list.third` | by the code, on the RFX models only: controllers A–L of each channel | F6 arrow, F3 View, Next Page x2 | – | code (the page exists); inferred (the content) |
| S14 | `bank-load.choose` | `Drive`, `Folder`, `Bank`; `Cancel · – · – · Merge · – · Load` | Disk, F2 Browse, F1 Drives, F4 Load… | what to load | measured 17 Dec 2026 |
| S15 | `bank-load.confirm` | `Destroys current RAM bank… continue?` `Cancel`, `OK` | Disk, F2 Browse, F1 Drives, F4 Load…, F6 Load | – | measured 17 Dec 2026 |
| S234 | `bank-load.browser-confirm` | `Destroys current RAM bank… continue?` `Cancel · – · – · Merge · – · Load` | Disk, F2 Browse, F3 Banks, F4 Load… | – | documented; code |
| S16 | `bank-save.choose` | drive, folder and bank; starts on the bank last loaded | Disk, F2 Browse, F1 Drives, F5 Save… | where to save | documented |
| S17 | `bank-save.formats` | as `bank-save.choose` with a choice of sample formats | Disk, F2 Browse, F1 Drives, .+F5 Save… | EIIIx, WAVE or AIFF: samples only, no presets | documented |
| S18 | `master.memory` | `Memory`: total and used of Resident, Preset and Sample; `Utils▲ · Bank▲ · Setup▲ · FX▲ · Seq · MIDI▲`. F4 is grey without an effects card | Master | – | measured 17 Dec 2026; documented |
| S19 | `master.utils` | `AsnKy… · ChVol… · Tones… · Recal… · Tests▲ · About…` | Master, F1 Utils▲ | – | measured 17 Dec 2026; documented |
| S20 | `master.assignable-keys` | `Assignable Keys`: `Key#1`–`3`, `SKey#1`–`3`; `Cancel`, `Save` | Master, F1 Utils▲, F1 AsnKy… | the screen each Assignable Key opens, alone and with the decimal point held | measured 17 Dec 2026; documented |
| S21 | `master.channel-volume` | `Channel Volume`: a bar for every voice channel; no soft keys | Master, F1 Utils▲, F2 ChVol… | – | measured 17 Dec 2026; documented |
| S22 | `master.tones` | `Reference Tones`; `Cancel`, `Save`. **The tone sounds all the time this is open** | Master, F1 Utils▲, F3 Tones… | Frequency, Gain, Waveform, Submix. The volume knob has no effect on it | measured 17 Dec 2026; documented |
| S23 | `master.recalibrate` | requests to move the volume control, then the wheel; `Cancel`, `OK` | Master, F1 Utils▲, F4 Recal… | the limits of the two controls; needs hands | documented |
| S24 | `master.about` | `Emulator Operating System`, `SW version:`; `Cancel · – · – · Config · Sounds · Credits` | Master, F1 Utils▲, F6 About… | – | measured 17 Dec 2026; documented |
| S25 | `master.about-config` | the hardware fitted: voice channels, memory, options | Master, F1 Utils▲, F6 About…, F4 Config | – | measured 11 Dec 2026; documented |
| S26 | `master.about-sounds` | how to order sounds | Master, F1 Utils▲, F6 About…, F5 Sounds | – | documented |
| S27 | `master.about-credits` | names | Master, F1 Utils▲, F6 About…, F6 Credits | – | documented |
| S28 | `master.bank` | `Erase… · Name… · Auto… · – · – · Flash▲` | Master, F2 Bank▲ | – | measured 17 Dec 2026 |
| S29 | `master.bank-erase` | a question: erase all presets and samples | Master, F2 Bank▲, F1 Erase… | – | documented |
| S30 | `master.bank-name` | `Enter bank name:`; `Cancel`, `OK` | Master, F2 Bank▲, F2 Name… | the RAM bank's name | measured 17 Dec 2026; documented |
| S31 | `master.bank-auto` | `Bank Auto-Load`; `Cancel`, `Save` | Master, F2 Bank▲, F3 Auto… | Drive, Folder and Bank to load at power-on, or off | measured 17 Dec 2026; documented |
| S32 | `flash.menu` | `Erase… · Compact · RAM->F · F->RAM` | Master, F2 Bank▲, F6 Flash▲ | – | code; documented |
| S33 | `flash.erase` | a question; `Cancel`, `OK` | Master, F2 Bank▲, F6 Flash▲, F1 Erase… | – | documented |
| S34 | `flash.compact` | a question; `Cancel`, `OK` | Master, F2 Bank▲, F6 Flash▲, F2 Compact | – | documented |
| S35 | `flash.ram-to-flash` | a warning; `Cancel`, `OK` | Master, F2 Bank▲, F6 Flash▲, F3 RAM->F | – | documented |
| S36 | `flash.flash-to-ram` | a warning; `Cancel`, `OK` | Master, F2 Bank▲, F6 Flash▲, F4 F->RAM | – | documented |
| S37 | `master.setup` | `Tune · Output · Misc · SCSI · Import · Memory` | Master, F3 Setup▲ | – | measured 17 Dec 2026 |
| S38 | `setup.tuning` | `Tuning` | Master, F3 Setup▲, F1 Tune | Tuning Offset, Transposition, Audition Key, Synth Attack | measured 17 Dec 2026; documented |
| S39 | `setup.output` | `Output` | Master, F3 Setup▲, F2 Output | Headroom, Output Boost, Output Format, Output clock. AES Boost and a second format are grey without the hardware | measured 17 Dec 2026; documented |
| S40 | `setup.misc` | `Miscellaneous` | Master, F3 Setup▲, F3 Misc | Contrast, Wrap field selection, Screen Saver, Zero X threshold, Undo/Redo enabled; Enable Sound ROM (grey) | measured 17 Dec 2026; documented |
| S41 | `setup.scsi` | `SCSI / Disk` | Master, F3 Setup▲, F4 SCSI | SCSI ID, SCSI termination, Avoid Host on ID, Drive Saver, Disk Button goes to (Last or Sprint) | measured 17 Dec 2026; documented |
| S42 | `setup.import` | `Import Options` | Master, F3 Setup▲, F5 Import | Combine L/R into stereo, Akai/Ensoniq conversion, Adjust Akai/Ensoniq fractional loops, Foreign sampler SCSI ID | measured 17 Dec 2026; documented |
| S43 | `setup.memory` | `Memory Configuration`, the only one of the six with `Cancel` and `Save` | Master, F3 Setup▲, F6 Memory | Preset Memory, Sequence Memory | measured 17 Dec 2026; documented |
| S44 | `master.midi` | `Mode · Cntrls1 · Cntrls2 · Prefs1 · Prefs2` | Master, F6 MIDI▲ | – | measured 17 Dec 2026 |
| S45 | `midi.mode` | `MIDI Mode` | Master, F6 MIDI▲, F1 Mode | Basic Channel, MIDI mode (Omni, Poly, Multi), MIDI Device ID | measured 17 Dec 2026; documented |
| S46 | `midi.controllers1` | `MIDI Controllers 1` | Master, F6 MIDI▲, F2 Cntrls1 | the controller for Pitch, Mod, Pressure, Pedal and Switch 1–3 | measured 17 Dec 2026; documented |
| S47 | `midi.controllers2` | `MIDI Controllers 2` | Master, F6 MIDI▲, F3 Cntrls2 | the controllers for MidiA–MidiL | measured 17 Dec 2026; documented |
| S48 | `midi.preferences1` | `MIDI Preferences` | Master, F6 MIDI▲, F4 Prefs1 | Velocity Curve, Ctrl#7 Sensitivity, Ctrl#7 Curve, Global pedal override | measured 17 Dec 2026; documented |
| S49 | `midi.preferences2` | `MIDI Preferences 2` | Master, F6 MIDI▲, F5 Prefs2 | Rcv Program Change, Send Program Change, Magic load preset | measured 17 Dec 2026; documented |
| S50 | `master.fx` | `FxA · FxB · Setup`; **effects card only** | Master, F4 FX▲ | – | code; documented |
| S51 | `fx.a` | master effect A | Master, F4 FX▲, F1 FxA | type, decay, damping, amounts per output | documented; code |
| S52 | `fx.b` | master effect B | Master, F4 FX▲, F2 FxB | type and its settings | documented; code |
| S53 | `fx.setup` | effects setup | Master, F4 FX▲, F3 Setup | effects on or bypassed; what controls them in Multi mode | documented; code |
| S54 | `tests.password` | `Diagnostics password:`; `Cancel`, `OK` | Master, F1 Utils▲, F5 Tests▲ | – | measured 17 Dec 2026; documented |
| S55 | `tests.password-typed` | the same with `1 3 5 8` | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8 | – | measured 17 Dec 2026; documented |
| S56 | `tests.menu` | `More▲ · Panel · RAM · Jacks · Auto · Serial` | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK | – | measured 17 Dec 2026 |
| S57 | `tests.more` | `HD▲ · Flop▲ · – · FX RAM · S.Simm · InitEE…` | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F1 More▲ | – | measured 17 Dec 2026 |
| S58 | `tests.hard-disk` | `HDsel · HDread · HDwrite · HDmedia · HDres · HDcsum` | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F1 More▲, F1 HD▲ | – | code |
| S59 | `tests.floppy` | `Read · Write` | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F1 More▲, F2 Flop▲ | – | measured 17 Dec 2026 |
| S60 | `tests.floppy-read` | `VERIFY FLOPPY`, `Insert Test Floppy`; `Cancel`, `OK` | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F1 More▲, F2 Flop▲, F1 Read | – | measured 17 Dec 2026 |
| S61 | `tests.init-eeprom` | a question: initialise the EEPROM | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F1 More▲, F6 InitEE… | – | documented |
| S62 | `running-test.panel` | all pixels, the backlight, then the name of each button and the value of each control | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F2 Panel | –; it leaves the contrast at zero | documented |
| S238 | `tests.ram-question` | a warning that the RAM bank will be lost; `Cancel`, `OK` | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F3 RAM | – | documented; code |
| S239 | `tests.auto-question` | a warning; `Cancel`, `OK` | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F5 Auto | – | documented; code |
| S240 | `tests.hd-write-question` | a warning; `Cancel`, `OK` | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F1 More▲, F1 HD▲, F3 HDwrite | – | documented; code |
| S241 | `tests.hd-write-question-2` | a second warning; `Cancel`, `OK` | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F1 More▲, F1 HD▲, F3 HDwrite, F6 OK | – | code |
| S63 | `running-test.ram` | `cRAM` passes, then `gRAM` passes | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F3 RAM, F6 OK | – | documented |
| S64 | `running-test.jacks` | a letter for each Sub jack, capital with a plug in | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F4 Jacks | – | documented |
| S65 | `running-test.auto` | a cycle of CPU RAM, sound RAM, SCSI disk and floppy | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F5 Auto, F6 OK | – | documented |
| S66 | `running-test.serial` | MIDI OUT to MIDI IN loop, with an RS-232 part that has no connector | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F6 Serial | – | measured 17 Dec 2026; documented |
| S67 | `running-test.floppy-read` | pass, hard and soft error counts; pass after pass | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F1 More▲, F2 Flop▲, F1 Read, F6 OK | – | measured 17 Dec 2026; documented |
| S237 | `tests.floppy-write` | `Insert Test Floppy`; `Cancel`, `OK` | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F1 More▲, F2 Flop▲, F2 Write | – | code |
| S68 | `running-test.floppy-write` | the same, writing | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F1 More▲, F2 Flop▲, F2 Write, F6 OK | – | documented; code |
| S69 | `running-test.fx-ram` | a test of the effects memory | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F1 More▲, F4 FX RAM | – | documented |
| S70 | `running-test.sound-simm` | flash sound SIMM: duplicate, compare, two checksums | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F1 More▲, F5 S.Simm | – | documented |
| S71 | `running-test.hd-select` | choice of the drive to test | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F1 More▲, F1 HD▲, F1 HDsel | the drive | documented |
| S72 | `running-test.hd-read` | reads the whole disk over and over | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F1 More▲, F1 HD▲, F2 HDread | – | documented |
| S73 | `running-test.hd-write` | writes, reads back and compares the whole disk | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F1 More▲, F1 HD▲, F3 HDwrite, F6 OK, F6 OK | – | documented |
| S74 | `running-test.hd-media` | the disk's defect list | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F1 More▲, F1 HD▲, F4 HDmedia | – | documented |
| S75 | `running-test.hd-result` | the last operation's sense key, sense code and sector | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F1 More▲, F1 HD▲, F5 HDres | – | documented |
| S76 | `running-test.hd-checksum` | a checksum of the disk, against a stored one | Master, F1 Utils▲, F5 Tests▲, 1-3-5-8, F6 OK, F1 More▲, F1 HD▲, F6 HDcsum | – | documented |
| S77 | `preset-manage.main` | `Preset Manage`: preset, size; `Utils▲ · Name… · New… · Copy… · Export… · Info…` | Preset Manage | the current preset | measured 17 Dec 2026; documented |
| S78 | `preset-manage.utils` | `Erase… · Dump…` | Preset Manage, F1 Utils▲ | – | measured 17 Dec 2026 |
| S79 | `preset-manage.erase` | a question; `Cancel`, `OK` | Preset Manage, F1 Utils▲, F1 Erase… | – | documented |
| S236 | `preset-manage.erase-samples` | `Erase samples also?`; `Cancel · – · – · – · No · Yes` | Preset Manage, F1 Utils▲, F1 Erase…, F6 OK | – | code |
| S80 | `preset-manage.name` | `Enter preset name:`; `Cancel`, `OK` | Preset Manage, F2 Name… | the name | measured 17 Dec 2026; documented |
| S81 | `preset-manage.new` | `Select destination preset…`; `Cancel`, `OK` | Preset Manage, F3 New… | the number | measured 17 Dec 2026; documented |
| S82 | `preset-manage.copy` | `Select destination preset…`; `Cancel`, `OK`: **the same text as New…** | Preset Manage, F4 Copy… | the number | measured 17 Dec 2026; documented |
| S83 | `preset-manage.export` | `Drive`, `Folder`, `Bank`; `Cancel`, `OK` | Preset Manage, F5 Export… | where to | measured 17 Dec 2026; documented |
| S84 | `preset-manage.info` | type, size, samples, links; `OK` | Preset Manage, F6 Info… | – | measured 17 Dec 2026; documented |
| S85 | `sample-manage.main` | `Sample Manage`: sample, length, side, rate; `Utils▲ · Name… · New · Place · Export… · Info…` | Sample Manage | the current sample | measured 17 Dec 2026; documented |
| S86 | `sample-manage.utils` | `Erase… · Copy… · Dump… · Defrag…` | Sample Manage, F1 Utils▲ | – | measured 17 Dec 2026 |
| S87 | `sample-manage.erase` | a question; `Cancel`, `OK` | Sample Manage, F1 Utils▲, F1 Erase… | – | documented |
| S88 | `sample-manage.erase-defrag` | `De-fragment after erase?`; `Cancel · – · – · – · No · Yes` | Sample Manage, F1 Utils▲, F1 Erase…, F6 OK | – | documented; code |
| S89 | `sample-manage.copy` | `Select destination sample…`; `Cancel`, `OK` | Sample Manage, F1 Utils▲, F2 Copy… | the number | measured 17 Dec 2026; documented |
| S90 | `sample-manage.dump` | `MIDI Sample Dump`; `Cancel`, `Dump` | Sample Manage, F1 Utils▲, F3 Dump… | Direction (Receive, Transmit), Side, Sample | measured 17 Dec 2026; documented |
| S243 | `sample-manage.waiting` | `Waiting to receive…`, with Abort | Sample Manage, F1 Utils▲, F3 Dump…, F6 Dump | – | code |
| S91 | `sample-manage.defrag` | `De-fragment sample memory?` `Cancel`, `OK` | Sample Manage, F1 Utils▲, F4 Defrag… | – | measured 17 Dec 2026; documented |
| S92 | `sample-manage.name` | `Enter sample name:`; `Cancel`, `OK` | Sample Manage, F2 Name… | the name | measured 17 Dec 2026; documented |
| S93 | `sample-manage.place` | group, original, low and high key; `Place` on F6. The PAGE keys lead on to Create New Sample and Export | Sample Manage, F4 Place | where the sample goes in the preset | documented |
| S94 | `sample-manage.export` | `Drive`, `Folder`, `Bank`; `Cancel · as EIIIx · as EIV · as WAVE · as AIFF · OK` | Sample Manage, F5 Export… | where to and which format (WAVE and AIFF: floppy only) | measured 17 Dec 2026; documented |
| S95 | `sample-manage.info` | length, rate, loop, size; `OK` | Sample Manage, F6 Info… | – | measured 17 Dec 2026; documented |
| S96 | `sampling.create` | `Create Sample` with two live input meters; F4 Key, F5 Arm, F6 Force | Sample Manage, F3 New | Thresh, Input, Monitor, ADC Gain, Source, Length, Trig Key and channel; Dither | measured 11 Dec 2026; documented (Dither) |
| S97 | `sampling.key-armed` | `Armed on MIDI…` with the channel and note | Sample Manage, F3 New, F4 Key | – | measured 12 Dec 2026 |
| S98 | `sampling.armed` | armed, waiting for a sound | Sample Manage, F3 New, F5 Arm | – | measured 11 Dec 2026 |
| S99 | `sampling.recording` | recording until Length runs out | Sample Manage, F3 New, F6 Force | – | measured 11 Dec 2026 |
| S100 | `sampling.take` | the take: F1 Dispose, F4 Keep, F6 Place | Sample Manage, F3 New, F6 Force, Length runs out | Truncate, Normalize, Loop, Orig (key), Target (preset), group and range | measured 11 Dec 2026; documented (group, range) |
| S101 | `preset-edit.global.parms` | the preset's globals; F6 is Edit All | Preset Edit, F3 Global | Transpose, Volume, initial controllers A–D | documented |
| S102 | `preset-edit.global.effect-a` | preset effect A | Preset Edit, F3 Global, Next Page | type and amounts | documented; code |
| S103 | `preset-edit.global.effect-b` | preset effect B | Preset Edit, F3 Global, Next Page x2 | type and amounts | documented; code |
| S104 | `preset-edit.links.main` | list of links | Preset Edit, F4 Links | linked preset or MIDI channel, volume, pan, transposition, fine tuning | documented; code |
| S105 | `preset-edit.links.key` | key ranges of the links | Preset Edit, F4 Links, Next Page | low, high, fades | documented; code |
| S106 | `preset-edit.links.velocity` | velocity ranges of the links | Preset Edit, F4 Links, Next Page x2 | low, high, fades | documented; code |
| S107 | `preset-edit.links.midi-filters` | which controllers each link ignores | Preset Edit, F4 Links, Next Page x3 | an X per controller | documented; code |
| S108 | `preset-edit.voices.main` | `Voices-Main`: voices and samples; `Utils▲ · SZone▲ · Global · Links · Voices · EditVce` | Preset Edit, F5 Voices | sample, group, volume, pan, coarse and fine tuning, transposition, original key | measured 17 Dec 2026; documented |
| S109 | `preset-edit.voices.key` | key ranges of the voices | Preset Edit, F5 Voices, Next Page | low, high, fades | measured 17 Dec 2026; documented |
| S110 | `preset-edit.voices.velocity` | velocity ranges | Preset Edit, F5 Voices, Next Page x2 | low, high, fades | measured 17 Dec 2026; documented |
| S111 | `preset-edit.voices.realtime` | ranges for a realtime controller | Preset Edit, F5 Voices, Next Page x3 | low, high, fades | measured 17 Dec 2026; documented |
| S112 | `preset-rows.voice-utils` | `New… · Replace · Delete… · Copy… · Split… · SoloVce` | Preset Edit, F5 Voices, F1 Utils▲ | – | measured 17 Dec 2026 |
| S113 | `preset-rows.sample-zones` | `NewSZ… · GetMS… · Delete… · Copy… · Combine… · Expand…`, greyed where they don't apply, Copy… always so far | Preset Edit, F5 Voices, F2 SZone▲ | – | measured 17 Dec 2026; documented |
| S114 | `preset-rows.link-utils` | New…, Delete, Copy, Subsume | Preset Edit, F4 Links, F1 Utils▲ | – | documented |
| S115 | `preset-dialog.delete-voice` | a question | Preset Edit, F5 Voices, F1 Utils▲, F3 Delete… | – | documented |
| S116 | `preset-dialog.copy-voice` | `Copy Voice`; `Cancel`, `OK` | Preset Edit, F5 Voices, F1 Utils▲, F4 Copy… | Source Preset, Source Voice, Dest Preset | measured 17 Dec 2026; documented |
| S117 | `preset-dialog.split-voice` | `Split Voice`; `Cancel`, `OK` | Preset Edit, F5 Voices, F1 Utils▲, F5 Split… | Split key | measured 17 Dec 2026; documented |
| S118 | `preset-dialog.get-multisample` | source preset and multisample | Preset Edit, F5 Voices, F2 SZone▲, F2 GetMS… | where the samples come from | documented |
| S119 | `preset-dialog.delete-zone` | a question | Preset Edit, F5 Voices, F2 SZone▲, F3 Delete | – | documented |
| S120 | `preset-dialog.combine` | the group, then a warning | Preset Edit, F5 Voices, F2 SZone▲, F5 Combine | the group | documented |
| S121 | `preset-dialog.expand` | the group | Preset Edit, F5 Voices, F2 SZone▲, F6 Expand… | the group | documented |
| S122 | `preset-dialog.delete-link` | a question | Preset Edit, F4 Links, F1 Utils▲, F3 Delete | – | documented; inferred (the F key) |
| S123 | `preset-dialog.copy-link` | source and destination | Preset Edit, F4 Links, F1 Utils▲, F4 Copy | presets and link | documented |
| S124 | `voice-edit.tuning.parameters` | voice tuning | Preset Edit, F5 Voices, F6 EditVce, F2 Tuning | transposition, coarse and fine tuning, non-transpose | documented; code |
| S125 | `voice-edit.tuning.modifiers` | voice modifiers | Preset Edit, F5 Voices, F6 EditVce, F2 Tuning, Next Page to page | chorus, delay, start offset | documented; code |
| S126 | `voice-edit.tuning.setup` | voice setup | Preset Edit, F5 Voices, F6 EditVce, F2 Tuning, Next Page to page | glide, solo mode, assign group, latch | documented; code |
| S127 | `voice-edit.amp.amplifier` | `Amplifier`, the voices selected at the top right; `Utils▲ · Tuning · Amp/Filt · Lfo/Aux · Cords` | Preset Edit, F5 Voices, F6 EditVce, F3 Amp/Filt | Volume, Pan, Amp Env Depth, Submix | measured 17 Dec 2026; documented |
| S128 | `voice-edit.amp.envelope` | amplitude envelope | Preset Edit, F5 Voices, F6 EditVce, F3 Amp/Filt, Next Page to page | six stages | documented; code |
| S129 | `voice-edit.amp.filter` | filter | Preset Edit, F5 Voices, F6 EditVce, F3 Amp/Filt, Next Page to page | type, frequency or morph, resonance | documented; code |
| S130 | `voice-edit.amp.filter-envelope` | filter envelope | Preset Edit, F5 Voices, F6 EditVce, F3 Amp/Filt, Next Page to page | six stages | documented; code |
| S131 | `voice-edit.lfo.lfo1` | LFO 1 | Preset Edit, F5 Voices, F6 EditVce, F4 Lfo/Aux | shape, rate, delay, variation, sync | documented; code |
| S132 | `voice-edit.lfo.lfo2` | LFO 2 and the two lag processors | Preset Edit, F5 Voices, F6 EditVce, F4 Lfo/Aux, Next Page to page | the same; two lag times | documented; code |
| S133 | `voice-edit.lfo.aux-envelope` | auxiliary envelope | Preset Edit, F5 Voices, F6 EditVce, F4 Lfo/Aux, Next Page to page | six stages | documented; code |
| S134 | `voice-edit.cords.00-05` | patch cords 00–05 | Preset Edit, F5 Voices, F6 EditVce, F5 Cords | source, destination, amount of each | documented; code |
| S135 | `voice-edit.cords.06-11` | patch cords 06–11 | Preset Edit, F5 Voices, F6 EditVce, F5 Cords, Next Page to page | source, destination, amount of each | documented; code |
| S136 | `voice-edit.cords.12-17` | patch cords 12–17 | Preset Edit, F5 Voices, F6 EditVce, F5 Cords, Next Page to page | source, destination, amount of each | documented; code |
| S137 | `voice-edit.cords.18-23` | patch cords 18–23 | Preset Edit, F5 Voices, F6 EditVce, F5 Cords, Next Page to page | source, destination, amount of each | documented; code |
| S138 | `voice-dialog.utils` | `VSelect · Copy… · Delete · *Auto* · *Set* · SoloVce`; F4 also reads `*Manual*`, F6 `SoloOff` | Preset Edit, F5 Voices, F6 EditVce, F1 Utils▲ | – | documented; code |
| S139 | `voice-dialog.select` | a keyboard with the voices; Cancel, Isolate, Auto or Manual, All, OK | Preset Edit, F5 Voices, F6 EditVce, F1 Utils▲, F1 VSelect | the group and the voices to edit, or a key range | documented |
| S140 | `voice-dialog.copy` | destination preset; then the starting key and a group offset | Preset Edit, F5 Voices, F6 EditVce, F1 Utils▲, F2 Copy… | where the voices go | documented |
| S242 | `preset-dialog.subsume` | `Subsume Link into Voices`: `Starting Group`; `Cancel`, `OK` | Preset Edit, F4 Links, F1 Utils▲, F5 Subsume… | the first group for the voices | documented |
| S235 | `voice-dialog.delete` | a question; `Cancel`, `OK` | Preset Edit, F5 Voices, F6 EditVce, F1 Utils▲, F3 Delete | – | documented; code |
| S141 | `sample-edit.main` | `Sample Edit`: sample, length, side, rate; `Utils▲ · Tools1▲ · Tools2▲ · Tools3▲ · Tools4▲ · UNDO!`. F6 is grey until an edit, then `UNDO!` or `REDO!` | Sample Edit | the current sample | measured 17 Dec 2026; documented |
| S142 | `sample-edit.notice` | a box with the first faulty sample **of the whole bank** and its fault, such as `Mono Start Zero!!`, and `OK`. Also comes before the sample tools; Exit then goes on into the module or tool | Sample Edit | – | measured 17 Dec 2026; code (the whole bank, the tools) |
| S143 | `sample-edit.utils` | `Cut · Copy · Paste · Trunc · Taper` | Sample Edit, F1 Utils▲ | – | measured 17 Dec 2026 |
| S144 | `sample-edit.tools1` | `Loop · LpType · DigTune · SrCnv · – · Calc` | Sample Edit, F2 Tools1▲ | – | measured 17 Dec 2026 |
| S145 | `sample-edit.tools2` | `DCFilter · SwapLR · S<->M · Rvrse · – · Integrty` | Sample Edit, F3 Tools2▲ | – | measured 17 Dec 2026 |
| S146 | `sample-edit.tools3` | `Gain · Comprsr · ParEQ · FIR · AX` | Sample Edit, F4 Tools3▲ | – | measured 17 Dec 2026 |
| S147 | `sample-edit.tools4` | `XMult · Doppler · TimeX · PitchX · BitCnv` | Sample Edit, F5 Tools4▲ | – | measured 17 Dec 2026 |
| S148 | `sample-edit.calculator` | the sample calculator; `OK`, `Cancel` | Sample Edit, F2 Tools1▲, F6 Calc | pitch, tempo, length and rate sums; changes nothing | documented |
| S149 | `sample-tool.cut` | not looked at | Sample Edit, F1 Utils▲, F1 Cut | side → start and end → OK: the part goes to the clipboard | documented |
| S150 | `sample-tool.copy` | not looked at | Sample Edit, F1 Utils▲, F2 Copy | side → start and end → OK | documented |
| S151 | `sample-tool.paste` | not looked at | Sample Edit, F1 Utils▲, F3 Paste | side → start → OK → insert or mix, crossfade → OK | documented |
| S152 | `sample-tool.truncate` | not looked at | Sample Edit, F1 Utils▲, F4 Trunc | side → start and end → OK | documented; code |
| S153 | `sample-tool.taper` | not looked at | Sample Edit, F1 Utils▲, F5 Taper | side → start and end → OK → curve → OK | documented; code |
| S154 | `sample-tool.loop` | not looked at | Sample Edit, F2 Tools1▲, F1 Loop | start, size (F2 locks it, F5 finds a match) → OK → compress, truncate, crossfade → OK | documented; code |
| S155 | `sample-tool.loop-type` | not looked at | Sample Edit, F2 Tools1▲, F2 LpType | loop on or off, loop in release, backwards → OK | documented; code |
| S156 | `sample-tool.digital-tuning` | not looked at | Sample Edit, F2 Tools1▲, F3 DigTune | side → amount → OK | documented; code |
| S157 | `sample-tool.rate-convert` | not looked at | Sample Edit, F2 Tools1▲, F4 SrCnv | new rate → OK | documented; code |
| S158 | `sample-tool.dc-filter` | not looked at | Sample Edit, F3 Tools2▲, F1 DCFilter | one page → OK | documented; code |
| S159 | `sample-tool.swap-sides` | not looked at | Sample Edit, F3 Tools2▲, F2 SwapLR | a question → OK | documented; code |
| S160 | `sample-tool.stereo-mono` | not looked at | Sample Edit, F3 Tools2▲, F3 S<->M | a question → OK | documented; code |
| S161 | `sample-tool.reverse` | not looked at | Sample Edit, F3 Tools2▲, F4 Rvrse | side → start and end → OK | documented; code |
| S162 | `sample-tool.integrity` | not looked at | Sample Edit, F3 Tools2▲, F6 Integrty | a question → OK: **every sample in the bank** | documented; code |
| S163 | `sample-tool.gain` | not looked at | Sample Edit, F4 Tools3▲, F1 Gain | side → start and end → OK → amounts and curve → OK | documented; code |
| S164 | `sample-tool.compressor` | not looked at | Sample Edit, F4 Tools3▲, F2 Comprsr | side → start and end → OK → settings → OK | documented; code |
| S165 | `sample-tool.parametric-eq` | not looked at | Sample Edit, F4 Tools3▲, F3 ParEQ | side → start and end → OK → settings → OK | documented; code |
| S166 | `sample-tool.fir` | not looked at | Sample Edit, F4 Tools3▲, F4 FIR | type, points, frequency → OK: the whole sample | documented; code |
| S167 | `sample-tool.aural-exciter` | not looked at | Sample Edit, F4 Tools3▲, F5 AX | side → start and end → OK → settings → OK | documented; code |
| S168 | `sample-tool.transform-multiply` | not looked at | Sample Edit, F5 Tools4▲, F1 XMult | the second sample → OK; can take long | documented; code |
| S169 | `sample-tool.doppler` | not looked at | Sample Edit, F5 Tools4▲, F2 Doppler | the path → OK; the result is stereo | documented; code |
| S170 | `sample-tool.time-compress` | not looked at | Sample Edit, F5 Tools4▲, F3 TimeX | side → length and kind of sound → OK | documented; code |
| S171 | `sample-tool.pitch-change` | not looked at | Sample Edit, F5 Tools4▲, F4 PitchX | pitch and kind of sound → OK | documented; code |
| S172 | `sample-tool.bit-convert` | not looked at | Sample Edit, F5 Tools4▲, F5 BitCnv | bits → OK | documented; code |
| S173 | `disk.drives` | the drives as icons or a list; `Utils▲ · Browse▲ · View · Load… · Save… · Info…` | Disk, F2 Browse, F1 Drives | the current drive | measured 17 Dec 2026; documented |
| S174 | `disk.folders` | the drive's folders; the same soft keys | Disk, F2 Browse, F2 Folders | the current folder | documented; code |
| S175 | `disk.banks` | the folder's banks; MIDI, WAVE and AIFF files on a DOS floppy show here too | Disk, F2 Browse, F3 Banks | the current bank | documented; code |
| S176 | `disk.presets` | the bank's presets; `Utils▲ · Browse▲ · View · Load… · Sprint · Info…` | Disk, F2 Browse, F4 Presets | the preset to load | documented; code |
| S177 | `disk.samples` | the bank's samples; F5 auditions | Disk, F2 Browse, F5 Samples | the sample to load or hear | documented; code |
| S178 | `disk.sequences` | the bank's sequences, or a box saying there are none | Disk, F2 Browse, F6 Seqs | the sequence to load | documented; code |
| S179 | `disk-rows.browse` | `Drives · Folders · Banks · Presets · Samples · Seqs` | Disk, F2 Browse | – | measured 17 Dec 2026 |
| S180 | `disk-rows.drive-utils` | `Mount · CpySys · Format… · FormatLL · Backup… · Find…`; F4 is `FormatLL`, the manual's LLFormat. F4 and F5 are grey on the floppy drive | Disk, F2 Browse, F1 Drives, F1 Utils▲ | – | measured 17 Dec 2026; documented; code (FormatLL) |
| S181 | `disk-rows.folder-utils` | New, Delete, Rename, Find… | Disk, F2 Browse, F2 Folders, F1 Utils▲ | – | documented |
| S182 | `disk-rows.bank-utils` | Delete, Name, Find… | Disk, F2 Browse, F3 Banks, F1 Utils▲ | – | documented |
| S183 | `disk-rows.preset-utils` | `Find…` on F6 | Disk, F2 Browse, F4 Presets, F1 Utils▲ | – | documented; code |
| S184 | `disk-dialog.info` | drive and type; `– · – · Unlock · Lock · – · OK`; F2 is Sleep on a hard disk, F5 Eject on a removable one | Disk, F2 Browse, F1 Drives, F6 Info… | write lock, sleep | measured 17 Dec 2026; documented (Sleep); code (Eject) |
| S185 | `disk-dialog.find` | `Search for`, `Drive`, `Folder`; `Cancel · – · – · String · – · Search` | Disk, F2 Browse, F1 Drives, F1 Utils▲, F6 Find… | what to look for and where | measured 17 Dec 2026; documented |
| S186 | `disk-dialog.copy-system` | `Insert floppy disk`; `OK` | Disk, F2 Browse, F1 Drives, F1 Utils▲, F2 CpySys | – | measured 16 Dec 2026; documented |
| S187 | `disk-dialog.format` | a question or warning; `Cancel`, `OK` | Disk, F2 Browse, F1 Drives, F1 Utils▲, F3 Format… | – | documented |
| S188 | `disk-dialog.low-level-format` | a warning; `Cancel`, `OK` | Disk, F2 Browse, F1 Drives, F1 Utils▲, F4 FormatLL | – | documented |
| S189 | `disk-dialog.backup` | a warning about the RAM bank, then destination, type, numbering | Disk, F2 Browse, F1 Drives, F1 Utils▲, F5 Backup | All, Range or Incremental; same numbers or empty ones | documented |
| S190 | `disk-dialog.folder-new` | the name | Disk, F2 Browse, F2 Folders, F1 Utils▲, F2 New | the name | documented |
| S191 | `disk-dialog.folder-delete` | a question; `Cancel`, `OK` | Disk, F2 Browse, F2 Folders, F1 Utils▲, F3 Delete | – | documented |
| S192 | `disk-dialog.folder-rename` | the name | Disk, F2 Browse, F2 Folders, F1 Utils▲, F4 Rename | the name | documented |
| S193 | `disk-dialog.bank-delete` | a question; `Cancel`, `OK` | Disk, F2 Browse, F3 Banks, F1 Utils▲, F3 Delete | – | documented |
| S194 | `disk-dialog.bank-name` | the name | Disk, F2 Browse, F3 Banks, F1 Utils▲, F4 Name | the name | documented |
| S195 | `disk-dialog.load-item` | where the preset, sample or sequence goes | Disk, F2 Browse, F4 Presets, F4 Load… | the number in the RAM bank | documented |
| S196 | `sprint.browser` | the presets of a folder's banks, next and previous in the top corners; <Bank and Bank> on F5 and F6 | Disk, F2 Browse, F4 Presets, F5 Sprint | **the preset shown is loaded at once**, into 990–999 | documented |
| S197 | `sprint.utils` | includes SprntOff | Disk, F2 Browse, F4 Presets, F5 Sprint, F1 Utils▲ | – | documented |
| S198 | `sprint.mark` | a bookmark number; Cancel, Set/Save, Set, Go | Disk, F2 Browse, F4 Presets, F5 Sprint, F3 Mark… | one of 100 bookmarks | documented |
| S199 | `seq.manage` | the current sequence, memory used, tracks; `Utils▲ · Name… · Export… · loop · Edit · MENU/TRNSPRT`. Its next page is the next sequence | Master, F5 Seq, F5 Manage | the current sequence; loop on or off | documented; code |
| S200 | `seq.edit` | counter, sequence, tempo, four of 48 tracks; `Utils▲ · Tools▲ · Setup▲ · Locate… · Manage · TRNSPRT` | Master, F5 Seq | track mode, channel, preset, volume, pan, submix | measured 17 Dec 2026; documented |
| S201 | `seq.initial-tracks` | the same columns at the start of the sequence; F1 `Tempo…` | Master, F5 Seq, Next Page | preset, volume, pan, submix of every recorded track | documented; code |
| S202 | `seq-rows.manage-utils` | `Erase… · Copy… · – · – · Memory · Jukebx` | Master, F5 Seq, F5 Manage, F1 Utils▲ | – | documented; code |
| S203 | `seq-rows.edit-utils` | `Cut/Cpy · Paste · TrkDel · TrkCopy · – · UNDO!` | Master, F5 Seq, F1 Utils▲ | – | documented; code |
| S204 | `seq-rows.edit-tools` | `Qntize · Trnspse · Velocty · Chnlize · Extract` | Master, F5 Seq, F2 Tools▲ | – | documented; code |
| S205 | `seq-rows.edit-setup` | `Metro… · Clock… · Input… · Record… · Loop… · Trnsprt` | Master, F5 Seq, F3 Setup▲ | – | documented; code |
| S206 | `seq-rows.transport` | F1 return to zero, F2 stop, F3 play, F4 record, F5 abort, F6 switches between the menu and transport rows | Master, F5 Seq, F6 TRNSPRT | runs the sequence. Recording is Record, then Play | documented |
| S207 | `seq-dialog.erase` | a question; `Cancel`, `OK` | Master, F5 Seq, F5 Manage, F1 Utils▲, F1 Erase… | – | documented |
| S208 | `seq-dialog.copy` | the destination; `Cancel`, `OK` | Master, F5 Seq, F5 Manage, F1 Utils▲, F2 Copy… | 00–49 RAM, 50–99 (`z`) flash | documented |
| S209 | `seq-dialog.memory` | memory used | Master, F5 Seq, F5 Manage, F1 Utils▲, F5 Memory | – | documented |
| S210 | `seq-dialog.jukebox` | seven slots; F5 Stop, F6 Play | Master, F5 Seq, F5 Manage, F1 Utils▲, F6 Jukebx | the order. It plays only while this is open | documented |
| S211 | `seq-dialog.name` | the name | Master, F5 Seq, F5 Manage, F2 Name… | the name | documented; code (the place) |
| S212 | `seq-dialog.export` | destination and type (MIDI or EIV) | Master, F5 Seq, F5 Manage, F3 Export… | where to | documented; code (the place) |
| S213 | `seq-dialog.locate` | eight locate points and their times | Master, F5 Seq, F4 Locate… | the points; F keys for the current time and to jump | documented; code |
| S214 | `seq-dialog.initial-tempo` | tempo and metre; Update, Cancel | Master, F5 Seq, Next Page, F1 Tempo… | both | documented; code |
| S215 | `seq-tool.cut-copy` | a dialog; `Cancel`, `OK` | Master, F5 Seq, F1 Utils▲, F1 Cut/Cpy | cut, copy, erase or delete; times, tracks, note-off truncation | documented; code |
| S216 | `seq-tool.paste` | a dialog; `Cancel`, `OK` | Master, F5 Seq, F1 Utils▲, F2 Paste | insert, replace or merge; time, tracks, repeats | documented; code |
| S217 | `seq-tool.track-delete` | a dialog; `Cancel`, `OK` | Master, F5 Seq, F1 Utils▲, F3 TrkDel | first and last track | documented; code |
| S218 | `seq-tool.track-copy` | a dialog; `Cancel`, `OK` | Master, F5 Seq, F1 Utils▲, F4 TrkCopy | source and destination | documented; code |
| S219 | `seq-tool.quantize` | a dialog; `Cancel`, `OK` | Master, F5 Seq, F2 Tools▲, F1 Qntize | times, tracks, amount, swing, duration | documented; code |
| S220 | `seq-tool.transpose` | a dialog; `Cancel`, `OK` | Master, F5 Seq, F2 Tools▲, F2 Trnspse | times, tracks, semitones | documented; code |
| S221 | `seq-tool.velocity` | a dialog; `Cancel`, `OK` | Master, F5 Seq, F2 Tools▲, F3 Velocty | times, tracks, percentage or offset | documented; code |
| S222 | `seq-tool.channelize` | a dialog; `Cancel`, `OK` | Master, F5 Seq, F2 Tools▲, F4 Chnlize | times, track, channel | documented; code |
| S223 | `seq-tool.extract` | a dialog; `Cancel`, `OK` | Master, F5 Seq, F2 Tools▲, F5 Extract | the track to split by channel | documented; code |
| S224 | `seq-setup.metronome` | a page of its name | Master, F5 Seq, F3 Setup▲, F1 Metro… | Internal or External, when it sounds, preset, note, channel, velocities, division | documented; code |
| S225 | `seq-setup.clock` | a page of its name | Master, F5 Seq, F3 Setup▲, F2 Clock… | Clock Source, Tempo Control, Tempo, Meter, MIDI Clock Out | measured 11 Dec 2026; documented |
| S226 | `seq-setup.input` | a page of its name | Master, F5 Seq, F3 Setup▲, F3 Input… | Quantize Input, Amount, Swing | measured 11 Dec 2026; documented |
| S227 | `seq-setup.record` | a page of its name | Master, F5 Seq, F3 Setup▲, F4 Record… | Start Record (Button Press or First Note), Count In | documented; code |
| S228 | `seq-setup.loop` | a page of its name | Master, F5 Seq, F3 Setup▲, F5 Loop… | Loop Region, Start, End; F1 Cancel, F3 all time, F6 Set | measured 11 Dec 2026; documented |
| S229 | `seq-setup.transport` | a page of its name | Master, F5 Seq, F3 Setup▲, F6 Trnsprt | Internal Sequencer or MMC, MMC ID, track states; `1->16 · 17->32 · 33->48` | documented; code |
| S230 | `power.update` | the name of the OS on the floppy, `Update FLASH from floppy?` | power-on: OS floppy in the drive | – | measured 17 Dec 2026; code; documented |
| S231 | `power.test-failed` | a question whether to go on after a failed self-test | power-on: a self-test fails | – | code |
| S232 | `power.no-system` | `Checking floppy…`, again and again | power-on: no good OS in flash | – | code |
| S233 | `power.debug-monitor` | `[debugging @…kb...]` | power-on: Previous Page+Next Page | – | code; inferred (that it hangs) |

## Moves

Each Remote cell is a complete press and release, for device ID 0, in a session opened as N2 says. The key messages
are measured; that a key leads where the row says has the row's own tag. `none` or words: can't be sent, or not known
to work.

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `main.multi` | to `main.single` if the unit was left in Omni or Poly mode | none | documented; inferred (the mode is kept) |
| M2 | `main.multi` | Master | `master.memory` | – | `F0 18 7F 00 00 40 5C 00 01 F7 F0 18 7F 00 00 40 5C 00 00 F7` | measured 17 Dec 2026; documented |
| M3 | `main.row`, `main.mode`, `main.single`, `main.layer`, `main.split` | Master | `master.memory` | – | `F0 18 7F 00 00 40 5C 00 01 F7 F0 18 7F 00 00 40 5C 00 00 F7` | documented; inferred (with a row showing) |
| M4 | `main.multi` | Preset Manage | `preset-manage.main` | – | `F0 18 7F 00 00 40 58 00 01 F7 F0 18 7F 00 00 40 58 00 00 F7` | measured 17 Dec 2026; documented |
| M5 | `main.row`, `main.mode`, `main.single`, `main.layer`, `main.split` | Preset Manage | `preset-manage.main` | – | `F0 18 7F 00 00 40 58 00 01 F7 F0 18 7F 00 00 40 58 00 00 F7` | documented; inferred (with a row showing) |
| M6 | `main.multi` | Sample Manage | `sample-manage.main` | – | `F0 18 7F 00 00 40 59 00 01 F7 F0 18 7F 00 00 40 59 00 00 F7` | measured 17 Dec 2026; documented |
| M7 | `main.row`, `main.mode`, `main.single`, `main.layer`, `main.split` | Sample Manage | `sample-manage.main` | – | `F0 18 7F 00 00 40 59 00 01 F7 F0 18 7F 00 00 40 59 00 00 F7` | documented; inferred (with a row showing) |
| M8 | `main.multi` | Preset Edit | `preset-edit.*` | opens on the page used last | `F0 18 7F 00 00 40 5A 00 01 F7 F0 18 7F 00 00 40 5A 00 00 F7` | measured 17 Dec 2026; documented |
| M9 | `main.row`, `main.mode`, `main.single`, `main.layer`, `main.split` | Preset Edit | `preset-edit.*` | opens on the page used last | `F0 18 7F 00 00 40 5A 00 01 F7 F0 18 7F 00 00 40 5A 00 00 F7` | documented; inferred (with a row showing) |
| M10 | `main.multi` | Sample Edit | `sample-edit.main` | **every sounding note stops** | `F0 18 7F 00 00 40 5B 00 01 F7 F0 18 7F 00 00 40 5B 00 00 F7` | measured 17 Dec 2026; documented |
| M11 | `main.row`, `main.mode`, `main.single`, `main.layer`, `main.split` | Sample Edit | `sample-edit.main` | **every sounding note stops** | `F0 18 7F 00 00 40 5B 00 01 F7 F0 18 7F 00 00 40 5B 00 00 F7` | documented; inferred (with a row showing) |
| M12 | `main.multi` | Disk | `disk.*` | opens on the browser page used last, or in SoundSprint if so set at `setup.scsi` | `F0 18 7F 00 00 40 5D 00 01 F7 F0 18 7F 00 00 40 5D 00 00 F7` | measured 17 Dec 2026; documented |
| M13 | `main.row`, `main.mode`, `main.single`, `main.layer`, `main.split` | Disk | `disk.*` | opens on the browser page used last, or in SoundSprint if so set at `setup.scsi` | `F0 18 7F 00 00 40 5D 00 01 F7 F0 18 7F 00 00 40 5D 00 00 F7` | documented; inferred (with a row showing) |
| M14 | `main.multi` | Sample Edit | `sample-edit.notice` | a sample in the bank has a fault | `F0 18 7F 00 00 40 5B 00 01 F7 F0 18 7F 00 00 40 5B 00 00 F7` | measured 17 Dec 2026 |
| M15 | `master.memory` | Master | `main.multi` | the key again leaves | `F0 18 7F 00 00 40 5C 00 01 F7 F0 18 7F 00 00 40 5C 00 00 F7` | measured 17 Dec 2026 |
| M16 | `preset-manage.main` | Preset Manage | `main.multi` | – | `F0 18 7F 00 00 40 58 00 01 F7 F0 18 7F 00 00 40 58 00 00 F7` | documented |
| M17 | `sample-manage.main` | Sample Manage | `main.multi` | – | `F0 18 7F 00 00 40 59 00 01 F7 F0 18 7F 00 00 40 59 00 00 F7` | documented |
| M18 | `preset-edit.*` | Preset Edit | `main.multi` | – | `F0 18 7F 00 00 40 5A 00 01 F7 F0 18 7F 00 00 40 5A 00 00 F7` | documented |
| M19 | `sample-edit.main` | Sample Edit | `main.multi` | – | `F0 18 7F 00 00 40 5B 00 01 F7 F0 18 7F 00 00 40 5B 00 00 F7` | documented |
| M20 | `disk.*` | Disk | `main.multi` | – | `F0 18 7F 00 00 40 5D 00 01 F7 F0 18 7F 00 00 40 5D 00 00 F7` | documented |
| M21 | `preset-manage.main` | Preset Edit | `preset-edit.*` | from one module straight to the next | `F0 18 7F 00 00 40 5A 00 01 F7 F0 18 7F 00 00 40 5A 00 00 F7` | documented |
| M22 | `tests.menu`, `tests.more` | Master | `main.multi` | – | `F0 18 7F 00 00 40 5C 00 01 F7 F0 18 7F 00 00 40 5C 00 00 F7` | documented |
| M23 | `main.multi` | F6 arrow | `main.row` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 17 Dec 2026; documented |
| M24 | `main.row`, `main.mode` | Exit | `main.multi` | to `main.single` in that mode | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026; inferred (Omni and Poly) |
| M25 | `main.row` | F1 Seq | `seq.*` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | measured 17 Dec 2026 (the label); inferred (where it goes) |
| M26 | `main.row` | F2 SetBCh | same | the selected channel becomes the Basic Channel, at once | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented |
| M27 | `main.row` | F3 View | `mix-list.main` | **kept**: Exit doesn't undo it, only View again | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | measured 17 Dec 2026; documented |
| M28 | `main.row`, `main.single` | F4 Load… | `bank-load.choose` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented |
| M29 | `main.row`, `main.single` | F5 Save… | `bank-save.choose` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented |
| M30 | `main.row` | F6 Mode▲ | `main.mode` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 17 Dec 2026 |
| M31 | `main.single`, `main.layer` | F6 Mode▲ | `main.mode` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M32 | `main.split` | F6 Mode▲ | `main.mode-split` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (which row) |
| M33 | `main.mode-split` | F6 Multi | `main.multi` | F1, F2, F3 and F5 as at `main.mode` | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M34 | `main.mode-split` | Exit | `main.split` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | inferred |
| M35 | `main.mode` | F1 Whole | `main.single` | Omni or Poly mode: channels stop having their own presets | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M36 | `main.mode` | F2 Layer | `main.layer` | plays the presets of the Basic Channel and the next one | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented |
| M37 | `main.mode` | F3 Split | `main.split` | the same two presets, one each side of the split key | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | measured 17 Dec 2026; documented |
| M38 | `main.mode-split` | F4 SetSplit | `main.split-key` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented |
| M39 | `main.split-key` | (play a key) | `main.split` | – | a MIDI note on the Basic Channel; untried | documented; inferred (where it goes) |
| M40 | `main.mode` | F5 Arp | `main.arp` | **switches the arpeggiator on**; it plays on after you leave | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented |
| M41 | `main.mode` | F6 Multi | `main.multi` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 17 Dec 2026; documented |
| M42 | `main.arp` | F1 Off | `main.mode` | the arpeggiator stops | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; inferred (where it goes) |
| M43 | `main.arp` | F2 octaves | same | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented |
| M44 | `main.arp` | F3 direction | same | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented |
| M45 | `main.arp` | F4 division | same | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented |
| M46 | `main.arp` | F5 Tempo… | `main.arp-tempo` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented |
| M47 | `main.arp` | F6 Main▲ | `main.mode` | the arpeggiator stays on | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M48 | `main.arp-tempo` | F4 tap | same | four times or more | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented |
| M49 | `main.arp-tempo` | F6 OK | `main.arp` | F1 Done does the same | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M50 | `mix-list.*` | Next Page | next | without an effects card it stops at the second page. The manual has channels 17–32 here, on units with the expander | `F0 18 7F 00 00 40 6B 00 01 F7 F0 18 7F 00 00 40 6B 00 00 F7` | measured 17 Dec 2026; code |
| M51 | `mix-list.*` | Previous Page | prev | – | `F0 18 7F 00 00 40 69 00 01 F7 F0 18 7F 00 00 40 69 00 00 F7` | code; inferred (the PAGE keys) |
| M52 | `mix-list.*` | F6 Mode▲ | `main.mode` | **not the arrow of the main mixer**: the next F key is already a mode key | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 17 Dec 2026 |
| M435 | `mix-list.*` | F3 View | `main.row` | back to the mixer; that the row still shows isn't checked | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | measured 17 Dec 2026; inferred (the row) |
| M436 | `mix-list.*` | F1 Seq | `seq.*` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | measured 17 Dec 2026 (the label); inferred (where it goes) |
| M437 | `mix-list.*` | F2 SetBCh | same | the selected channel becomes the Basic Channel, at once | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | measured 17 Dec 2026 (the label); documented |
| M438 | `mix-list.*` | F4 Load… | `bank-load.choose` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | measured 17 Dec 2026 (the label); documented |
| M439 | `mix-list.*` | F5 Save… | `bank-save.choose` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | measured 17 Dec 2026 (the label); documented |
| M53 | `disk.drives` | F4 Load… | `bank-load.choose` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | measured 17 Dec 2026 |
| M54 | `disk.folders` | F4 Load… | `bank-load.choose` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | code |
| M408 | `disk.banks` | F4 Load… | `bank-load.browser-confirm` | the RAM bank holds something. **No chooser: it is about the bank selected** | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented; code |
| M409 | `disk.banks` | F4 Load… | `main.multi` | the RAM bank is empty: the selected bank loads at once | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | code |
| M410 | `bank-load.browser-confirm` | F6 Load | `main.multi` | **the RAM bank is replaced** | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; code |
| M411 | `bank-load.browser-confirm` | F4 Merge | `main.multi` | adds to the RAM bank; asks for the first preset number | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented; code |
| M412 | `bank-load.browser-confirm` | F1 Cancel | `disk.banks` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; code |
| M55 | `bank-load.choose` | F6 Load | `bank-load.confirm` | the RAM bank holds something | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 17 Dec 2026 |
| M56 | `bank-load.choose` | F6 Load | `main.multi` | the RAM bank is empty: it loads at once | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 17 Dec 2026 |
| M57 | `bank-load.confirm` | F6 OK | `main.multi` | **the RAM bank is replaced** | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 17 Dec 2026; documented |
| M58 | `bank-load.confirm` | F1 Cancel | `bank-load.choose` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; inferred (where it goes) |
| M59 | `bank-load.choose` | F4 Merge | `main.multi` | adds to the RAM bank; asks for the first preset number | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented |
| M60 | `bank-load.choose`, `bank-save.choose`, `bank-save.formats` | F1 Cancel | back | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M61 | `disk.drives`, `disk.folders`, `disk.banks` | F5 Save… | `bank-save.choose` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented; inferred (folders) |
| M62 | `main.row`, `main.single`, `disk.drives`, `disk.folders`, `disk.banks` | .+F5 Save… | `bank-save.formats` | hold the decimal point, press F5 | untried, see N11 | documented; inferred (folders) |
| M63 | `bank-save.choose`, `bank-save.formats` | F6 OK | `main.multi` | a bank with that number is there: `Destroys bank … Continue?` first; with presets 990–999 in the bank it also asks whether to save the SoundSprint presets | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; code |
| M64 | `master.memory` | F1 Utils▲ | `master.utils` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | measured 17 Dec 2026 |
| M65 | `master.memory` | F2 Bank▲ | `master.bank` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | measured 17 Dec 2026 |
| M66 | `master.memory` | F3 Setup▲ | `master.setup` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | measured 17 Dec 2026 |
| M67 | `master.memory` | F4 FX▲ | `master.fx` | effects card only | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented |
| M68 | `master.memory` | F5 Seq | `seq.edit` | maybe the page used last: the manual has `seq.manage` here | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | measured 17 Dec 2026; documented (`seq.manage`) |
| M69 | `master.memory` | F6 MIDI▲ | `master.midi` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 17 Dec 2026 |
| M70 | `master.memory` | Exit | `main.multi` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026; documented |
| M71 | `master.utils`, `master.bank`, `master.setup`, `master.midi` | Exit | `master.memory` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026 |
| M72 | `master.fx`, `fx.*` | Exit | `master.memory` | from the pages the manual says twice | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | documented |
| M73 | `master.utils` | F1 AsnKy… | `master.assignable-keys` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | measured 17 Dec 2026 |
| M74 | `master.utils` | F2 ChVol… | `master.channel-volume` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | measured 17 Dec 2026 |
| M75 | `master.utils` | F3 Tones… | `master.tones` | the tone starts | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | measured 17 Dec 2026; documented |
| M76 | `master.utils` | F4 Recal… | `master.recalibrate` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented |
| M77 | `master.utils` | F5 Tests▲ | `tests.password` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | measured 17 Dec 2026 |
| M78 | `master.utils` | F6 About… | `master.about` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 17 Dec 2026 |
| M79 | `master.assignable-keys`, `master.channel-volume`, `master.tones` | Exit | `master.memory` | one press, past the ▲ row | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026 |
| M80 | `master.assignable-keys`, `master.tones` | F6 Save | `master.memory` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M81 | `master.recalibrate` | F6 OK | same | once for each control, then out. `Saving System` | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M82 | `master.recalibrate` | F1 Cancel | same | skips that control | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M83 | `master.about` | Exit | `master.utils` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026 |
| M84 | `master.about` | F4 Config | `master.about-config` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | measured 11 Dec 2026; documented |
| M85 | `master.about` | F5 Sounds | `master.about-sounds` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented |
| M86 | `master.about` | F6 Credits | `master.about-credits` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M87 | `master.about-config`, `master.about-sounds`, `master.about-credits` | Exit | `master.memory` | maybe by way of About | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | documented |
| M88 | `master.bank` | F1 Erase… | `master.bank-erase` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M89 | `master.bank-erase` | F6 OK | `master.memory` | **everything in RAM goes** | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M90 | `master.bank-erase` | F1 Cancel | `master.memory` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; inferred (where it goes) |
| M91 | `master.bank` | F2 Name… | `master.bank-name` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | measured 17 Dec 2026 |
| M92 | `master.bank` | F3 Auto… | `master.bank-auto` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | measured 17 Dec 2026 |
| M93 | `master.bank-name`, `master.bank-auto` | Exit | `master.memory` | nothing kept | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026; inferred (nothing kept) |
| M94 | `master.bank-name` | F6 OK | `master.memory` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M95 | `master.bank-auto` | F6 Save | `master.memory` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M96 | `master.bank` | F6 Flash▲ | `flash.menu` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M97 | `flash.menu` | F1 Erase… | `flash.erase` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; code |
| M98 | `flash.menu` | F2 Compact | `flash.compact` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented; code |
| M99 | `flash.menu` | F3 RAM->F | `flash.ram-to-flash` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented; code |
| M100 | `flash.menu` | F4 F->RAM | `flash.flash-to-ram` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented; code |
| M101 | `flash.erase`, `flash.compact`, `flash.ram-to-flash`, `flash.flash-to-ram` | F6 OK | `master.memory` | acts | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M102 | `flash.erase`, `flash.compact`, `flash.ram-to-flash`, `flash.flash-to-ram` | F1 Cancel | `master.memory` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; inferred (where it goes) |
| M103 | `flash.menu` | Exit | `master.memory` | or the row before | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | inferred |
| M104 | `master.setup` | F1 Tune | `setup.tuning` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | measured 17 Dec 2026 |
| M105 | `master.setup` | F2 Output | `setup.output` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | measured 17 Dec 2026 |
| M106 | `master.setup` | F3 Misc | `setup.misc` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | measured 17 Dec 2026 |
| M107 | `master.setup` | F4 SCSI | `setup.scsi` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | measured 17 Dec 2026 |
| M108 | `master.setup` | F5 Import | `setup.import` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | measured 17 Dec 2026 |
| M109 | `master.setup` | F6 Memory | `setup.memory` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 17 Dec 2026 |
| M110 | `setup.*` | Next Page | next | from Memory Configuration it does nothing | `F0 18 7F 00 00 40 6B 00 01 F7 F0 18 7F 00 00 40 6B 00 00 F7` | measured 17 Dec 2026 |
| M111 | `setup.*` | Previous Page | prev | from Memory Configuration it does nothing | `F0 18 7F 00 00 40 69 00 01 F7 F0 18 7F 00 00 40 69 00 00 F7` | measured 17 Dec 2026 (the titles; nothing at Memory Configuration); inferred (the press) |
| M112 | `setup.*` | Exit | `master.memory` | **one press**, past the ▲ row; the manual says two | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026 |
| M113 | `setup.memory` | F6 Save | `master.memory` | **sets the split of CPU RAM** | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M114 | `master.midi` | F1 Mode | `midi.mode` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | measured 17 Dec 2026 |
| M115 | `master.midi` | F2 Cntrls1 | `midi.controllers1` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | measured 17 Dec 2026 |
| M116 | `master.midi` | F3 Cntrls2 | `midi.controllers2` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | measured 17 Dec 2026 |
| M117 | `master.midi` | F4 Prefs1 | `midi.preferences1` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | measured 17 Dec 2026 |
| M118 | `master.midi` | F5 Prefs2 | `midi.preferences2` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | measured 17 Dec 2026 |
| M119 | `midi.*` | Next Page | next | – | `F0 18 7F 00 00 40 6B 00 01 F7 F0 18 7F 00 00 40 6B 00 00 F7` | measured 17 Dec 2026 |
| M434 | `midi.preferences2` | Next Page | `master.midi` | the last page: it leads back to the ▲ row | `F0 18 7F 00 00 40 6B 00 01 F7 F0 18 7F 00 00 40 6B 00 00 F7` | measured 17 Dec 2026 |
| M120 | `midi.*` | Previous Page | prev | – | `F0 18 7F 00 00 40 69 00 01 F7 F0 18 7F 00 00 40 69 00 00 F7` | measured 17 Dec 2026 (the titles); inferred (the press) |
| M121 | `midi.*` | Exit | `master.midi` | the ▲ row; a second press goes on to `master.memory` | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026; documented |
| M122 | `master.fx` | F1 FxA | `fx.a` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; code |
| M123 | `master.fx` | F2 FxB | `fx.b` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented; code |
| M124 | `master.fx` | F3 Setup | `fx.setup` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented; code |
| M125 | `tests.password` | 1-3-5-8 | `tests.password-typed` | – | `F0 18 7F 00 00 40 74 00 01 F7 F0 18 7F 00 00 40 74 00 00 F7 F0 18 7F 00 00 40 76 00 01 F7 F0 18 7F 00 00 40 76 00 00 F7 F0 18 7F 00 00 40 78 00 01 F7 F0 18 7F 00 00 40 78 00 00 F7 F0 18 7F 00 00 40 7B 00 01 F7 F0 18 7F 00 00 40 7B 00 00 F7` | measured 17 Dec 2026; documented |
| M126 | `tests.password-typed` | F6 OK | `tests.menu` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 17 Dec 2026 |
| M127 | `tests.password`, `tests.password-typed` | F1 Cancel | `master.memory` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; inferred (where it goes) |
| M128 | `tests.menu` | F1 More▲ | `tests.more` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | measured 17 Dec 2026 |
| M129 | `tests.more` | F1 HD▲ | `tests.hard-disk` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | code |
| M130 | `tests.more` | F2 Flop▲ | `tests.floppy` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | measured 17 Dec 2026 |
| M131 | `tests.floppy` | F1 Read | `tests.floppy-read` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | measured 17 Dec 2026 |
| M132 | `tests.floppy-read` | F6 OK | `running-test.floppy-read` | needs a disk written by Write | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 17 Dec 2026; documented |
| M133 | `tests.floppy` | F2 Write | `tests.floppy-write` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented; code |
| M424 | `tests.floppy-write` | F6 OK | `running-test.floppy-write` | **overwrites the floppy** | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; code |
| M425 | `tests.floppy-write` | F1 Cancel | `tests.floppy` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | code; inferred (where it goes) |
| M134 | `tests.more` | F6 InitEE… | `tests.init-eeprom` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M135 | `tests.init-eeprom` | F6 OK | `tests.more` | `Saving System` | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M136 | `tests.menu` | F2 Panel | `running-test.panel` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented |
| M137 | `tests.menu` | F3 RAM | `tests.ram-question` | the RAM bank holds something | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | measured 12 Dec 2026; documented; code |
| M426 | `tests.menu` | F3 RAM | `running-test.ram` | the RAM bank is empty: **it starts at once** | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | code |
| M427 | `tests.ram-question` | F6 OK | `running-test.ram` | **clears the RAM bank** | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 12 Dec 2026; documented |
| M428 | `tests.ram-question`, `tests.auto-question` | F1 Cancel | `tests.menu` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | code; inferred (where it goes) |
| M138 | `tests.menu` | F4 Jacks | `running-test.jacks` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented |
| M139 | `tests.menu` | F5 Auto | `tests.auto-question` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented; code |
| M429 | `tests.auto-question` | F6 OK | `running-test.auto` | **writes to the hard disk** | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; code |
| M140 | `tests.menu` | F6 Serial | `running-test.serial` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 17 Dec 2026; documented |
| M141 | `tests.more` | F4 FX RAM | `running-test.fx-ram` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented |
| M142 | `tests.more` | F5 S.Simm | `running-test.sound-simm` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented |
| M143 | `tests.hard-disk` | F1 HDsel | `running-test.hd-select` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; code |
| M144 | `tests.hard-disk` | F2 HDread | `running-test.hd-read` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented; code |
| M145 | `tests.hard-disk` | F3 HDwrite | `tests.hd-write-question` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented; code |
| M430 | `tests.hd-write-question` | F6 OK | `tests.hd-write-question-2` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | code |
| M431 | `tests.hd-write-question-2` | F6 OK | `running-test.hd-write` | **erases the hard disk** | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; code |
| M432 | `tests.hd-write-question`, `tests.hd-write-question-2` | F1 Cancel | `tests.hard-disk` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | code; inferred (where it goes) |
| M146 | `tests.hard-disk` | F4 HDmedia | `running-test.hd-media` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented; code |
| M147 | `tests.hard-disk` | F5 HDres | `running-test.hd-result` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented; code |
| M148 | `tests.hard-disk` | F6 HDcsum | `running-test.hd-checksum` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; code |
| M149 | `running-test.panel` | Enter x2 | `tests.menu` | Panel test only | the key on the unit: a message waits until the test ends | documented |
| M150 | `running-test.ram` | Exit | `tests.menu` | Enter goes from `cRAM` to `gRAM`, and from there ends it | the key on the unit: a message waits until the test ends | documented |
| M151 | `running-test.jacks`, `running-test.serial` | DONE | `tests.menu` | the soft key so named | the key on the unit: a message waits until the test ends | documented |
| M152 | `running-test.hd-read` | hold Enter | `tests.hard-disk` | – | the key on the unit: a message waits until the test ends | documented |
| M153 | `preset-manage.main` | Exit | `main.multi` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026; documented |
| M154 | `preset-manage.main` | F1 Utils▲ | `preset-manage.utils` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | measured 17 Dec 2026 |
| M155 | `preset-manage.main` | F2 Name… | `preset-manage.name` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | measured 17 Dec 2026 |
| M156 | `preset-manage.main` | F3 New… | `preset-manage.new` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | measured 17 Dec 2026 |
| M157 | `preset-manage.main` | F4 Copy… | `preset-manage.copy` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | measured 17 Dec 2026 |
| M158 | `preset-manage.main` | F5 Export… | `preset-manage.export` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | measured 17 Dec 2026 |
| M159 | `preset-manage.main` | F6 Info… | `preset-manage.info` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 17 Dec 2026 |
| M160 | `preset-manage.utils` | F1 Erase… | `preset-manage.erase` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M161 | `preset-manage.utils` | F2 Dump… | same | **no dialog: it sends the preset's dump at once**; the row stays | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | measured 17 Dec 2026 (no dialog); documented (what it sends); code |
| M162 | `preset-manage.utils`, `preset-manage.name`, `preset-manage.new`, `preset-manage.copy`, `preset-manage.export`, `preset-manage.info` | Exit | `preset-manage.main` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026 |
| M163 | `preset-manage.info`, `preset-manage.name` | F6 OK | `preset-manage.main` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M164 | `preset-manage.new` | F6 OK | `preset-manage.main` | then asks for a name | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M165 | `preset-manage.copy` | F6 OK | `preset-manage.main` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M166 | `preset-manage.export` | F6 OK | `preset-manage.main` | a bank with that number is there: `Destroys bank … Continue?` first | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes); code |
| M167 | `preset-manage.erase` | F6 OK | `preset-manage.main` | no sample is used by this preset alone: done | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M418 | `preset-manage.erase` | F6 OK | `preset-manage.erase-samples` | a sample is used by this preset alone | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | code |
| M419 | `preset-manage.erase-samples` | F6 Yes | `preset-manage.main` | **erases the preset and those samples** | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | code; inferred (where it goes) |
| M420 | `preset-manage.erase-samples` | F5 No | `preset-manage.main` | erases the preset, keeps the samples | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | code; inferred (where it goes) |
| M421 | `preset-manage.erase-samples` | F1 Cancel | `preset-manage.main` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | code; inferred (where it goes) |
| M168 | `sample-manage.main` | Exit | `main.multi` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026; documented |
| M169 | `sample-manage.main` | F1 Utils▲ | `sample-manage.utils` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | measured 17 Dec 2026 |
| M170 | `sample-manage.main` | F2 Name… | `sample-manage.name` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | measured 17 Dec 2026 |
| M171 | `sample-manage.main` | F3 New | `sampling.create` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | measured 11 Dec 2026; documented |
| M172 | `sample-manage.main` | F4 Place | `sample-manage.place` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented |
| M173 | `sample-manage.main` | F5 Export… | `sample-manage.export` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | measured 17 Dec 2026 |
| M174 | `sample-manage.main` | F6 Info… | `sample-manage.info` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 17 Dec 2026 |
| M175 | `sample-manage.utils` | F1 Erase… | `sample-manage.erase` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M176 | `sample-manage.utils` | F2 Copy… | `sample-manage.copy` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | measured 17 Dec 2026 |
| M177 | `sample-manage.utils` | F3 Dump… | `sample-manage.dump` | a dialog: nothing is sent yet | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | measured 17 Dec 2026 |
| M178 | `sample-manage.utils` | F4 Defrag… | `sample-manage.defrag` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | measured 17 Dec 2026 |
| M179 | `sample-manage.utils`, `sample-manage.copy`, `sample-manage.dump`, `sample-manage.defrag`, `sample-manage.name`, `sample-manage.export`, `sample-manage.info` | Exit | `sample-manage.main` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026 |
| M180 | `sample-manage.name`, `sample-manage.info` | F6 OK | `sample-manage.main` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M181 | `sample-manage.erase` | F6 OK | `sample-manage.erase-defrag` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M182 | `sample-manage.erase-defrag` | F6 Yes | `sample-manage.main` | erases, then closes the gap | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; code; inferred (where it goes) |
| M422 | `sample-manage.erase-defrag` | F5 No | `sample-manage.main` | erases | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented; code; inferred (where it goes) |
| M423 | `sample-manage.erase-defrag` | F1 Cancel | `sample-manage.main` | erases nothing | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; code; inferred (where it goes) |
| M183 | `sample-manage.copy` | F6 OK | `sample-manage.main` | asks first if the number is in use | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M184 | `sample-manage.dump` | F6 Dump | `sample-manage.main` | Direction on Transmit: sends it | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M433 | `sample-manage.dump` | F6 Dump | `sample-manage.waiting` | Direction on Receive; if the sample chosen exists it asks `Overwrite …?` first | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; code |
| M185 | `sample-manage.defrag` | F6 OK | `sample-manage.main` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M186 | `sample-manage.place` | F6 Place | `sample-manage.main` | adds a voice to the preset; can first ask about voices that overlap | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; code |
| M187 | `sample-manage.place` | Exit | `sample-manage.main` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | documented |
| M188 | `sample-manage.export` | F6 OK | `sample-manage.main` | a bank with that number is there: `Destroys bank … Continue?` first | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; code |
| M189 | `sampling.create` | Exit | `sample-manage.main` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | documented |
| M190 | `sampling.create` | F4 Key | `sampling.key-armed` | **remote control stops here** | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | measured 12 Dec 2026 |
| M191 | `sampling.create` | F5 Arm | `sampling.armed` | **remote control stops here** | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | measured 11 Dec 2026 |
| M192 | `sampling.create` | F6 Force | `sampling.recording` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 11 Dec 2026 |
| M193 | `sampling.armed` | (a sound passes Thresh) | `sampling.recording` | either input counts, whatever Input says | none needed: the sound does it | measured 11 Dec 2026 |
| M194 | `sampling.key-armed` | (the Trig Key note) | `sampling.recording` | note 72 on channel 1 unless Trig Key was changed; records while it is held | `90 48 64`, later `80 48 00` | measured 12 Dec 2026; documented (while held) |
| M195 | `sampling.armed`, `sampling.key-armed` | Exit | `sampling.create` | cancels; F1, F6 and Enter do too | the key on the unit: a message waits until the take ends | code; inferred (key-armed, and where it goes) |
| M196 | `sampling.recording` | Length runs out | `sampling.take` | or F1, F5, F6, Enter or Exit on the unit: it keeps what it has | none needed: it ends by itself | measured 11 Dec 2026; code (the keys) |
| M197 | `sampling.take` | F1 Dispose | `sampling.create` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | measured 12 Dec 2026; documented |
| M198 | `sampling.take` | F4 Keep | `sampling.create` | the next free sample number | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | measured 11 Dec 2026; documented |
| M199 | `sampling.take` | F6 Place | `sampling.create` | also puts it in the Target preset; asks for a name if that is empty | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M200 | `preset-edit.*` | F4 Links | `preset-edit.links.main` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented |
| M201 | `preset-edit.*` | F5 Voices | `preset-edit.voices.main` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented |
| M202 | `preset-edit.*` | F3 Global | `preset-edit.global.parms` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented |
| M203 | `preset-edit.*` | Exit | `main.multi` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026 (voices); documented |
| M204 | `preset-edit.global.*` | Next Page | next | the arrow LED by the key is lit if there is more | `F0 18 7F 00 00 40 6B 00 01 F7 F0 18 7F 00 00 40 6B 00 00 F7` | documented; inferred (that it stops) |
| M205 | `preset-edit.global.*` | Previous Page | prev | – | `F0 18 7F 00 00 40 69 00 01 F7 F0 18 7F 00 00 40 69 00 00 F7` | documented; inferred (that it stops) |
| M206 | `preset-edit.links.*` | Next Page | next | the arrow LED by the key is lit if there is more | `F0 18 7F 00 00 40 6B 00 01 F7 F0 18 7F 00 00 40 6B 00 00 F7` | documented; inferred (that it stops) |
| M207 | `preset-edit.links.*` | Previous Page | prev | – | `F0 18 7F 00 00 40 69 00 01 F7 F0 18 7F 00 00 40 69 00 00 F7` | documented; inferred (that it stops) |
| M208 | `preset-edit.voices.*` | Next Page | next | the arrow LED by the key is lit if there is more | `F0 18 7F 00 00 40 6B 00 01 F7 F0 18 7F 00 00 40 6B 00 00 F7` | measured 17 Dec 2026; documented |
| M209 | `preset-edit.voices.*` | Previous Page | prev | – | `F0 18 7F 00 00 40 69 00 01 F7 F0 18 7F 00 00 40 69 00 00 F7` | measured 17 Dec 2026; documented |
| M210 | `preset-edit.global.parms` | F6 Edit All | `voice-edit.*` | **every voice selected**: an edit changes them all | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M211 | `preset-edit.voices.*` | F6 EditVce | `voice-edit.*` | the page used last. The cursor decides: on a group number F6 is EditGrp | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 17 Dec 2026 (main); documented |
| M212 | `preset-edit.voices.*` | F6 (cursor on a sample name) | `sample-edit.main` | **another module, and the notes stop** | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M213 | `preset-edit.voices.*` | F1 Utils▲ | `preset-rows.voice-utils` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | measured 17 Dec 2026 (main); documented |
| M214 | `preset-edit.voices.*` | F2 SZone▲ | `preset-rows.sample-zones` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | measured 17 Dec 2026 (main); documented |
| M215 | `preset-edit.links.*` | F1 Utils▲ | `preset-rows.link-utils` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M216 | `preset-rows.voice-utils`, `preset-rows.sample-zones`, `preset-dialog.copy-voice`, `preset-dialog.split-voice` | Exit | `preset-edit.voices.main` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026 |
| M217 | `preset-rows.link-utils` | Exit | `preset-edit.links.main` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | documented |
| M218 | `preset-rows.voice-utils` | F1 New… | `preset-edit.voices.main` | **adds a voice at once**, in spite of the dots | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M219 | `preset-rows.voice-utils` | F3 Delete… | `preset-dialog.delete-voice` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented |
| M220 | `preset-rows.voice-utils` | F4 Copy… | `preset-dialog.copy-voice` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | measured 17 Dec 2026 |
| M221 | `preset-rows.voice-utils` | F5 Split… | `preset-dialog.split-voice` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | measured 17 Dec 2026 |
| M222 | `preset-rows.voice-utils` | F6 SoloVce | `preset-edit.voices.main` | solo on; the voice number flashes. F6 is then SoloOff | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M223 | `preset-rows.sample-zones` | F1 NewSZ… | `preset-edit.voices.main` | **adds a zone at once** | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M224 | `preset-rows.sample-zones` | F2 GetMS… | `preset-dialog.get-multisample` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented |
| M225 | `preset-rows.sample-zones` | F3 Delete | `preset-dialog.delete-zone` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented |
| M226 | `preset-rows.sample-zones` | F5 Combine | `preset-dialog.combine` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented |
| M227 | `preset-rows.sample-zones` | F6 Expand… | `preset-dialog.expand` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M228 | `preset-rows.link-utils` | F1 New… | `preset-edit.links.main` | **adds a link**. F2 is a greyed Replace | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M229 | `preset-rows.link-utils` | F3 Delete | `preset-dialog.delete-link` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented |
| M230 | `preset-rows.link-utils` | F4 Copy | `preset-dialog.copy-link` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented |
| M231 | `preset-rows.link-utils` | F5 Subsume… | `preset-dialog.subsume` | its OK copies the linked preset's voices into this one | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented; code |
| M232 | `preset-dialog.*` | F6 OK | `preset-edit.voices.main` | acts. Combine asks twice; the link dialogs go back to the links | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M233 | `preset-dialog.*` | F1 Cancel | `preset-edit.voices.main` | the link dialogs go back to the links | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; inferred (where it goes) |
| M234 | `voice-edit.*` | Exit | `preset-edit.*` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026 (amplifier); documented |
| M235 | `voice-edit.*` | F2 Tuning | `voice-edit.tuning.parameters` | or another page of the group: Previous Page until it stops | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented; inferred (which page) |
| M236 | `voice-edit.*` | F3 Amp/Filt | `voice-edit.amp.amplifier` | or another page of the group: Previous Page until it stops | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented; inferred (which page) |
| M237 | `voice-edit.*` | F4 Lfo/Aux | `voice-edit.lfo.lfo1` | or another page of the group: Previous Page until it stops | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented; inferred (which page) |
| M238 | `voice-edit.*` | F5 Cords | `voice-edit.cords.00-05` | or another page of the group: Previous Page until it stops | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented; inferred (which page) |
| M239 | `voice-edit.tuning.*` | Next Page | next | – | `F0 18 7F 00 00 40 6B 00 01 F7 F0 18 7F 00 00 40 6B 00 00 F7` | documented; inferred (that it stops at the group's end) |
| M240 | `voice-edit.tuning.*` | Previous Page | prev | – | `F0 18 7F 00 00 40 69 00 01 F7 F0 18 7F 00 00 40 69 00 00 F7` | documented; inferred (that it stops at the group's end) |
| M241 | `voice-edit.amp.*` | Next Page | next | – | `F0 18 7F 00 00 40 6B 00 01 F7 F0 18 7F 00 00 40 6B 00 00 F7` | documented; inferred (that it stops at the group's end) |
| M242 | `voice-edit.amp.*` | Previous Page | prev | – | `F0 18 7F 00 00 40 69 00 01 F7 F0 18 7F 00 00 40 69 00 00 F7` | documented; inferred (that it stops at the group's end) |
| M243 | `voice-edit.lfo.*` | Next Page | next | – | `F0 18 7F 00 00 40 6B 00 01 F7 F0 18 7F 00 00 40 6B 00 00 F7` | documented; inferred (that it stops at the group's end) |
| M244 | `voice-edit.lfo.*` | Previous Page | prev | – | `F0 18 7F 00 00 40 69 00 01 F7 F0 18 7F 00 00 40 69 00 00 F7` | documented; inferred (that it stops at the group's end) |
| M245 | `voice-edit.cords.*` | Next Page | next | – | `F0 18 7F 00 00 40 6B 00 01 F7 F0 18 7F 00 00 40 6B 00 00 F7` | documented; inferred (that it stops at the group's end) |
| M246 | `voice-edit.cords.*` | Previous Page | prev | – | `F0 18 7F 00 00 40 69 00 01 F7 F0 18 7F 00 00 40 69 00 00 F7` | documented; inferred (that it stops at the group's end) |
| M247 | `voice-edit.*` | F1 Utils▲ | `voice-dialog.utils` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M248 | `voice-dialog.utils` | F1 VSelect | `voice-dialog.select` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M249 | `voice-dialog.utils` | F2 Copy… | `voice-dialog.copy` | **not F3**, which the manual's text gives in one place: F3 is Delete | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented; code |
| M250 | `voice-dialog.utils` | F3 Delete | `voice-dialog.delete` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented; code |
| M413 | `voice-dialog.delete` | F6 OK | `voice-edit.*` | **deletes the selected voices** | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M414 | `voice-dialog.delete` | F1 Cancel | `voice-dialog.utils` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; inferred (where it goes) |
| M415 | `voice-dialog.utils` | F4 *Auto* | same | playing selects voices, or not | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented; code |
| M416 | `voice-dialog.utils` | F5 *Set* | same | **makes a new voice** from the key range set | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented; code |
| M417 | `voice-dialog.utils` | F6 SoloVce | same | only the current voice sounds; again to end it | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; code |
| M251 | `voice-dialog.select` | F2 Isolate | same | **makes a new voice at once** from the key range | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented |
| M252 | `voice-dialog.select` | F3 Auto | same | playing then selects voices | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented |
| M253 | `voice-dialog.select` | F6 OK | `voice-edit.*` | asks whether to make new voices if a range was set | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M254 | `voice-dialog.copy` | F6 OK | `voice-edit.*` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M255 | `voice-dialog.*` | Exit | `voice-edit.*` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | inferred |
| M256 | `sample-edit.main` | Exit | `main.multi` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026; documented |
| M257 | `sample-edit.notice` | Exit | `sample-edit.main` | F6 OK should do the same | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026; inferred (F6) |
| M258 | `sample-edit.main` | F1 Utils▲ | `sample-edit.utils` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | measured 17 Dec 2026 |
| M259 | `sample-edit.main` | F2 Tools1▲ | `sample-edit.tools1` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | measured 17 Dec 2026 |
| M260 | `sample-edit.main` | F3 Tools2▲ | `sample-edit.tools2` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | measured 17 Dec 2026 |
| M261 | `sample-edit.main` | F4 Tools3▲ | `sample-edit.tools3` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | measured 17 Dec 2026 |
| M262 | `sample-edit.main` | F5 Tools4▲ | `sample-edit.tools4` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | measured 17 Dec 2026 |
| M263 | `sample-edit.utils`, `sample-edit.tools1`, `sample-edit.tools2`, `sample-edit.tools3`, `sample-edit.tools4` | Exit | `sample-edit.main` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026 |
| M264 | `sample-edit.utils`, `sample-edit.tools1`, `sample-edit.tools2`, `sample-edit.tools3`, `sample-edit.tools4` | Exit | `sample-edit.notice` | a sample in the bank has a fault: one press more | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026 |
| M265 | `sample-edit.main` | F6 UNDO! | same | only when it shows; F6 is then `REDO!` | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M266 | `sample-edit.tools1` | F6 Calc | `sample-edit.calculator` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M267 | `sample-edit.calculator` | F6 OK | `sample-edit.main` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M268 | `sample-edit.utils` | F1 Cut | `sample-tool.cut` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M269 | `sample-edit.utils` | F2 Copy | `sample-tool.copy` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented |
| M270 | `sample-edit.utils` | F3 Paste | `sample-tool.paste` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented |
| M271 | `sample-edit.utils` | F4 Trunc | `sample-tool.truncate` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented; code |
| M272 | `sample-edit.utils` | F5 Taper | `sample-tool.taper` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented; code |
| M273 | `sample-edit.tools1` | F1 Loop | `sample-tool.loop` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; code |
| M274 | `sample-edit.tools1` | F2 LpType | `sample-tool.loop-type` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented; code |
| M275 | `sample-edit.tools1` | F3 DigTune | `sample-tool.digital-tuning` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented; code |
| M276 | `sample-edit.tools1` | F4 SrCnv | `sample-tool.rate-convert` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented; code |
| M277 | `sample-edit.tools2` | F1 DCFilter | `sample-tool.dc-filter` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; code |
| M278 | `sample-edit.tools2` | F2 SwapLR | `sample-tool.swap-sides` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented; code |
| M279 | `sample-edit.tools2` | F3 S<->M | `sample-tool.stereo-mono` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented; code |
| M280 | `sample-edit.tools2` | F4 Rvrse | `sample-tool.reverse` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented; code |
| M281 | `sample-edit.tools2` | F6 Integrty | `sample-tool.integrity` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; code |
| M282 | `sample-edit.tools3` | F1 Gain | `sample-tool.gain` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; code |
| M283 | `sample-edit.tools3` | F2 Comprsr | `sample-tool.compressor` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented; code |
| M284 | `sample-edit.tools3` | F3 ParEQ | `sample-tool.parametric-eq` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented; code |
| M285 | `sample-edit.tools3` | F4 FIR | `sample-tool.fir` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented; code |
| M286 | `sample-edit.tools3` | F5 AX | `sample-tool.aural-exciter` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented; code |
| M287 | `sample-edit.tools4` | F1 XMult | `sample-tool.transform-multiply` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; code |
| M288 | `sample-edit.tools4` | F2 Doppler | `sample-tool.doppler` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented; code |
| M289 | `sample-edit.tools4` | F3 TimeX | `sample-tool.time-compress` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented; code |
| M290 | `sample-edit.tools4` | F4 PitchX | `sample-tool.pitch-change` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented; code |
| M291 | `sample-edit.tools4` | F5 BitCnv | `sample-tool.bit-convert` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented; code |
| M292 | `sample-tool.*` | F6 OK | `sample-edit.main` | on the last page; before that it goes to the next page or question | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M293 | `sample-tool.*` | F1 Cancel | `sample-edit.main` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M294 | `disk.drives` | Exit | `main.multi` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026; documented |
| M295 | `disk.folders` | Exit | `disk.drives` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | documented |
| M296 | `disk.banks` | Exit | `disk.folders` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | inferred |
| M297 | `disk.presets` | Exit | `disk.folders` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | documented |
| M298 | `disk.samples` | Exit | `disk.presets` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | documented |
| M299 | `disk.sequences` | Exit | `disk.folders` | or the banks | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | inferred |
| M300 | `disk.drives` | Enter | `disk.folders` | wakes the drive if it sleeps | `F0 18 7F 00 00 40 6D 00 01 F7 F0 18 7F 00 00 40 6D 00 00 F7` | documented |
| M301 | `disk.folders` | Enter | `disk.banks` | – | `F0 18 7F 00 00 40 6D 00 01 F7 F0 18 7F 00 00 40 6D 00 00 F7` | documented |
| M302 | `disk.banks` | Enter | `disk.presets` | – | `F0 18 7F 00 00 40 6D 00 01 F7 F0 18 7F 00 00 40 6D 00 00 F7` | documented |
| M303 | `disk.presets` | Enter | `disk.samples` | – | `F0 18 7F 00 00 40 6D 00 01 F7 F0 18 7F 00 00 40 6D 00 00 F7` | documented |
| M304 | `disk.*` | F2 Browse | `disk-rows.browse` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | measured 17 Dec 2026 (drives); documented |
| M305 | `disk-rows.browse` | F1 Drives | `disk.drives` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M306 | `disk-rows.browse` | F2 Folders | `disk.folders` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented |
| M307 | `disk-rows.browse` | F3 Banks | `disk.banks` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented |
| M308 | `disk-rows.browse` | F4 Presets | `disk.presets` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented |
| M309 | `disk-rows.browse` | F5 Samples | `disk.samples` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented |
| M310 | `disk-rows.browse` | F6 Seqs | `disk.sequences` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M311 | `disk.*` | F3 View | same | icons or list; the unit remembers it | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | measured 17 Dec 2026 (drives); documented |
| M312 | `disk.drives` | F1 Utils▲ | `disk-rows.drive-utils` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | measured 17 Dec 2026 |
| M313 | `disk.folders` | F1 Utils▲ | `disk-rows.folder-utils` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M314 | `disk.banks` | F1 Utils▲ | `disk-rows.bank-utils` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M315 | `disk.presets` | F1 Utils▲ | `disk-rows.preset-utils` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M316 | `disk.drives` | F6 Info… | `disk-dialog.info` | folders, banks, presets and samples have their own | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 17 Dec 2026; documented (the others) |
| M317 | `disk.presets`, `disk.samples`, `disk.sequences` | F4 Load… | `disk-dialog.load-item` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented |
| M318 | `disk.samples` | F5 audition | same | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented |
| M319 | `disk-rows.drive-utils` | F1 Mount | `disk.drives` | looks for SCSI drives at once | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; inferred (where it goes) |
| M320 | `disk-rows.drive-utils` | F2 CpySys | `disk-dialog.copy-system` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | measured 16 Dec 2026 |
| M321 | `disk-rows.drive-utils` | F3 Format… | `disk-dialog.format` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented |
| M322 | `disk-rows.drive-utils` | F4 FormatLL | `disk-dialog.low-level-format` | SCSI disks only | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented |
| M323 | `disk-rows.drive-utils` | F5 Backup | `disk-dialog.backup` | SCSI disks only | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented |
| M324 | `disk-rows.drive-utils` | F6 Find… | `disk-dialog.find` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 17 Dec 2026 |
| M325 | `disk-rows.folder-utils` | F2 New | `disk-dialog.folder-new` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented |
| M326 | `disk-rows.folder-utils` | F3 Delete | `disk-dialog.folder-delete` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented |
| M327 | `disk-rows.folder-utils` | F4 Rename | `disk-dialog.folder-rename` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented |
| M328 | `disk-rows.folder-utils` | F6 Find… | `disk-dialog.find` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M329 | `disk-rows.bank-utils` | F3 Delete | `disk-dialog.bank-delete` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented |
| M330 | `disk-rows.bank-utils` | F4 Name | `disk-dialog.bank-name` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented |
| M331 | `disk-rows.bank-utils` | F6 Find… | `disk-dialog.find` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M332 | `disk.presets` | F5 Sprint | `sprint.browser` | **loads the preset shown** | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented; code |
| M333 | `disk-rows.preset-utils` | F6 Find… | `disk-dialog.find` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M334 | `disk-rows.browse`, `disk-rows.drive-utils`, `disk-dialog.info`, `disk-dialog.find` | Exit | `disk.drives` | from the other browsers, back to that browser | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026 (drives); inferred (the others) |
| M335 | `disk-dialog.copy-system` | F6 OK | `disk.drives` | `Saving System to Floppy` | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 16 Dec 2026; inferred (where it goes) |
| M336 | `disk-dialog.format` | F6 OK | `disk.drives` | about two minutes for a floppy; asks whether to do another | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M337 | `disk-dialog.low-level-format` | F6 OK | `disk.drives` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M338 | `disk-dialog.backup` | F6 OK | same | goes on to the next page, then copies | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M339 | `disk-dialog.folder-delete` | F6 OK | `disk.folders` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M340 | `disk-dialog.bank-delete` | F6 OK | `disk.banks` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M341 | `disk-dialog.folder-new`, `disk-dialog.folder-rename` | F6 OK | `disk.folders` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M342 | `disk-dialog.bank-name` | F6 OK | `disk.banks` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M343 | `disk-dialog.load-item` | F6 OK | `disk.presets` | replaces what has that number | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M344 | `disk-dialog.*` | F1 Cancel | `disk.*` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M345 | `sprint.browser` | F1 Utils▲ | `sprint.utils` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M346 | `sprint.utils` | F5 SprntOff | `disk.presets` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented |
| M347 | `sprint.browser` | F3 Mark… | `sprint.mark` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented |
| M348 | `sprint.mark` | F6 Go | `sprint.browser` | F4 sets the mark; F3 sets it and writes all marks to flash | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M349 | `sprint.mark` | F1 Cancel | `sprint.browser` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M350 | `sprint.browser` | Exit | `main.multi` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | inferred |
| M351 | `seq.edit` | Exit | `main.multi` | **not to Master** | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | measured 17 Dec 2026 |
| M352 | `seq.manage` | Exit | `main.multi` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | inferred |
| M353 | `seq.edit` | F5 Manage | `seq.manage` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | measured 17 Dec 2026 (the label); documented |
| M354 | `seq.manage` | F5 Edit | `seq.edit` | the manual gives F5 and, elsewhere, F3 | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented; code |
| M355 | `seq.edit` | Next Page | `seq.initial-tracks` | needs a recorded sequence | `F0 18 7F 00 00 40 6B 00 01 F7 F0 18 7F 00 00 40 6B 00 00 F7` | documented |
| M356 | `seq.initial-tracks` | Previous Page | `seq.edit` | – | `F0 18 7F 00 00 40 69 00 01 F7 F0 18 7F 00 00 40 69 00 00 F7` | inferred |
| M357 | `seq.initial-tracks` | F1 Tempo… | `seq-dialog.initial-tempo` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; code |
| M358 | `seq.edit` | F1 Utils▲ | `seq-rows.edit-utils` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M359 | `seq.edit` | F2 Tools▲ | `seq-rows.edit-tools` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented |
| M360 | `seq.edit` | F3 Setup▲ | `seq-rows.edit-setup` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | measured 11 Dec 2026; documented |
| M361 | `seq.edit` | F4 Locate… | `seq-dialog.locate` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented |
| M362 | `seq.edit` | F6 TRNSPRT | `seq-rows.transport` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M363 | `seq.manage` | F1 Utils▲ | `seq-rows.manage-utils` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M364 | `seq.manage` | F2 Name… | `seq-dialog.name` | the manual's picture; its text says F3 | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented; code |
| M365 | `seq.manage` | F3 Export… | `seq-dialog.export` | the manual's picture; its text says F5 | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented; code |
| M366 | `seq.manage` | F4 Loop | same | loop on or off | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented; code |
| M367 | `seq.manage` | F6 TRNSPRT | `seq-rows.transport` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M368 | `seq-rows.manage-utils` | F1 Erase… | `seq-dialog.erase` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; code |
| M369 | `seq-rows.manage-utils` | F2 Copy… | `seq-dialog.copy` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented; code |
| M370 | `seq-rows.manage-utils` | F5 Memory | `seq-dialog.memory` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented; code |
| M371 | `seq-rows.manage-utils` | F6 Jukebx | `seq-dialog.jukebox` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; code |
| M372 | `seq-dialog.erase` | F6 OK | `seq.manage` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M373 | `seq-dialog.copy` | F6 OK | `seq.manage` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M374 | `seq-dialog.export` | F6 OK | `seq.manage` | a bank with that number is there: `Destroys bank … Continue?` first | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes); code |
| M375 | `seq-dialog.erase`, `seq-dialog.copy`, `seq-dialog.memory`, `seq-dialog.jukebox`, `seq-dialog.name`, `seq-dialog.export`, `seq-rows.manage-utils` | Exit | `seq.manage` | the jukebox stops | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | documented (jukebox); inferred (the others) |
| M376 | `seq-dialog.locate`, `seq-dialog.initial-tempo`, `seq-rows.edit-utils`, `seq-rows.edit-tools`, `seq-rows.edit-setup`, `seq-rows.transport`, `seq-tool.*` | Exit | `seq.edit` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | documented (locate); inferred (the others) |
| M377 | `seq-rows.edit-utils` | F1 Cut/Cpy | `seq-tool.cut-copy` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; code |
| M378 | `seq-rows.edit-utils` | F2 Paste | `seq-tool.paste` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented; code |
| M379 | `seq-rows.edit-utils` | F3 TrkDel | `seq-tool.track-delete` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented; code |
| M380 | `seq-rows.edit-utils` | F4 TrkCopy | `seq-tool.track-copy` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented; code |
| M381 | `seq-rows.edit-utils` | F6 UNDO! | `seq.edit` | then `REDO!` | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; code; inferred (where it goes) |
| M382 | `seq-rows.edit-tools` | F1 Qntize | `seq-tool.quantize` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; code |
| M383 | `seq-rows.edit-tools` | F2 Trnspse | `seq-tool.transpose` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | documented; code |
| M384 | `seq-rows.edit-tools` | F3 Velocty | `seq-tool.velocity` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | documented; code |
| M385 | `seq-rows.edit-tools` | F4 Chnlize | `seq-tool.channelize` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented; code |
| M386 | `seq-rows.edit-tools` | F5 Extract | `seq-tool.extract` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | documented; code |
| M387 | `seq-tool.*` | F6 OK | `seq.edit` | acts | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented; inferred (where it goes) |
| M388 | `seq-tool.*` | F1 Cancel | `seq.edit` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented; inferred (where it goes) |
| M389 | `seq-rows.edit-setup` | F1 Metro… | `seq-setup.metronome` | – | `F0 18 7F 00 00 40 62 00 01 F7 F0 18 7F 00 00 40 62 00 00 F7` | documented |
| M390 | `seq-rows.edit-setup` | F2 Clock… | `seq-setup.clock` | – | `F0 18 7F 00 00 40 64 00 01 F7 F0 18 7F 00 00 40 64 00 00 F7` | measured 11 Dec 2026; documented |
| M391 | `seq-rows.edit-setup` | F3 Input… | `seq-setup.input` | – | `F0 18 7F 00 00 40 66 00 01 F7 F0 18 7F 00 00 40 66 00 00 F7` | measured 11 Dec 2026; documented |
| M392 | `seq-rows.edit-setup` | F4 Record… | `seq-setup.record` | – | `F0 18 7F 00 00 40 68 00 01 F7 F0 18 7F 00 00 40 68 00 00 F7` | documented |
| M393 | `seq-rows.edit-setup` | F5 Loop… | `seq-setup.loop` | – | `F0 18 7F 00 00 40 6A 00 01 F7 F0 18 7F 00 00 40 6A 00 00 F7` | measured 11 Dec 2026; documented |
| M394 | `seq-rows.edit-setup` | F6 Trnsprt | `seq-setup.transport` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | documented |
| M395 | `seq-setup.*` | Next Page | next | – | `F0 18 7F 00 00 40 6B 00 01 F7 F0 18 7F 00 00 40 6B 00 00 F7` | documented; inferred (that it stops at the end) |
| M396 | `seq-setup.*` | Previous Page | prev | – | `F0 18 7F 00 00 40 69 00 01 F7 F0 18 7F 00 00 40 69 00 00 F7` | documented; inferred (that it stops at the end) |
| M397 | `seq-setup.*` | Exit | `seq.edit` | – | `F0 18 7F 00 00 40 5E 00 01 F7 F0 18 7F 00 00 40 5E 00 00 F7` | documented |
| M398 | `seq-setup.loop` | F6 Set | `seq.edit` | – | `F0 18 7F 00 00 40 6C 00 01 F7 F0 18 7F 00 00 40 6C 00 00 F7` | measured 11 Dec 2026 (the key); documented; inferred (where it goes) |
| M399 | `off` | power-on: Disk | `main.multi` | no SCSI drives are looked for and no bank is auto-loaded | none | code |
| M400 | `off` | power-on: OS floppy in the drive | `power.update` | – | none | measured 17 Dec 2026; code; documented |
| M401 | `power.update` | Enter | `main.multi` | **writes the OS in flash**, then starts | none: SysEx isn't running yet | measured 17 Dec 2026; code; documented |
| M402 | `power.update` | Exit | `main.multi` | starts the OS in flash | none: SysEx isn't running yet | code; documented |
| M403 | `off` | power-on: a self-test fails | `power.test-failed` | – | none | code |
| M404 | `power.test-failed` | Enter | `main.multi` | Exit hangs the unit | none: SysEx isn't running yet | code |
| M405 | `off` | power-on: no good OS in flash | `power.no-system` | – | none | code |
| M406 | `power.no-system` | insert an OS floppy | `power.update` | – | none | code |
| M407 | `off` | power-on: Previous Page+Next Page | `power.debug-monitor` | a cursor key held alone does the same | none | code |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | load a bank | `bank-load.choose` | choose, F6; at the question F6 replaces the RAM bank. F4 Merge adds instead | measured 17 Dec 2026; documented |
| T2 | save the RAM bank | `bank-save.choose` | choose an empty bank, F6 | documented |
| T3 | give a MIDI channel a preset | `main.multi` | cursor to the channel and its preset, then the wheel or the keypad | documented |
| T4 | play one preset on all channels | `midi.mode` | MIDI mode Omni; or F1 Whole at `main.mode` | documented |
| T5 | find the device ID | `midi.mode` | read `MIDI Device ID`; 0 from the factory | documented; measured 11 Dec 2026 |
| T6 | see the OS version | `master.about` | – | measured 17 Dec 2026 |
| T7 | see what is fitted | `master.about-config` | – | measured 11 Dec 2026; documented |
| T8 | see free memory | `master.memory` | – | measured 17 Dec 2026 |
| T9 | check an output without a bank | `master.tones` | set Submix; it sounds until you leave | documented |
| T10 | stop hanging notes | `sample-edit.main` | opening it is enough | documented |
| T11 | load a bank at power-on | `master.bank-auto` | choose, F6 Save | documented |
| T12 | start up past a bad SCSI drive or auto-load bank | `off` | hold Disk while switching on | code |
| T13 | record a sample | `sampling.create` | Thresh, Input, Source, Length; F5 Arm or F6 Force; then Keep or Place | measured 11 Dec 2026 |
| T14 | undo a sample edit | `sample-edit.main` | F6 UNDO!, before the next edit; enable it first at `setup.misc` | documented |
| T15 | make a preset from a sample | `sample-manage.place` | set the keys, Place | documented |
| T16 | edit the filter | `voice-edit.amp.filter` | for all voices get there by Global, F6 Edit All | documented |
| T17 | edit the patch cords | `voice-edit.cords.00-05` | PAGE keys for the rest | documented |
| T18 | send a preset out | `preset-manage.utils` | F2 Dump… sends at once | measured 17 Dec 2026 (no dialog); documented (what it sends); code |
| T19 | send a sample out | `sample-manage.dump` | Direction to Transmit first, then F6 | documented |
| T20 | load a MIDI file, WAVE or AIFF | `disk.banks` | from a DOS floppy: each file shows as a bank. Pick it, then F2 Browse, F5 Samples or F6 Seqs, F4 Load… | documented |
| T21 | follow external clock | `seq-setup.clock` | Clock Source external. The arpeggiator follows too | documented |
| T22 | record a track | `seq.edit` | track mode R, then Record and Play on the transport keys | documented |
| T23 | keep a preset or sequence without a disk | `preset-manage.copy` | copy it to flash: a preset number with `I`, a sequence number with `z` | documented |
| T24 | copy the OS to a floppy | `disk-dialog.copy-system` | F6 | measured 16 Dec 2026; documented |
| T25 | protect a disk | `disk-dialog.info` | F4 Lock, F6 OK. It locks that SCSI ID on this unit, not the disk itself | documented |

## Take care

The route finder refuses the moves and states named here by ID or in backticks, unless told `--unsafe`. **No
diagnostics test should be started for curiosity**: E-mu's manual says some can destroy the data on a hard disk. The
password is in that manual.

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | M89 | the whole RAM bank is erased: presets, samples, sequences | documented |
| H2 | M57, M410 | the RAM bank is replaced by the one loaded | measured 17 Dec 2026 (from the chooser); documented; code |
| H3 | M56, M409 | with an empty RAM bank, loading starts with no question. From the bank browser F4 does it, from the chooser F6. Read the screen before the next key | measured 17 Dec 2026 (the chooser); code |
| H4 | M59, M411, M343 | loads into the RAM bank in use. A single preset, sample or sequence replaces what has the number chosen | documented |
| H5 | M63 | writes a bank to disk. It starts on the number last loaded, so F6 at once replaces the original; the unit asks first | documented |
| H6 | M167, M418, M419, M420, M181, M182, M422, M372 | erases the preset, sample or sequence. After a preset it can ask whether to erase the samples only that preset uses: **a second F6 erases them too**. After a sample it also offers to defragment. Only an erased sample could come back from disk; nothing here has an undo | documented; code; inferred (no undo) |
| H7 | M165, M183, M373 | replaces what is at the destination. It asks first: `Overwrite …?` | documented (sample); code (preset; sequence: the text is there, its use not traced) |
| H8 | M164 | writes an empty preset to the number chosen; on a number in use it asks `Insert a preset?` first | documented; code |
| H9 | M166, M188, M374 | writes to disk. An existing bank is erased first, whole, not added to | documented |
| H10 | M184, M433 | **with Direction on Receive** (as it stood on the unit walked) the next sample that comes in replaces the sample chosen, after a question. On Transmit it sends about 4 minutes for each second of 44.1 kHz audio, and the unit ignores all MIDI meanwhile | documented (Receive); measured 11 Dec 2026 (Transmit) |
| H11 | Dump… in Preset Manage | harmless to the unit (and refused for a flash preset): F2 sends the preset's SysEx at once, with no dialog. **A second E-mu on the line replaces its preset of that number** | measured 17 Dec 2026 (no dialog); documented (what it sends); code |
| H12 | M185 | moves all samples together in memory; also done at every save to disk. Contents aren't changed | documented |
| H13 | M101 | Erase clears all flash presets and sequences; RAM->F replaces flash presets with those in RAM; F->RAM replaces RAM; Compact reorders the flash, so don't switch off meanwhile | documented; inferred (switching off) |
| H14 | M336, M337 | everything on the disk is lost | documented |
| H15 | M335 | replaces what is on the floppy with a copy of the OS; offers to format it if it isn't formatted | measured 16 Dec 2026; documented |
| H16 | M338 | **the RAM bank is used as the buffer and lost**; banks with the same numbers on the destination are replaced | documented |
| H17 | M339, M340 | a folder goes with all its banks | documented |
| H18 | M145, M139, M429, M431, `running-test.hd-write`, `running-test.auto` | **destroys all data on the hard disk**. HDwrite asks twice, Auto once; HDread starts at once [code]. Auto also the RAM bank and, as it writes to the floppy drive, probably the floppy in it | documented; inferred (the floppy) |
| H19 | M146, `running-test.hd-media` | by the service notes it only lists the disk's defects. Kept off limits here: one wrong key on that row is HDwrite | documented; inferred (the caution) |
| H20 | M424, `running-test.floppy-write` | overwrites the whole floppy, again and again | documented |
| H21 | M426, M427, `running-test.ram` | **destroys every sample and preset in RAM.** It asks first only if the bank holds something [code]; with an empty bank it starts at once, and a script can't stop it. One full cycle over 72 MB took more than 10 minutes, and the unit answered no MIDI until it ended. Create Sample's settings were reset too | measured 12 Dec 2026; documented |
| H22 | M135 | all Master settings go back to the factory's: MIDI mode and channels, device ID, SCSI ID, and Avoid Host on ID to none, which matters with a computer on the SCSI bus. Recalibrate afterwards | documented; code (which settings are kept there) |
| H23 | M81 | stores new limits for the volume control and the wheel. OK without turning them stores wrong ones; needs hands | documented; inferred (wrong limits) |
| H24 | M113 | divides the CPU RAM again between presets and sequences. By the code the RAM bank stays, and a limit can't go below what is in use; untried, so save it first | documented; code |
| H25 | M186, M199, M218, M223, M228, M251, M416 | adds a voice, zone or link to the preset, some with no question. No undo: delete it by hand | documented; inferred (no undo) |
| H26 | M232, M254, M413 | edits the preset; M413 deletes its selected voices. Combine keeps only the first voice's settings; GetMS replaces the voice's samples | documented |
| H27 | M292 | nearly every tool changes the sample for good (not Copy, nor setting loop points or the loop type). Opening a tool changes nothing: first comes a page or a question, and the last OK processes. **Truncate and Reverse have only the start-and-end page, so their first OK processes**; DCFilter has a bare OK; SwapLR, S<->M and Integrty ask. Integrty repairs the whole bank. No tool has been opened on a unit | documented; code |
| H28 | M265, M381 | one step only, and it swaps: pressed twice you are back. Sample undo works only if it is enabled at Setup → Misc, keeps its copy on the system drive (needs room there), and doesn't cover loop points. Sequence redo doesn't cover recordings | documented |
| H29 | M387 | changes the sequence. Track Delete is for good | documented |
| H30 | M401 | replaces the OS. See [boot-and-firmware.md](https://wiki.jamtronix.com/e6400/boot-and-firmware/index.md#firmware-update) | measured 17 Dec 2026; documented; code |
| H31 | `power.debug-monitor` | the unit should hang until it is switched off and on | code; inferred |
| H32 | Switching off | **the RAM bank is gone**: presets, samples, sequences, edits and the mixer's map, unless saved. Kept: Master settings, flash presets and sequences. Never saved, even with the bank: the sequencer's loop and locate points. The ADC Gain goes back to 0 dB | documented; code (the mixer's map) |
| H33 | Sample Edit, its key | opening the module stops every note: good against a hanging note, bad in a show | documented |
| H34 | SoundSprint | each preset you scroll over is loaded into RAM; after ten, the oldest of them is dropped | documented |
| H35 | Assignable Keys | **held for two seconds they are reprogrammed** to the screen showing | documented |
| H36 | M52: the list view of the mixer | the main screen stays a list until View is pressed again, and there **F6 opens the Mode row at once**. A script that sends F6, F3 for View switches the unit to Split instead, until Multi is pressed. Read the bottom line first | measured 17 Dec 2026 |

## Remote navigation

Stock EOS has a whole remote panel over SysEx (product `7F`): every key, the wheel, the screen. The walk was done with
it. The full list is in [midi-undocumented.md](https://wiki.jamtronix.com/e6400/midi-undocumented/index.md).

| ID | Rule for a script | Tag |
|---|---|---|
| N1 | **The messages here are for device ID 0**, the default. For another ID change the fourth byte, in every message. `7F` there is not accepted. The fifth byte is free; the unit repeats it in its answers | measured 11 Dec 2026; code |
| N2 | Open a session first: `F0 18 7F 00 00 10 F7`. The unit answers `F0 18 7F 00 00 7F 11 00 08 F7` within 40 ms. Without it nothing below is accepted. Close with `F0 18 7F 00 00 11 F7` | measured 11 and 14 Dec 2026 |
| N3 | A press is two messages: press, with `01` before `F7`, then release, with `00`: `F0 18 7F 00 00 40 kk 00 01 F7`, `F0 18 7F 00 00 40 kk 00 00 F7`, kk = the key's code in hex. The Remote cells in Moves hold both. **Never send a code below 81** (`51` hex) | measured 11 Dec 2026; code (below 81) |
| N4 | Read the screen before every soft key: `F0 18 7F 00 00 51 F7` returns a 240×64 picture ([format](https://wiki.jamtronix.com/e6400/midi-undocumented/index.md)). The same F key does something else on the next row, and some of it erases | measured 11 Dec 2026 |
| N5 | The unit says nothing back about a remote press. Wait 0.25–0.4 s between presses that change the page, 0.12 s for DEC and INC, then read the screen. The picture comes only after the redraw: up to 2.4 s after Exit, longer after several presses | measured 11 and 14 Dec 2026 |
| N6 | If no picture comes within 8 s, empty the input and ask until two answers agree. Giving up sooner leaves you one picture behind | measured 14 Dec 2026 |
| N7 | Which state: first the bottom line (soft-key labels, a message line or nothing), then the title. A ▲ row keeps its module's title, so **only the labels tell `master.memory` from `master.utils`** | measured 17 Dec 2026 |
| N8 | To set a list field: DEC more often than it has values, then INC the number of steps. Values stop at the ends. A preset takes digits: three, or fewer and Enter | measured 11 Dec 2026; documented (digits) |
| N9 | Some settings need no panel: [midi-documented.md](https://wiki.jamtronix.com/e6400/midi-documented/index.md) has most parameters, and bank loading and saving have messages of their own ([midi-undocumented.md](https://wiki.jamtronix.com/e6400/midi-undocumented/index.md), untried) | measured 11 Dec 2026 (parameters); code (bank loading) |
| N10 | `F0 18 7F 00 00 7F 00 F7` makes the unit ignore its own panel, `F0 18 7F 00 00 7F 01 F7` gives it back. Don't leave it ignored: a person couldn't help any more | code |
| N11 | Holding one key while pressing another: send both presses, then both releases. Untried, so no Remote cell relies on it | inferred |

**When lost**: send Exit, read the screen, and repeat until the mixer with the arrow shows, the mixer as a list (H36), or the
single-preset screen. Five presses were enough from every page tried, and more do no harm: Exit does nothing there [measured 17 Dec 2026]. It also
cancels every dialog tried; at the sample fault notice it goes on into the module first. Not tried: the take, Recalibrate, a
running sequencer. It doesn't work in the traps below, and while a disk is being written, formatted or
scanned you have to wait.

### Traps for a script

| ID | Trap | Why | Can a script get in | Way out | Tag |
|---|---|---|---|---|---|
| X1 | `running-test.*`: any diagnostics test | EOS takes SysEx from its queue only in its main loop (0x1010A2) and while the sequencer locates (0x89CB0); a test runs outside both and reads only the panel's own keys. Floppy tests also switch the MIDI chip's interrupts off (0x101166) | **yes**: the password and every test key can be sent | on the panel: Exit, Enter or DONE, see the moves; Auto, and the rest if nothing helps: the power switch. If the E6400 still seems silent after that, restart the MIDI interface: once, the interface's input stayed deaf after the floppy test, through a power cycle of the E6400, until the interface itself was reset | code; measured 12 Dec 2026 (the RAM test answers nothing until it ends); 17 Dec 2026 (the floppy Read test: from OK on no screen, no panel session, no identity reply, and it ran on whatever was sent; the interface); untested for the others; inferred (the power switch) |
| X2 | `sampling.armed` | the arming loop reads the panel and the inputs, not SysEx. Keys sent meanwhile run afterwards, on whatever screen is there | **yes**: F5 Arm | a sound over Thresh on either input; or Exit on the panel | measured 11 Dec 2026; code |
| X3 | `sampling.key-armed` | the same, waiting for one note. **F4 is Key on Create Sample but Keep on the take**, so a Keep sent when the take hasn't happened lands here. F6 has the same problem: **Force on Create Sample, Place on the take**, which adds a voice to the preset | **yes**: F4 Key | the Trig Key note by MIDI: note 72 on channel 1 unless changed; or Exit on the panel | measured 12 Dec 2026; inferred (Exit) |
| X4 | `sampling.recording` | the same loop | **yes**: F6 Force | by itself when Length runs out, so set Length first; or Exit on the panel | measured 11 Dec 2026; code |
| X5 | MIDI Device ID changed, at MIDI Mode or by Initialize EEPROM | messages with the old ID are ignored, and `7F` isn't accepted for the panel | **yes** | use the new ID. Unknown ID: the identity request `F0 7E 7F 06 01 F7` answers with it | code; inferred (the recovery) |
| X6 | SCSI ID, termination or Avoid Host on ID changed while controlling over SCSI | the link to the computer goes | **yes** | over MIDI, or on the panel | inferred |
| X7 | a sample dump being sent | all MIDI is ignored until it has finished: about 4 minutes for each second of audio | **yes**: F6 Dump with Transmit | wait; Exit on the panel isn't known to stop it | measured 11 and 14 Dec 2026; inferred (Exit) |
| X8 | `power.update`, `power.test-failed`, `power.no-system`, `power.debug-monitor` | EOS isn't running, so nothing reads SysEx | no: power-on only | the panel, or the power switch | code; inferred |
| X9 | `sample-manage.waiting` | it waits for a sample dump from outside; whether it takes remote keys meanwhile isn't known | **yes**: F6 Dump with Direction on Receive | send it a sample dump, or Abort on the panel | code; inferred |

**Not traps**: disk operations (no answer until they are done, then all goes on), a playing sequencer (about a quarter
of the SysEx answers were lost, so ask again [measured 17 Dec 2026]), dialogs, ▲ rows and pages: a remote Exit left
every one tried [measured 17 Dec 2026].

## Open questions

| ID | Question |
|---|---|
| Q1 | Everything tagged documented without a date: is it so on the unit? Not pressed yet: Whole, Layer, Arp, SetBCh, Place, Erase, Flash, Format, Backup, Recal, InitEE, all 24 Sample Edit tools, and the pages under Sequence Manage, Links, Global and voice editing |
| Q2 | Do the PAGE keys stop at the ends of the groups in Global, Links, voice editing and the sequencer's setup, as they do in Voices? |
| Q3 | The Sample Edit tools are read from the code and the manual only: does each open its page first, as both say? |
| Q4 | Does the RAM bank really survive Save at Memory Configuration, as the code says? |
| Q5 | What do the list pages 2 and 3 show on a unit with the effects card? |
| Q7 | Does Seq in Master open the page used last, or Sequence Edit always? It opened Sequence Edit each time; the manual has Sequence Manage |
| Q8 | Does a remote Exit get out of the diagnostics tests other than floppy Read? By the code, no |
| Q10 | What Synth Attack (Tuning) and Drive Saver (SCSI / Disk) do; the manuals used here name neither |
