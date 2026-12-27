# Emax II: undocumented MIDI

What is known of the Emax II's SysEx without E-mu's Emax II document: the messages a third-party editor, an owner's [CTRLR panel for the Emax II](https://synth-diy.org/yg-archives2/raw/emax/files/8_CTRLR-Panel-EmaxII/1_emaxII.panel), sends, and
the first Emax's documented command set, which they match.

## Summary

The [CTRLR panel for the Emax II](https://synth-diy.org/yg-archives2/raw/emax/files/8_CTRLR-Panel-EmaxII/1_emaxII.panel),
shared by an owner in the Emax users' group, edits voice and preset parameters with `F0 18 02 …` messages. `18` is
E-mu's ID and `02` the product byte E-mu gave the first Emax; the commands and their byte layout are those of E-mu's
[Emax MIDI and RS-422 specs](https://synth-diy.org/yg-archives2/raw/emax/files/32_EmaxMIDI.pdf) (software 3.0,
16 Dec 1986). So the Emax II very probably answers to the Emax's command set, at least in part (inferred). Nothing here
was tried on a unit.

## Messages

### Sent by the CTRLR panel

| ID | Message | What the panel uses it for | Tag |
|---|---|---|---|
| X1 | `F0 18 02 1A 00 57 00 pp vv F7` | change voice parameter `pp` to `vv`, keys 0 to 87 (`00`–`57`), primary voice, current preset. Parameters the panel names: two AHDSR envelopes (`00`–`04` and `27`–`2B`), LFO rate, delay and variation (`05`–`07`), vibrato `08`, tuning `09`, velocity amounts (`0A`–`10`), tremolo `0D`, filter cutoff, Q, envelope amount and tracking (`1F`–`21`, `2F`), Q `2C`, pan `30`–`32`, delay `33`, attenuation `34`, chorus `19`, `35` | reported ([CTRLR panel](https://synth-diy.org/yg-archives2/raw/emax/files/8_CTRLR-Panel-EmaxII/1_emaxII.panel)) |
| X2 | `F0 18 02 1B 7F pp vv F7` | change parameter `pp` of the current preset (`7F`): realtime control destinations `18`–`1F` (wheels, pressure, pedal, MIDI controllers A and B, footswitches), the MIDI controller numbers they answer to `28`–`2D`, omni/poly `21`, pitch-bend range `3D`, velocity curve `40`, arpeggiator settings `2E`–`3C`, `43`, `44`, and twelve parameters at the even numbers `00`–`16` | reported ([CTRLR panel](https://synth-diy.org/yg-archives2/raw/emax/files/8_CTRLR-Panel-EmaxII/1_emaxII.panel)) |
| X3 | `F0 18 02 1E pp F7` | choose preset `pp` (0–99) | reported ([CTRLR panel](https://synth-diy.org/yg-archives2/raw/emax/files/8_CTRLR-Panel-EmaxII/1_emaxII.panel)) |
| X4 | `F0 18 02 16 10 36 vv F7` | the panel's "clock source" control. In E-mu's Emax document `16` is **Erase Preset**, with the next byte the preset number (`10` = 16): on a unit that follows that document this message erases preset 16. Don't send it | reported ([CTRLR panel](https://synth-diy.org/yg-archives2/raw/emax/files/8_CTRLR-Panel-EmaxII/1_emaxII.panel)); documented for the Emax ([E-mu, 1986](https://synth-diy.org/yg-archives2/raw/emax/files/32_EmaxMIDI.pdf)); effect on the Emax II inferred |
| X5 | arpeggiator tempo edits | crashed the panel author's Emax II, so the panel leaves them out; its velocity-to-pitch and velocity-to-Q controls did not work | reported ([panel author's note](https://synth-diy.org/yg-archives2/raw/emax/files/8_CTRLR-Panel-EmaxII/2_Note.txt)) |
| X6 | `F0 18 02 1A 00 57 02 1F vv F7` | filter cutoff of both voices over the whole keyboard, from a hardware fader box: **works on an Emax II**, but the change is heard only from the next note, and a running sequence or arpeggio stops when it arrives | reported ([Emax users' group, Oct 2003](https://synth-diy.org/yg-archives2/group/emax/thread/1567/)) |

### What the Emax II lacks

| ID | Item | Tag |
|---|---|---|
| L1 | No command sends or receives all of a preset's parameters at once, so an editor has to request and send each parameter on its own | reported ([Emax users' group, Oct 2000](https://synth-diy.org/yg-archives2/group/emax/thread/165/), by the group's FAQ keeper) |

### E-mu's command set for the first Emax

From E-mu's [Emax MIDI and RS-422 specs](https://synth-diy.org/yg-archives2/raw/emax/files/32_EmaxMIDI.pdf), restated.
Every message is `F0 18 02 cc … F7`. On the Emax II all of it is untried; X1 to X3 above show that `1A`, `1B` and `1E`
are still understood.

| ID | Command | Function | Tag |
|---|---|---|---|
| E1 | `00`–`08` | requests: voice parameter, preset parameter, machine status (current preset, tune, Supermode, overflow, clock source, free memory, the 16-character software version), sample info, crossfade, primary and secondary voice maps, one sample fast, ready | documented for the Emax |
| E2 | `30`–`38` | the replies to E1 | documented for the Emax |
| E3 | `10` | load a bank from disk | documented for the Emax |
| E4 | `11`–`14` | get a voice from another preset, edit an assignment, a voice map, a crossfade | documented for the Emax |
| E5 | `15`, `16`, `17` | create preset (overwrites one that exists), **erase preset**, copy preset | documented for the Emax |
| E6 | `18`, `19` | accept or replace a sample, sent fast: over RS-422 the link switches to 500 kbaud for the transfer | documented for the Emax |
| E7 | `1A`, `1B`, `1C` | change a voice parameter, a preset parameter, sample info (rate, loops, direction) | documented for the Emax |
| E8 | `1D` | **erase all**: presets, sequences, samples | documented for the Emax |
| E9 | `1E` | change the current preset, ignoring the MIDI channel settings | documented for the Emax |
| E10 | `1F`, `20` | shorten or lengthen a sample | documented for the Emax |
| E11 | `21` | sample-dump handshake time-out, 0–127 s (4 s by default) | documented for the Emax |
| E12 | `22` | change master tune, Supermode, overflow, clock source | documented for the Emax |

The unit checks no value ranges and answers a slow command with a Ready message (`38`) when done (documented for the Emax).

## How it was found

The panel file was read as text and its SysEx formulas listed with the control names around them; the commands were
then looked up in E-mu's Emax document. No firmware was read.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the Emax II answers the Emax requests `00`–`08`; the machine-status reply (E1) would report its software version |
| Q2 | Which Emax commands the Emax II changed or dropped, and what X4 really does on it |
| Q3 | Whether E-mu's Emax II SysEx document survives: it is not among the Emax users' group files, the [Emulator Archive's Emax pages](https://web.archive.org/web/2001/http://www.emulatorarchive.com/Manuals/ManualsEmax/manualsemax.html) (which hold the first Emax's document) or the [E-mu legacy mirror](http://francisfisher.me.uk/emulegacy/) |
| Q4 | Whether the RS-422 port still takes the fast 500 kbaud sample transfer; [EMXP](https://www.emxp.net/) moves Emax II samples over RS-422 and MIDI |
| Q5 | Whether any of the hidden diagnostics ([boot-and-firmware.md](https://wiki.jamtronix.com/emax-ii/boot-and-firmware/index.md#hidden-modes)) can be reached over MIDI |
