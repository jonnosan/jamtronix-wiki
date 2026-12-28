# E-mu Planet Phatt and Carnaval: undocumented MIDI

## Summary

Planet Phatt 1.01 and Carnaval 1.00 were read. The Planet Phatt manual leaves out commands both builds answer, as the
[Orbit 9090](https://wiki.jamtronix.com/orbit-9090/index.md)'s OS 2.00 does: E-mu's remote front panel from the screenless Proteus SoundEngine, and a
master volume command. The SoundEngine's bank, option and voice-allocation commands are not received. Nothing was sent
to a unit.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | `F0 18 0A dd 17 F7` | front panel request: returns `F0 18 0A dd 18`, the 32 display characters (top left to bottom right), the cursor position (above `1F` when it is at rest) and an LED byte (Master, Edit, and Enter off, on or flashing), as on the [Orbit](https://wiki.jamtronix.com/orbit-9090/midi-undocumented/index.md) | code; untried |
| X2 | `F0 18 0A dd 19 0s F7` | front panel switch: s presses Master (0), Edit (1), Enter (2), Cursor (4), or steps the wheel (3 down, 5 up) | code; untried |
| X3 | `F0 18 0A dd 14 vv F7`, `… 16 F7` | master volume set and request | code; untried |
| X4 | the same commands under product `04` | the receiver takes product `0A` or `04` | code |
| X5 | `1A`–`20` | the SoundEngine module's bank select, option and voice-allocation commands: not received | code |

The panel commands are documented by E-mu for the Proteus SoundEngine Music Module (restated on
[hermannseib.com](https://www.hermannseib.com/english/soundeng.htm); E-mu's text is also on [dosdays.co.uk](https://dosdays.co.uk/media/e-mu/Proteus%20technical.txt),
whose certificate had expired on 28 Dec 2026), not for these modules.

## How it was found

From the two builds' SysEx receivers, a 52-entry command table in each, against the Planet Phatt manual's list and the
SoundEngine document; nothing was sent to a unit.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether X1–X3 behave on a unit as the code says |
| Q2 | The Carnaval's sound-set IDs in the configuration reply (its module type is `04`, code) |
| Q3 | Whether the Beats screen can be reached remotely (on the Orbit it cannot) |
