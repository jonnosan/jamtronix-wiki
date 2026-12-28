# AVE-100: sources

## Documents

| ID | Title | Version and date | Where from | Used for |
|---|---|---|---|---|
| D1 | AVE-100 user manual (English) | V1.0.0 | [Audota downloads](https://en.audota.com/downloads) | panel, connections, specifications |
| D2 | AVE-100 quick guide (Chinese/English) | V1.0.0 | [Audota downloads](https://en.audota.com/downloads) | panel |
| D3 | Firmware V1.2.0 notes (Chinese) | 29 May 2026 | inside the Windows updater package | what V1.2.0 changed |
| D4 | [AVE-100 product page](https://en.audota.com/products/ave-100) | | Audota | features; no MIDI or app mentioned |

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | Updater V1.2.0 for macOS (zip) | 11,305,493 B | `3375c389280201f7692ce32cf62b20c74dfaf97af4f934e49af1c50ee253ad93` | [Audota downloads](https://en.audota.com/downloads) |
| B2 | `AVE_100.mr` V1.2.0, from B1's application bundle | 467,072 B | `bb66c171519dc0026136fc1630ef0ce9bf934d41085769de4e67d899dad03687` | B1 |
| B3 | The application image (B2 from 0x280) | 466,432 B | `eb998e2f8c145a9a014ca6ff711acc58c143bb29781d734e5d3f67e0f2290f5a` | B2 |

Images are never in this repo.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | [Ghidra](https://github.com/NationalSecurityAgency/ghidra) 12.2 | the application image and the macOS updater |
| T2 | [Unicorn](https://github.com/unicorn-engine/unicorn) 2.1 | running the stock vocal chain on recorded audio (Cortex-M7 model) |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [maarthome/mooer-ge100pro](https://github.com/maarthome/mooer-ge100pro) | the HID control protocol of Mooer's GE100 Pro, a guitar pedal on the same kind of platform; the AVE-100 has no such interface |
| A2 | [dtnprt/OpenGE150](https://github.com/dtnprt/OpenGE150) | the update protocol of Mooer's GE150 and a WebHID flasher for it |
| A3 | [jonnosan/ave100-midiplusplus](https://github.com/jonnosan/ave100-midiplusplus) | our custom firmware for the AVE-100: source, installer and panel |
| A4 | [altstrument: AVE-100](https://altstrument.org/devices/audota-ave-100) | the directory's AVE-100 page; it lists [jonnosan/ave100-midiplusplus](https://github.com/jonnosan/ave100-midiplusplus) |
| A5 | [k3ksi/audota4linux](https://github.com/k3ksi/audota4linux) | runs Audota's editor for the AME-200 Pro, a guitar pedal by the same maker, on Linux, with command-line tools that read, back up and write that pedal's presets over USB; not the AVE-100 |
