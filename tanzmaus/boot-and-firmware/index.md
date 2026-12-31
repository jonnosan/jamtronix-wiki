# MFB Tanzmaus: boot and firmware

## Firmware images

None is held here, and none was read by us. MFB posted its OS updates with its sample tool on mfberlin.de; that site
is gone, and by an owner's report the maker's file survives in a web-archive copy:
[`mfb tanzmaus update.rar`, archived 28 Apr 2019](https://web.archive.org/web/20190428161354/http://mfberlin.de/wp-content/sysex/mfb%20tanzmaus%20update.rar)
(reported: [Elektronauts, post 85](https://www.elektronauts.com/t/mfb-tanzmaus/13803/85)), from MFB's
[Tanzmaus page, archived](https://web.archive.org/web/20190825160258/http://mfberlin.de/en/device/mfb-tanzmaus_en/).
Its contents were not checked by us.

All rows: reported ([francoisromain/tanzmaus-specs](https://github.com/francoisromain/tanzmaus-specs/blob/main/reverse/firmware.md), which decoded the four files), unless a row says otherwise.

| ID | Build | Frames | Image bytes |
|---|---|---|---|
| V1 | 1.6 | 3,384 | 111,638 |
| V2 | 1.61 | 3,393 | 111,926 |
| V3 | 1.62 | 3,416 | 112,677 |
| V4 | 1.63; an owner's post calls the package's OS v1_6.3, the same build (inferred) | 3,418 | 112,743 |

That the factory OS of the first units was older than 1.6 follows from the sample tool's need for 1.6 (inferred).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the setup functions (MIDI and record switches, MIDI learn) are kept through power-off | documented |
| B2 | the version shows on Shift + Setup, step 16: one lit step of 1–6 for the whole number, one of 7–16 for the decimal (steps 1 and 7 mean 1.0) | documented |
| B3 | the OS image carries its own Cortex-M vector table at offset `0x1E0`, after 480 zero bytes, a place the CPU's table register can't point to directly, so it is very probably copied at start-up: stack top `0x2000A000` (the end of the STM32F303's 40 KB RAM), reset `0x08012FC5`; it has no flash-writing code, and a separate loader, not in the update file, writes updates | code (1.63: the table); inferred (the copy); reported ([francoisromain/tanzmaus-specs](https://github.com/francoisromain/tanzmaus-specs/blob/main/reverse/firmware.md): the loader) |

By B2, a unit on 1.6x shows steps 1 and 13; the second decimal cannot be shown (inferred).

### Power-on keys

| ID | Held at power-on | What happens | Tag |
|---|---|---|---|
| K1 | sequencer steps **1 and 16** | the OS update loader: it waits for the update `.syx` and restarts the unit by itself when done; the same for the Tanzbär Lite | documented (MFB's OS update manual, in [the update package](https://web.archive.org/web/20190428161354/http://mfberlin.de/wp-content/sysex/mfb%20tanzmaus%20update.rar)) |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | the update is a `.syx` sent to MIDI In after powering on with steps 1 and 16 held ([K1](#K1)): one session of `F0 00 21 0B 04 00 01` frames, the last one a header whose address is the frame count; MFB's manual says to wait some minutes, after which the unit restarts | documented (MFB's OS update manual); reported ([francoisromain/tanzmaus-specs](https://github.com/francoisromain/tanzmaus-specs/blob/main/reverse/firmware.md): the frames) |
| U2 | each data frame: a 14-bit address, 38 bytes of 7-bit packed image (unpacked low bit first, frame by frame), a 21-bit XOR-linear checksum over address and payload | reported |
| U3 | with the checksum solved, a new image could be framed the same way (the project says so); nobody is reported to have tried | reported; untried |

## Open questions

| ID | Question |
|---|---|
| Q1 | How the loader is left after a failed update |
| Q2 | Where the loader lives in the STM32's flash, and whether an update can overwrite it |
| Q3 | Which version units shipped with, and what each update changed |
| Q4 | Whether the STM32's own ROM loader (BOOT0) is reachable on the board, for a full read of the flash |
