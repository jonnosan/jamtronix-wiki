# E-mu Planet Phatt and Carnaval: undocumented MIDI

## Summary

No firmware was read. The Planet Phatt manual leaves out the commands the [Orbit 9090](https://wiki.jamtronix.com/orbit-9090/index.md)'s OS 2.00 was
found to answer: E-mu's remote front panel from the screenless Proteus SoundEngine, and a master volume command. The
Orbit, Planet Phatt and Carnaval share the hardware and the product ID `0A`, so these are the first things to try.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | `F0 18 0A dd 17 F7` | front panel request: on the Orbit, returns the 32 LCD characters, the cursor position and the LEDs | inferred (from the [Orbit's code and unit](https://wiki.jamtronix.com/orbit-9090/midi-undocumented/index.md)); untried here |
| X2 | `F0 18 0A dd 19 0s F7` | front panel switch: on the Orbit, s presses Master (0), Edit (1), Enter (2), Cursor (4), or steps the wheel (3 down, 5 up) | inferred; untried |
| X3 | `F0 18 0A dd 14 vv F7`, `… 16 F7` | master volume set and request, on the Orbit | inferred; untried |
| X4 | the same commands under product `04` | the Orbit takes Proteus IDs too | inferred |

The panel commands are documented by E-mu for the Proteus SoundEngine Music Module (restated on
[hermannseib.com](https://www.hermannseib.com/english/soundeng.htm); E-mu's text is also on [dosdays.co.uk](https://dosdays.co.uk/media/e-mu/Proteus%20technical.txt),
whose certificate had expired on 28 Dec 2026), not for these modules.

## How it was found

By comparing the Planet Phatt manual's SysEx list with the Orbit 9090 folder's code-read findings; nothing was read or
sent for the Planet Phatt or Carnaval.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether X1–X3 work on Planet Phatt 1.01 and Carnaval 1.00 |
| Q2 | The Carnaval's module type in the version reply, and its sound-set IDs |
| Q3 | Whether the Beats screen can be reached remotely (on the Orbit it cannot) |
