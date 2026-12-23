# Behringer BCR32: boot and firmware

## Firmware images

None read. The application is in the GD32F405's internal flash from `0x08010000`, behind a 64 KB boot loader
([hardware.md](https://wiki.jamtronix.com/bcr32/hardware/index.md), M1–M2) (documented). Official builds are installed with Behringer's **Control Tribe**
app, which also edits many of the unit's functions (D1 p.23) (documented). The version on a unit is shown in the
global settings ([menu-map.md](https://wiki.jamtronix.com/bcr32/menu-map/index.md), `settings`, MIDI CTRL β) (documented). Whether the maker publishes the
image as a file outside the app was not checked.

The maker's [MusicTribeOpenSource/0715-AAW](https://github.com/MusicTribeOpenSource/0715-AAW) builds a demo
application into an update file named `BCR32_FW_V<version>_<date>_<time>.bin` and installs it with its own update
tool for Windows (documented). The image transfer to the boot loader is not specified there: the tool does it
(documented).

## Boot sequence

| ID | At power-on | Result | Tag |
|---|---|---|---|
| B1 | nothing held | the boot loader checks the application's information block and starts it; the unit comes up in the mode chosen by DEVICE MODE (ZQR or CTRL) | documented (D1 p.17; D3) |
| B2 | no valid application in flash (for example after an interrupted update) | the boot loader stays running by itself | documented (D3) |
| B3 | encoders 17, 18, 25 and 26 held | the unit stays in the boot loader, so the official firmware can be installed again. The maker gives this as the recovery for a failed custom firmware installed from official firmware 1.0.5 or later; with an older official firmware it warns that a faulty image may leave the unit unusable | documented (D3) |
| B4 | anything else | no other combination is documented or reported | inferred |

The encoder numbers in B3 are the maker's repository's; the manual numbers the encoders 25–56. Counted 1–32 they
would be controls 41, 42, 49 and 50: the first two encoders of the third and fourth rows (inferred).

## Firmware update

| ID | Point | Tag |
|---|---|---|
| U1 | Official updates are installed over USB by the Control Tribe app | documented (D1 p.23) |
| U2 | An update replaces the application only. The boot loader is never written by it | documented (D3) |
| U3 | The boot loader itself can be updated, but only from application 1.0.5 or later | documented (D2) |
| U4 | Going back to a firmware older than 1.0.5 resets the device settings, whose page has a new format; the CV calibration is kept | documented (D2) |
| U5 | In application mode the unit is USB `1397:12CF` with two MIDI ports; in the boot loader it is `1397:12CE` with one | documented (D3) |
| U6 | The demo firmware answers three SysEx commands on either USB port, framed `F0 00 20 32 7F 64 cmd F7`: `74` mode query (reply `00` application, `01` boot loader), `00` version query, `77` start the boot loader (USB disconnects, then the boot loader enumerates). The demo also starts the boot loader when T1–T4 are held together | documented (D3, for the demo firmware) |
| U7 | The maker's update tool needs no key press when the unit runs the demo, and installs custom firmware onto a unit running official firmware 1.0.5 or later. So the official application very probably answers the same mode query and boot loader command; this is not documented for it | inferred |
| U8 | The internal flash can also be reached over SWD with the case open (the debug connector carries SWDIO and SWCLK); whether the official image has read-out protection set is unknown | documented (the connector, D3); inferred |
| U9 | A factory restore from the global settings takes more than a minute; from 1.0.5 on it writes two demo pieces into patterns 1 and 2 | documented (D1 p.17; D2) |

## Open questions

| ID | Question |
|---|---|
| Q1 | Does the official application answer `F0 00 20 32 7F 64 74 F7` and `… 77 F7` as the demo does (U7)? |
| Q2 | What protocol does the boot loader use to receive an image? (The maker documents only how to enter it.) |
| Q3 | Is the official image published as a file anywhere, and is it encrypted or signed? |
| Q4 | Which physical encoders are "17, 18, 25 and 26" in B3? |
| Q5 | Is the flash read-out protection set on shipped units? |
