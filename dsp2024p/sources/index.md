# Behringer DSP2024P: sources

## Documents

| ID | Title | Version / date | Where from | Used for |
|---|---|---|---|---|
| D1 | Virtualizer 3D FX2000 User Manual | Music Group era | Behringer's PDF, hosted by a retailer at [junocdn](https://imagescdn.juno.co.uk/manual/493489-01U.pdf) | the **sibling's** SETUP/MIDI structure, used where the DSP2024P's own manual was not in hand (tagged `documented` with that caveat) |
| D2 | Sound On Sound review of the Virtualizer Pro | December 2002 | [Sound On Sound](https://www.soundonsound.com/reviews/behringer-virtualizer-pro) | the release year (README I7) |
| D3 | Virtualizer Pro DSP2024P Technical Specifications | version 1.1, January 2005 | [Internet Archive](https://archive.org/details/manualsbase-id-119173) | the front-panel image (panel.json) |

The DSP2024P's own user manual was not obtained for this read.

## Firmware builds read

The program EPROM is not published by any maker; it was dumped from the chip by [Edward d-tech](https://www.dtech.lv). Images are never in
this repo.

| ID | Build | Size (bytes) | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | DSP2024P program EPROM, **version 1.01**, as read (Holtek HT27C010) | 131,072 | `17360e7f504b166e0514e442238d5c339f11bb3688197bb75fd6d43b0b49aaf5` | dumped by [Edward d-tech](https://www.dtech.lv), in [DBWBP's synth EPROM dumps](https://dbwbp.com/index.php/9-misc/37-synth-eprom-dumps) |
| B2 | the same image, D3/D4 un-crossed (the one read here) | 131,072 | `d298d3153820e1953ae6b2b42bab5076bada7cd9814622adabce4071f4e43191` | B1 with data bits 3 and 4 swapped back; splits into two 64 KB 8051 banks (`fc766f03…` and `619241915e…`) |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | A short Python filter | swapping data bits 3 and 4 back (the board's scramble) |
| T2 | Ghidra 12.2 with its built-in 8051 processor | disassembling and decompiling the 128 KB image |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| P1 | none found | no public reverse-engineering of the DSP2024P firmware or its SysEx was located; the [DBWBP synth EPROM dumps](https://dbwbp.com/index.php/9-misc/37-synth-eprom-dumps) archive is the only public source of the image, and confirmed the shared data-line scramble with the [DSP1000P](https://wiki.jamtronix.com/dsp1000p/index.md) read here |
| P2 | [Edward d-tech](https://www.dtech.lv) | the public image, its chip list and label |
