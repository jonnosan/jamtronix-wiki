# Squarp Pyramid: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| Z1 | Pyramid midi implementation chart | V4.0 (file dated 19 February 2021) | [squarp.net, PDF](https://squarp.net/static/PYRAMiDi-7094a08cfe1165baf6db2b8207409fbe.pdf) | the message tables and PYRAMiDi |
| Z2 | Pyramid online manual | read 17 December 2026 | [squarp.net](https://squarp.net/legacy/pyramid/manual/) | settings, project files, power-on keys |
| Z3 | Pyramid User Guide | for PyraOS 3.2, 1 April 2019 | [squarp.net, PDF](https://squarp.net/static/PYRAMID_SEQUENCER_USER_GUIDE_V32-8e0c0723b78c416b783363d27969b793.pdf) | ports, limits, settings |
| Z4 | PyraOS firmware page | read 17 December 2026 | [squarp.net](https://squarp.net/legacy/pyramid/firmware/) | versions, dates, the update steps |

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | PyraOS 4.03, 10 October 2023 | 567,504 bytes | `d81eb2e7be582c41dd7ede38075c4cb47e3dcc6e9ad085bba9c0273255266472` | the copy on the examined unit's own card. Squarp offers [4.03](https://squarp.net/pyraOS/403/PyraOs.bin) at the same size; that copy wasn't hashed |

## Tools

Ghidra with its built-in Arm Cortex support, loaded at `0x08010000`, and a short script that puts the text of each string
back into the decompiled code (Ghidra's raw loader doesn't link them).

## Prior art

No other write-up of the `core.pyr` format or of PyraOS's internals turned up (searched 30 November and 17 December 2026). Related
projects:

| ID | Project | What it covers |
|---|---|---|
| A1 | [damian0815/reaper-pyramid-reclock](https://github.com/damian0815/reaper-pyramid-reclock) | adds Song Position to the Pyramid's clock for a DAW; reports that the Pyramid doesn't send it |
| A2 | [vt100-music/pyramid_backup](https://github.com/vt100-music/pyramid_backup) | backs up the card's projects to a git repository |
| A3 | [shwanton/squarp-pyramid-template](https://github.com/shwanton/squarp-pyramid-template) | a template project |
| A4 | [oO/Pyramid-cc-definitions](https://github.com/oO/Pyramid-cc-definitions), [bboc/squarp-pyramid-instruments](https://github.com/bboc/squarp-pyramid-instruments), [pierluigi/pyramid-definition-files](https://github.com/pierluigi/pyramid-definition-files), [davedre/pyramid-defs](https://github.com/davedre/pyramid-defs), [fralalonde/squarp_pyramid](https://github.com/fralalonde/squarp_pyramid), [juliancheal/squarp_pyramid](https://github.com/juliancheal/squarp_pyramid) | instrument definition files (note and CC names) |
| A5 | [altstrument: Pyramid](https://altstrument.org/devices/squarp-pyramid/) | the device page: the STM32F4, stock PyraOS 4.03, and that the SD updater checks no signature; no firmware entries |
