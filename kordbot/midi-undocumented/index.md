# ISLA KordBot: undocumented MIDI

Read from the KordBot+ firmware of 5 Oct 2026 ([sources.md](https://wiki.jamtronix.com/kordbot/sources/index.md)) and tried on one unit.

## Summary

- **One hidden SysEx message exists, and it is one to avoid: `F0 7D 42 4F F7` on USB resets the unit into the chip's firmware-update mode.** The screen goes dark until the
  power is cycled (code; measured 25 Dec 2026).
- **Screen read** and **button press** over MIDI: absent from the maker's firmware (code). There is a **script runner on the SD card** instead, which presses keys, turns
  knobs and saves pictures of the screen (measured 25 Dec 2026; [below](#the-script-runner)).
- **Test modes**: only the documented Hardware Test and Pad Test in Setup; no MIDI message reaches them (code).
- With our own firmware addition, [disk0rd](https://jtx-disk0rd.jamtronix.com), a unit does answer SysEx: screen, keys, knobs and files on its card.

## Messages

| ID | Message | Port | What it does | Tag |
|---|---|---|---|---|
| M1 | `F0 7D 42 4F F7` | USB only | Stops everything and jumps into the STM32's ROM boot loader: the unit comes back as a USB DFU device (VID `0x0483`, PID `0xDF11`), the same mode as the pinhole button. Nothing is saved first, nothing is erased. `7D` is the ID for non-commercial use, `42 4F` reads "BO" | code; measured 25 Dec 2026 |
| M2 | any other SysEx on USB | USB | Not answered. The receiver collects at most five bytes of a message and compares them with M1; nothing else is looked for, an identity request included | code |

M1 is recognised as the first five bytes of a SysEx, in the USB receive interrupt at `0x0802C6D0`; the jump is at `0x08008BEC`. It isn't looked for on DIN (code).
`dfu-util`'s "leave" request restarts the unit into the same mode again: it takes a power cycle to get out (measured 25 Dec 2026).

## The script runner

Not MIDI, but the unit's nearest thing to a remote panel. The names suggest it was made to take the pictures for the manual (inferred).

| ID | Point | Tag |
|---|---|---|
| R1 | An empty file `/shots/autorun` on the SD card makes the unit run the text file `/shots/tour.txt` once, when a card is mounted: at the start, or when one is put in later | code; measured 25 Dec 2026 |
| R2 | One command a line; `#` starts a comment | code |
| R3 | `tap KEY`, `down KEY`, `up KEY`: a key. `enc N STEPS`: knob 1 to 8, signed steps. `click N`: press a knob. `wait MS` | code; measured 25 Dec 2026 |
| R4 | `shot NAME`: the screen as a 320 × 240 picture, `/shots/NAME.bmp` | measured 25 Dec 2026 |
| R5 | `usb`: hands the card to the computer as a USB drive | code |
| R6 | Keys: `K1` to `K24` (piano), `MOD1` to `MOD32`, `M1` to `M12`, `F1` to `F4`, `SHIFT`, `ALT`, `OK` (Tick), `X`, `LEFT`, `RIGHT` | code |
| R7 | `LEFT` is the key that goes forward and `RIGHT` the one that goes back, the reverse of their names | measured 25 Dec 2026 |

An example that opens the sequencer, steps to the next track and saves a picture:

```
wait 2000
tap F2
wait 500
tap LEFT
wait 500
shot track2
```

## How it was found

The published update file is a plain image, so it was read off line. A search for the byte `F0` in the USB receive code led to M1; the script runner's command words are in
the file as text. Both were then tried on a unit.

## Practical notes

- Keep M1 off any USB line a KordBot shares: a SysEx librarian that replays unknown files could send it by accident (inferred).
- A unit in update mode looks dead: dark screen, no MIDI port. Unplug it and plug it in again (measured 25 Dec 2026).

## Open questions

| ID | Question |
|---|---|
| Q2 | Does a received Start, Continue or Song Position Pointer do anything? |
| Q3 | What do Hardware Test and Pad Test show? |
| Q4 | Does the BLE side carry anything beyond MIDI? |
