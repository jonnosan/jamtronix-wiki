# Roland JP-8080: undocumented MIDI

## Summary

One: the **operating-system updater** in the boot code takes a new OS in Roland's ordinary DT1 framing, `F0 41 dev 00 06 12`, the same as parameter data (code, from a read of JP-8000 1.05, with JP-8080 1.04 cross-checked; [sources.md](https://wiki.jamtronix.com/jp-8080/sources/index.md#firmware-builds-read)). Nothing else beyond Roland's implementation was found: no message reads the display or presses a key. One fact from [Gearmulator](https://github.com/dsp56300/gearmulator/blob/main/source/ronaldo/je8086/jeLib/je8086.cpp) ties the documented map to memory: the rack firmware keeps its system parameters in SRAM in the same order as the system dump.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | system area (`00 00 00 00`) | held at SRAM `217010` in system-dump order; the remote keyboard channel (offset `18`) at `217028` | reported ([Gearmulator](https://github.com/dsp56300/gearmulator/blob/main/source/ronaldo/je8086/jeLib/je8086.cpp)) |
| X2 | a rack patch dump | arrives in two DT1 messages, the second at address offset `01 72` | reported ([Gearmulator](https://github.com/dsp56300/gearmulator/blob/main/source/ronaldo/je8086/jeLib/je8086.cpp)) |
| X3 | OS update: `F0 41 dev 00 06 12 …` | the updater's receiver matches this header, stores the payload from `0x210000`, keeps a running byte checksum and refuses `0x80000` bytes or more (the JP-8000's limit; the JP-8080's not checked); its screens warn that user data is erased. The stream's address and length layout and the checksum algorithm were not worked out | code |
| X4 | display read or key press | none: the LCD data port is write-only, there is no display-dump message, and no SysEx reaches the key scan | code |

## How it was found

A read of the JP-8000 1.05 image's code, cross-checked against JP-8080 1.04: the boot code's receiver, the parameter receiver and sender, and the running-mode parser were followed from the reset vector. X1 and X2 are from Gearmulator's JE-8086 source, which models the JP-8080's MIDI inputs around the firmware. No unit was tried.

## Practical notes

Do not send DT1 traffic that is not a known parameter or dump: the OS update shares its framing (X3), and its screens say it erases user data (inferred advice). The boot procedure and update are in [boot-and-firmware.md](https://wiki.jamtronix.com/jp-8080/boot-and-firmware/index.md#firmware-update).

## Open questions

| ID | Question |
|---|---|
| Q1 | The update stream's address and length layout and checksum, how the updater is entered, and whether the JP-8080 build has the same updater |
| Q2 | Which panel buttons open the factory test (known only as key-matrix positions: [K1](https://wiki.jamtronix.com/jp-8080/boot-and-firmware/index.md#K1), [K2](https://wiki.jamtronix.com/jp-8080/boot-and-firmware/index.md#K2)) |
| Q3 | Whether the Identity Reply's software revision bytes change with the OS version |
