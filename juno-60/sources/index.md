# Roland Juno-60: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Roland, JUNO-60 owner's manual | printed April 1983, 38 pp. scan | [roland.com](https://cdn.roland.com/assets/media/pdf/JUNO-60_OM.pdf) | front panel drawing (PDF page 5), memory, tape, arpeggio, remote controls and DCB, specifications (read by OCR) |
| D2 | Roland, JUNO-60 Service Notes | 10 Apr 1983, 26 pp. | [Internet Archive](https://archive.org/details/roland_JUNO-60_SERVICE_NOTES) (another scan: [Internet Archive](https://archive.org/details/synthmanual-roland-juno-60-service-notes)) | chips and parts list, CPU changes, circuit description, tape interface, DCB format, test modes, RAM test |
| D3 | Roland, MD-8 owner's manual | — | [Internet Archive](https://archive.org/details/synthmanual-roland-md-8-owners-manual) | what the MIDI-DCB interface passes for the Juno-60 |
| D4 | Miditec, MK-60 Roland Juno-60 MIDI retrofit instructions | 1989 | [Internet Archive](https://archive.org/details/Miditec_MK-60_Roland_Juno-60_MIDI_Retrofit_1989) | the kit, and the panel CPU's position (IC14) |
| D5 | Tubbutec, Juno-66 installation manual | — | [tubbutec.de](https://tubbutec.de/files/Juno-66-Installation-Manual.pdf) | how the Juno-66 goes in |
| D6 | Kenton, Pro-DCB user manuals (Mk1, Mk2) | 2002, 2005 | [Mk1](https://kentonuk.com/wp-content/uploads/2020/10/ProDCBmk1-20020204-UserManual.pdf), [Mk2](https://kentonuk.com/wp-content/uploads/2020/10/ProDCBmk2-20050126-UserManual.pdf) | listed for the DCB; not read |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | µPD8049C-238, assigner (IC56) | 2,048 bytes | `9373f259aa20e4e1ef146d2c2bef1fd16aa7ef78f4cbd2bf82849416a4dafe34` (CRC32 `18fa7cc5`, SHA-1 `eebda5bbe6c3153a5549de1853e69da403811df3`) | a public firmware collection, labelled Juno-6; the same image [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/juno6.cpp)'s juno6 set names (`upd8049c-238.ic56`) |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | tesseract | OCR of the owner's manual scan |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME's juno6 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/juno6.cpp) | AJR's skeleton of the Juno-6 CPU board: an 8049 at 11 MHz, two 8253s, a CD4099 latch, an 8251; the `-238` image; not working, no sound |
| A2 | [Tubbutec Juno-66](https://tubbutec.de/juno-66/) ([user manual 1.29](https://tubbutec.de/files/Juno-66-User-Manual-1.29.pdf)) | a replacement CPU for the Juno-6 and Juno-60: MIDI, play modes, portamento, sequencer, extra LFOs and envelope, tunings; firmware updates over MIDI |
| A3 | [Kenton Pro-DCB Mk3](https://kentonuk.com/product/pro-dcb-mk3/) | a two-way MIDI-DCB interface for the Juno-60 and Jupiter-8 |
| A4 | [Miditec MK-60 instructions](https://archive.org/details/Miditec_MK-60_Roland_Juno-60_MIDI_Retrofit_1989) | a 1989 internal MIDI-DCB kit |
| A5 | [dblodorn/juno60](https://github.com/dblodorn/juno60) | a browser patch editor and librarian with an approximate emulator; not yet able to send to a unit |
| A6 | [pendragon-andyh/Juno60](https://github.com/pendragon-andyh/Juno60) | measurements of the Juno-60's DCO, envelope, filters and chorus |
| A7 | [jpcima/Hera](https://github.com/jpcima/Hera) | a Juno-60 emulation plug-in |
| A8 | [dzannotti/junox](https://github.com/dzannotti/junox) | a Juno-60 emulator |
| A9 | [gligli/juno-chorus-clone](https://github.com/gligli/juno-chorus-clone) | a clone of the chorus board |
| A10 | [Wikipedia: Roland Juno-60](https://en.wikipedia.org/wiki/Roland_Juno-60) and [Vintage Synth Explorer: Juno-60](https://www.vintagesynth.com/roland/juno-60) | overview, release |
