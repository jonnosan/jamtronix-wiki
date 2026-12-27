# Roland S-770, S-750 and S-760: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for this device describes.

## Summary

**None found.** No OS image was read and no unit tried. No public source reports a SysEx message outside Roland's map,
and no remote-panel message (key press or screen read) is known. [JefroB/s760-Emulator](https://github.com/JefroB/s760-Emulator)
emulates the S-760 running Roland's OS 2.24, so its MIDI handling can be watched there, but the project publishes no
findings about undocumented messages (reported).

## Messages

None found.

## How it was found

Not studied. Where to look first:

| ID | What | Why | Tag |
|---|---|---|---|
| L1 | the SysEx parser in the OS image Roland publishes | the OS is loaded from disk, so its MIDI handling is in the downloadable image, not the boot EPROM | inferred |
| L2 | addresses between and beyond the documented blocks | the S-760 added two blocks and a command address (`02 00 00 00`) to the S-770's map; others may exist unlisted | inferred |
| L3 | the S-760 running under [JefroB/s760-Emulator](https://github.com/JefroB/s760-Emulator)'s MAME build | lets messages be tried without a unit | reported |

## Open questions

| ID | Question |
|---|---|
| Q1 | Does the S-770/750 accept the S-760's sample-load request? |
| Q2 | Is there any message that presses a key, moves the pointer or reads the screen? |
| Q3 | What does the "Hacker Menu" ([boot-and-firmware.md](https://wiki.jamtronix.com/s-700/boot-and-firmware/index.md)) do over MIDI, if anything? |
