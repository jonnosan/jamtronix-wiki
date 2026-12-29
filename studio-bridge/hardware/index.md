# Studio Bridge: hardware

No teardown, board photo or service manual for any Model-series unit was found (searched 14 Dec 2026). What is
known comes from the manual, the USB descriptors and the firmware image (disassembled).

## I/O

All rows: documented (the owner's manual), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | ANALOG INPUTS 1–8, 9–16, 17–24 | in | 3 × DB-25 | analogue audio, mono balanced, each of 8 channels per connector | TASCAM (AES59-2012) pinout |
| IO2 | ANALOG OUTPUTS 1–8, 9–16, 17–24 | out | 3 × DB-25 | analogue audio, mono balanced, each of 8 channels per connector | same pinout |
| IO3 | PHONES/LOCAL MONITOR | out | 1/4" jack (6.3 mm) | headphones, stereo |  |
| IO4 | CLICK OUT | out | 1/4" TRS | metronome click, mono balanced | tip hot, ring cold |
| IO5 | FOOTSWITCH | in | 1/4" TRS | two momentary footswitches (tip FS1, ring FS2) |  |
| IO6 | MIDI IN | in | 5-pin DIN | MIDI | passed to the computer |
| IO7 | MIDI OUT | out | 5-pin DIN | MIDI: clock/SPP, timecode, computer's MIDI |  |
| IO8 | USB | in / out | USB-B | USB 2.0: audio 24 × 24, MIDI, card access | does not power the unit (mains only) |
| IO9 | SD card | — | SD card slot | recording storage (SD/SDHC/SDXC) |  |
| IO10 | AC IN | in | 3-pin mains inlet | mains, 100–240 V | inlet type not stated |

## Block diagrams

```mermaid
flowchart TB
  k1["digital"]:::dig
  k2["analogue"]:::ana
  k3["converter"]:::conv
  k4(["socket or control"]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

Solid arrows carry sound, dotted arrows control.

### Physical: chips and sockets

Analogue up to the A/D and after the D/A; everything between is digital. The paths are from the block diagram in the owner's manual (§17-3); the one box for the processor follows the firmware, and no board has been seen.

```mermaid
flowchart LR
  i(["ANALOG INPUTS 1-24"]):::ext --> pre["input buffers"]:::ana --> ad["A/D, TI"]:::conv --> cpu["Blackfin"]:::dig --> da["D/A"]:::conv --> out["output drivers"]:::ana --> o(["ANALOG OUTPUTS 1-24"]):::ext
  cpu <--> usb(["USB: audio 24 x 24, MIDI"]):::ext
  cpu <--> sd(["SD card"]):::ext
  cpu --> mda["monitor and click D/A"]:::conv --> ph(["PHONES, CLICK OUT"]):::ext
  ctl(["keys, dial, footswitch"]):::ext -.-> cpu
  cpu <-.-> midi(["MIDI IN, OUT"]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the Blackfin, stock firmware

Per channel, as the manual's block diagram has it. That one chip does all of it is inferred.

```mermaid
flowchart LR
  ad["from A/D"]:::conv --> ph["phase, gain boost"]:::dig --> sel["input and monitor selection"]:::dig --> pad["output pad"]:::dig --> da["D/A"]:::conv
  usb["USB playback"]:::dig --> sel
  ph --> rec["24-track SD recorder"]:::dig --> sel
  ph --> usbr["USB record"]:::dig
  sel --> mon["monitor mix"]:::dig --> hp["phones D/A"]:::conv
  clk["metronome click"]:::dig --> mon
  clk --> co(["CLICK OUT"]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

None known.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| BB1 | Sound source | a metronome click; otherwise it records and plays back | digital | documented |
| BB2 | Input processing | phase invert and up to +12 dB of digital gain boost on each analogue input | digital | documented |
| BB3 | Recorder | 24 tracks of mono WAV on SD | digital | documented |
| BB4 | Monitoring | all inputs, record-selected or solo tracks, mono or stereo pairs, to the phones | digital | documented |
| BB5 | Output pad | down to -24 dB on each output | digital | documented |
| BB6 | Faders, EQ, dynamics, effects | none: it has no channel mixer | — | code; documented |
| BB7 | Conversion | 24-bit at 44.1 or 48 kHz; the A/D maker is Texas Instruments, the D/A is not identified | converter | documented; code |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | CPU | an **Analog Devices Blackfin** (BF5xx/BF60x-class): the de-substituted image is a Blackfin LDR boot stream that disassembles cleanly as Blackfin (function prologues, the Blackfin memory map), and the test mode names a `TI ADC` separately. The exact part is not pinned | code |
| H2 | Recorder | 24 tracks, 44.1 / 48 kHz × 16 / 24-bit, one mono BWF per track on SD/SDHC/SDXC | documented |
| H3 | Analogue I/O | 24 in, 24 out on DB-25 (TASCAM pinout), +4 dBu nominal, +24 dBu max; inputs ≥ 10 kΩ, outputs 200 Ω | documented |
| H4 | USB device | **TEAC `0644:8081`**; USB 2.0 High-Speed; UAC 2.0 audio (24 × 24), USB MIDI (16 jacks = 4 cables), mass storage (card mode), plus the vendor control channel | documented; measured 14 Dec 2026 |
| H5 | Linux | not in the kernel's per-device quirk table, only TEAC's vendor-wide entry | measured 14 Dec 2026 |
| H6 | MIDI | 5-pin DIN IN and OUT | documented |
| H7 | Other | click out (TRS), footswitch (TRS: two momentary inputs), headphones | documented |
| H8 | Family | the firmware identifies as `M24R_A`, a Model 24 recorder variant: about half the image's 16-byte blocks occur unchanged in the Model 24 V1.70 image, and the Model 24's documented service combos match the firmware's | code; documented |

## Chips

| ID | Part | Role | Tag |
|---|---|---|---|
| C1 | Blackfin (BF5xx/BF60x-class) | main CPU | code |
| C2 | Texas Instruments ADC | audio A/D (named `TI ADC` on the test-mode screen) | code; measured 15 Dec 2026 |
| C3 | SDRAM | 1 Gbit (the test mode reads the part type from a tag at 0x07FFFFF0, e.g. `1G ES`) | code |
| C4 | EEPROM | settings store (the test mode has an EEPROM read/write test) | code |

## Memory map

From the firmware image's LDR load addresses and the disassembly [code]. Full table in
[boot-and-firmware.md](https://wiki.jamtronix.com/studio-bridge/boot-and-firmware/index.md#memory-map-from-the-ldr-block-targets):

All rows: code (the LDR load addresses).

| ID | Region | Address |
|---|---|---|
| D1 | L1 instruction SRAM (RTOS, drivers) | 0xFFA00000 |
| D2 | L1 data SRAM | 0xFF800000 |
| D3 | SDRAM application | 0x00001000–0x001D88BC |
| D4 | LCD font/glyph data | 0x0666C004, 0x066A9580 |
| D5 | L2 SRAM data | 0xC808xxxx |
| D6 | SDRAM part-type tag | 0x07FFFFF0 |

## Sources

| ID | Source | Used for |
|---|---|---|
| Z1 | TASCAM, Studio Bridge Owner's Manual, §17 Specifications | H2–H7 |
| Z2 | The unit's own USB descriptors | H4 |
| Z3 | The V1.01 image (de-substituted and disassembled) and the Model 24 V1.70 image | H1, H8, the memory map |

Details in [sources.md](https://wiki.jamtronix.com/studio-bridge/sources/index.md).
