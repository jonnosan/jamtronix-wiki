# Roland TR-8: hardware

The full memory map of the v1.61 application is covered by [yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re); this file is a
summary, since this folder's focus is the MIDI surface.

## I/O

All rows: documented (TR-8 Owner's Manual, D2), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MIX OUT L/MONO | out | 1/4" jack | mono (balance not stated) | use alone for mono |
| IO2 | MIX OUT R | out | 1/4" jack | mono (balance not stated) | |
| IO3 | ASSIGNABLE OUT A | out | 1/4" jack | mono (balance not stated) | instruments routed here leave MIX OUT |
| IO4 | ASSIGNABLE OUT B | out | 1/4" jack | mono (balance not stated) | as IO3 |
| IO5 | EXTERNAL IN L | in | 1/4" jack | mono (balance not stated) | stereo pair with R by default |
| IO6 | EXTERNAL IN R | in | 1/4" jack | mono (balance not stated) | |
| IO7 | PHONES | out | jack (size not stated) | stereo (the MIX OUT L/R mix) | |
| IO8 | USB | in, out | USB Type-B | USB audio and MIDI | does not power the unit (the documents list other power sources only); needs Roland's driver |
| IO9 | MIDI IN | in | 5-pin DIN | MIDI | |
| IO10 | MIDI OUT | out | 5-pin DIN | MIDI | can pass MIDI IN through (setting) |
| IO11 | DC IN | in | DC barrel (5.7 V) | power | centre negative; Roland PSD adaptor only (PSD-240: 5.7 V, 2 A, from the labels on a unit); the unit draws 1,000 mA |

## Block diagrams

```mermaid
flowchart TB
  k1["digital"]:::dig
  k2["analogue"]:::ana
  k3["converter"]:::conv
  k4([socket or control]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

Solid arrows carry sound, dotted arrows control.

### Physical: chips and sockets

All sound is made and mixed digitally; only the input and output circuits around the converters are analogue. No schematic was used, so the converters and everything analogue are inferred.

```mermaid
flowchart LR
  panel(["panel"]):::ext -.-> main["main processor, ESC2"]:::dig
  midi(["MIDI IN, USB"]):::ext -.-> dsp
  mem["SDRAM, SPI flash"]:::dig -.-> main
  main <-.->|"mailbox"| dsp["second processor, ESC2: audio DSP"]:::dig
  dsp -.-> mout(["MIDI OUT"]):::ext
  ext(["External In"]):::ext --> ai["input stage"]:::ana --> adc["ADC"]:::conv --> dsp
  dsp --> dac["DACs"]:::conv --> ao["output stages"]:::ana
  ao --> mo(["Mix Out, Phones"]):::ext
  ao --> aso(["Assignable Outs"]):::ext
  dsp <-->|"audio"| usb(["USB"]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the main processor, stock firmware

It makes no sound; it runs the panel and sequencer and tells the DSP what to do.

```mermaid
flowchart LR
  subgraph MAIN["ESC2, main application"]
    direction LR
    ui["pads and knobs"]:::dig -.-> par["kit and effect settings"]:::dig
    ui -.-> seq["sequencer, scatter control"]:::dig
    clk["tempo, MIDI clock"]:::dig -.-> seq
  end
  seq -.-> dsp["audio DSP"]:::dig
  par -.-> dsp
  class MAIN box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the audio DSP, stock firmware

The signal flow below follows the owner's manual's controls. The DSP program has not been read at this level, so the order of the stages is inferred.

```mermaid
flowchart LR
  subgraph DSP["ESC2, audio engine"]
    direction LR
    v["11 instruments, ACB circuit models: tune, decay"]:::dig --> cp["compressor on bass and snare"]:::dig --> lv["instrument level"]:::dig
    lv --> fx["reverb and delay sends"]:::dig --> sum["mix"]:::dig
    lv --> sum
    ex["external input"]:::dig --> sc["side chain, scatter"]:::dig --> sum
    lv --> as["assignable outs, no reverb or delay"]:::dig
  end
  sum --> d["DACs"]:::conv
  as --> d
  class DSP box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

The patcher of [tr8-re](https://github.com/yo1frenchtoast/tr8-re) modifies Roland's 1.61: motion recording, per-instrument length, bar chain; [tr8-samples](https://github.com/andrdobr666/tr8-samples) plays the owner's WAV files as tones (reported; both listed on [altstrument](https://altstrument.org/devices/roland-tr-8/) and the [awesome list](https://github.com/Lapin/awesome-music-gear-firmware#tr-8)).

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| BL1 | Sound source | modelled circuits (ACB) of the TR-808 and 909, more with the 7X7 expansion | digital, second ESC2 | reported; documented (owner's manual) |
| BL2 | Envelope, pitch, tone | per-instrument TUNE and DECAY, extra controls on bass and snare | digital, DSP | documented |
| BL3 | Filter, LFO | none offered as a panel control of its own | digital, DSP | documented |
| BL4 | Compressor | bass drum and snare only | digital, DSP | documented |
| BL5 | Effects | reverb, delay, side chain for the external input | digital, DSP | documented; order inferred |
| BL6 | Scatter | reorders and regates the loop; also applies to the external input | digital | documented |
| BL7 | Conversion and output stages | converter and op-amp parts not identified | converter, analogue | inferred |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Main processor | Roland **ESC2** custom chip, an ARMv7-M / Cortex-M3 class core; the main application runs from SDRAM at `0x60000000` | reported; code (run address) |
| H2 | Second processor | a second **ESC2** running the audio DSP and the USB and MIDI I/O (its firmware module carries `BSSESC2` strings; [W2](#W2)) | reported; code (module name) |
| H3 | SDRAM | `IS42S16160D` (32 MB), the main application's working memory | reported |
| H4 | Program flash | `MX25L3206E` SPI NOR, 4 MB — holds the four firmware modules and the user kits/patterns | reported |
| H5 | Sound engine | Roland ACB (Analog Circuit Behavior) modelling of the 808/909 (and 606/707/727 with the 7X7 expansion), run on the second ESC2 | reported |
| H6 | I/O | MIX OUT L/R, two assignable outs, external in, phones; USB (audio + MIDI); 5-pin DIN MIDI IN/OUT | documented |

## How the two processors split the work

From each module's own debug source-path strings [code]:

| ID | Processor | Does | Tag |
|---|---|---|---|
| W1 | Main application | panel / UI (`hmi\…`), sequencer, control | code |
| W2 | Second processor (`BSSESC2`) | **USB device, the MIDI RX/TX drivers, and the audio DSP engine** (`cmni\cmni_usb_dev_drv.cpp`, `midi\midi_drv.cpp`, `midi\task_midi_rx.cpp`, `driver\esc2_dsp_drv.cpp`) | code |

So MIDI (DIN and USB) arrives on the **second** processor, which frames it and relays most of it to the main
application; it handles the model-`3C` DSP SysEx itself (see [midi-undocumented.md](https://wiki.jamtronix.com/tr-8/midi-undocumented/index.md)). The two
processors share a small mailbox region at `0x01000000`.

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | Roland ESC2 (×2) | main application CPU and audio-DSP CPU | main app at `0x60000000` | reported; code |
| C2 | IS42S16160D | SDRAM | — | reported |
| C3 | MX25L3206E | 4 MB SPI NOR flash (firmware + user data) | flash image mapped from `0x03000000` | reported |

## Memory map

The application's scatter layout (code at `0x60000000`, fast code copied to internal RAM, the RTOS pool in SDRAM) is
mapped in detail by [yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re). The addresses used in this folder are from the v1.61 image:

| ID | Address | Contents | Tag |
|---|---|---|---|
| M1 | `0x60000000` | run base of both the main application and the second-processor firmware (each in its own SDRAM) | code |
| M2 | `0x60007FE6` / `0x60007F62` | main-app SysEx dispatcher / the `00 20 7F` handler | code |
| M3 | `0x600556A0` | Roland model id `00 00 7D` and the parameter-table terminator | code |
| M4 | `0x6007E02C` | the (stubbed) DT1/RQ1 parameter table | code |
| M5 | `0x0100923A` | the handler for main-app messages to a `70 xx xx xx` address; copied from the application image to on-chip RAM at start | code |
| M6 | `0x40100000` | second processor: the audio-DSP memory aperture the model-`3C` read channel dumps from | code; inferred (that it is the DSP's own RAM) |

### Second-processor DSP memory, via the model-`3C` channel

The model-`3C` SysEx channel maps its message addresses (a word-index remap, then a region classifier) into the
audio DSP's own memory, and rejects anything outside these regions [code]:

| ID | Region (word address) | Contents | Tag |
|---|---|---|---|
| G1 | `0x4E000` / `0x6E000` | the two DSP cores' **program** areas | code |
| G2 | `0x50000` / `0x70000` | the two DSP cores' **coefficient / delay** areas | code |

A write stages an image of this memory (an `0x8198`-byte buffer) and commits it to the DSP through a mode byte at a
command address; a read returns it live from `0x40100000`. The channel reaches **only** this DSP memory — not the
kit / pattern / sequencer state, which lives in the main application and the USB backup files.

## Sources

Chip identities are from a [reported 2015 teardown](https://synth-diy.org/pipermail/synth-diy/2015-June/149151.html); the run addresses, the handler addresses and the DSP region map
are read from the v1.61 image. See [sources.md](https://wiki.jamtronix.com/tr-8/sources/index.md). No schematic or service manual was used.
