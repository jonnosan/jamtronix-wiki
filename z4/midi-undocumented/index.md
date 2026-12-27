# Akai Z4 and Z8: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for this device describes. Nothing here was read in the firmware
or tried on a unit for this page.

## Summary

Little has been published beyond Akai's own SysEx specification. Two projects read **the screen over USB**:
[watzo/aksy](https://github.com/watzo/aksy) asks its USB layer for the panel state (pixels and control data) and draws a 248 × 60 LCD from
it, and [connectivezone/Aksys-Win11-Shim-S56-Z48-MPC4000](https://github.com/connectivezone/Aksys-Win11-Shim-S56-Z48-MPC4000) rebuilds the LCD stream
that Akai's ak.Sys reads. Whether Akai's specification covers that read was not checked, so it is listed here. With the documented key presses
([midi-documented.md](https://wiki.jamtronix.com/z4/midi-documented/index.md#front-panel-section-2c)) it makes a full remote front panel.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | USB device `09E8:005F` | the rear USB device port (USB 1.1) used by ak.Sys; Akai's Windows driver is `akZ48USB.sys` | reported ([pishsmiley/Z4xfer](https://github.com/pishsmiley/Z4xfer), [watzo/aksy](https://github.com/watzo/aksy), [connectivezone/Aksys-Win11-Shim-S56-Z48-MPC4000](https://github.com/connectivezone/Aksys-Win11-Shim-S56-Z48-MPC4000)) |
| U2 | panel state over USB | returns the screen's pixels (248 × 60, one bit a pixel) and control data | reported ([watzo/aksy](https://github.com/watzo/aksy)) |
| U3 | file transfers over USB | get and put files between memory, disks and the computer, outside the SysEx commands | reported ([watzo/aksy](https://github.com/watzo/aksy), [marcel-lev/mpc4000-tools](https://github.com/marcel-lev/mpc4000-tools) for the MPC4000) |
| U4 | `20 01` | "update the disk list" in the SysEx set. The same command on the S5000/S6000 restarts that sampler ([S5000 page](https://wiki.jamtronix.com/s5000/midi-undocumented/index.md#behaviour-of-documented-commands)); whether it does so here is not known | reported ([watzo/aksy](https://github.com/watzo/aksy)); inferred (the risk) |

## How it was found

By others, from USB traffic and Akai's documents: [watzo/aksy](https://github.com/watzo/aksy) (Walco van Loon, 2005–2007, a Python API and the
Aksui editor), [pishsmiley/Z4xfer](https://github.com/pishsmiley/Z4xfer) (written from aksy's description and, by its own account, tried only on a
simulator), and [marcel-lev/mpc4000-tools](https://github.com/marcel-lev/mpc4000-tools), which notes MPC4000-specific pacing needs. Nothing was
read in a firmware image or tried on a unit here.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the screen can be read over the MIDI sockets |
| Q2 | Whether `20 01` restarts a Z4 or Z8 as it does an S5000 |
| Q3 | Whether the sampler answers a Universal Identity Request |
| Q4 | Whether the front-panel lock-out survives a power cycle |
