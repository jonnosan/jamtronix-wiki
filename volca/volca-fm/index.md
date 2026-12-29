# Korg volca fm (original)

The original volca fm (2016): 6-operator, 3-voice FM with a 16-step sequencer, MIDI IN only. **No firmware has been
read for this model**: this page collects what is documented and what others have published. The fm2 is a different
product (MIDI IN and OUT, other firmware) and is not covered.

| ID | Item | Value | Tag |
|---|---|---|---|
| I1 | Firmware studied | none read. The maker's latest is **1.07** (10 Sep 2019, [Korg](https://www.korg.com/us/support/download/software/0/558/3012/)); 1.08 and 1.09 exist only as an unofficial build | documented (Korg's download page); the unofficial build reported |
| I2 | Units examined | none | — |
| I3 | Findings as of | 20 Dec 2026 | — |

## Documented MIDI

Restated from Korg's [MIDI implementation](https://www.korg.com/us/support/download/manual/0/558/2963) (text, 8 Apr
2016) and [chart](https://www.korg.com/us/support/download/manual/0/558/2974), and the owner's manual.

| ID | Item | What is documented | Tag |
|---|---|---|---|
| M1 | Ports | MIDI IN only; nothing is transmitted | documented |
| M2 | Channel | 1–16, set at power-on (MEMORY held, then a step key) and remembered | documented |
| M3 | Notes | note on/off 0–127; velocity in note-on is not used (CC 41 sets it) | documented |
| M4 | CCs | 40 transpose, 41 velocity, 42/43 modulator attack/decay, 44/45 carrier attack/decay, 46/47 LFO rate/pitch depth, 48 algorithm, 49/50 arpeggiator type/division; all need the "receive short messages" global on | documented |
| M5 | Other channel messages | pitch bend and All Notes Off received; program change not received | documented |
| M6 | SysEx | receives Yamaha DX7 voice data: one voice or a 32-voice bank. No dump request and no pattern dump documented | documented |
| M7 | Clock | with the clock source on Auto: Clock, Start, Stop, Continue and Song Position (step 1–16 only); ignored on Internal | documented |

## Power-on keys

| ID | Held at power-on | What happens | Tag |
|---|---|---|---|
| K1 | MEMORY, then a step key 1–16 | sets the MIDI channel | documented |
| K2 | FUNC | the global parameters (keys 1–8); REC saves and restarts, PLAY cancels | documented |
| K3 | FUNC + MEMORY | factory reset of programs and sequences; REC confirms, PLAY cancels | documented |
| K4 | REC | shows the firmware version | reported ([an owner's manual copy](https://www.manualslib.com/manual/1423127/Korg-Volca-Fm.html); not in the owner's manual edition we read) |

The key combination that puts the unit into update-receive mode is in Korg's updater instructions; it is not
restated here (not checked).

## Hardware and update format (reported)

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | CPU | **Cypress/Spansion FM4 MB9BF164L (Arm Cortex-M4F)**, from a J-Link session that dumps flash `0x0`–`0x40000` | reported ([Emil's Projects](https://uglyduck.vajn.icu/ep/archive/2018/01/)) |
| H2 | Flash layout | the update's two files load at `0x0` (`sys_1`) and `0x20000` (`sys_2`): the two 128 KB halves of a 256 KB flash | reported (same page) |
| H3 | Update delivery | audio played into SYNC IN, as on the other first-generation volcas, but a different modulation family from the bass and beats ([boot-and-firmware.md](https://wiki.jamtronix.com/volca/boot-and-firmware/index.md) covers those) | reported (same page) |
| H4 | Encoding | Emil's `volca_fw_encode` / `volca_fw_decode` re-create Korg's update audio bit for bit, so it is a plain encoding with no encryption | reported ([Emil's decoder and encoder](https://uglyduck.vajn.icu/ep/archive/2018/01/MIDI_Note_Velocity_for_Korg_Volca_FM.html)) |
| H5 | Service manual | none published for the fm (Korg's [volca bass service manual](https://cdn.hackaday.io/files/1698407266434560/korg_volca_bass_sm.pdf) exists) | reported |

## Unofficial firmware and tools

The volca fm's page on [altstrument.org](https://altstrument.org/devices/korg-volca-fm) lists these:

| ID | Project | What | Tag |
|---|---|---|---|
| A1 | **Unofficial firmware 1.08 / 1.09** ([announcement](https://www.reddit.com/r/volcas/comments/dj7f7v/volca_fm_firmware_108_unofficial_velocity_on_note/), mirrors for [1.08](https://ranzee.com/korg-volca-fm-firmware-1-08-unofficial-update/) and [1.09](https://ranzee.com/volca-fm-firmware-1-09-unofficial/); [altstrument](https://altstrument.org/firmware/korg-volca-fm/pajen-volca-fm)) | note velocity, Yamaha/Dexed SysEx, chorus CCs, program and pattern load by CC, LFO fixes; 1.09 adds DX7-editor parameter tweaking. Two files (`sys_1`, `sys_2`), binary only, no licence, original fm only. How it was made is not written up | reported |
| A2 | [pajen/volcafmpatchdecoder](https://github.com/pajen/volcafmpatchdecoder) ([altstrument](https://altstrument.org/firmware/korg-volca-fm/volcafmpatchdecoder)) | decodes the fm's audio program export (a WAV from SYNC OUT) into DX7 SysEx; C source | reported |
| A3 | [ahihi/fmfriend](https://github.com/ahihi/fmfriend) ([app](https://fmfriend.foldplop.com/), [altstrument](https://altstrument.org/firmware/korg-volca-fm/fmfriend)) | Web MIDI program editor | reported |
| A4 | [synthmata Volca FM Editor](https://github.com/synthmata/synthmata.github.io) ([app](https://synthmata.com/volca-fm/), [altstrument](https://altstrument.org/firmware/korg-volca-fm/synthmata-volca-fm)) | Web MIDI editor for the fm and fm2 | reported |
| A5 | [privatepublic-de/volca-fm-generator](https://github.com/privatepublic-de/volca-fm-generator) ([app](https://privatepublic-de.github.io/volca-fm-generator/), [altstrument](https://altstrument.org/firmware/korg-volca-fm/volca-fm-generator)) | builds voices, exports `.syx` | reported |
| A6 | [kristianj/volcafm](https://github.com/kristianj/volcafm) ([altstrument](https://altstrument.org/firmware/korg-volca-fm/volca-fm-midi-mapper)) | a velocity-to-CC and sustain shim | reported |

Related custom firmware for other volcas built with Emil's tools: [mpasserini/volca-bass-custom-firmware](https://github.com/mpasserini/volca-bass-custom-firmware)
(bass); [hj-oja/vdcf](https://github.com/hj-oja/vdcf) (volca drum, which notes that its update boot loader is separate
and never overwritten).

## Open questions

| ID | Question |
|---|---|
| Q1 | The update modulation and packet format for the fm, written down |
| Q2 | Does the fm carry the same undocumented transmitter and SysEx pattern librarian as the bass and beats ([midi-undocumented.md](https://wiki.jamtronix.com/volca/midi-undocumented/index.md))? Its implementation documents no SysEx beyond DX7 voice data |
| Q3 | What the unofficial 1.08 changes in the image, and where |
| Q4 | Is there a factory test mode, as on the bass? |
