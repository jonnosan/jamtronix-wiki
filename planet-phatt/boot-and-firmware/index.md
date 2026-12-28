# E-mu Planet Phatt and Carnaval: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Planet Phatt OS | two 27C2001 EPROMs, high and low bytes | 1.01 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp)) |
| V2 | Carnaval OS | two ST M27C2001 EPROMs | 1.00 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp)) |
| V3 | Sounds | an 8 MB sample ROM card | Planet Phatt sets `0D` and `0E`; Carnaval's not known | documented (Planet Phatt IDs); reported (size) |

E-mu published no images. No other versions were found. The version shows in the reply to `F0 18 0A dd 0A F7`
(documented).

## Boot sequence

Not read. On the [Orbit](https://wiki.jamtronix.com/orbit-9090/boot-and-firmware/index.md), whose OS was read, the boot probes RAM, checks the
settings' checksum (a mismatch resets settings and Songs), and loads the LCD's characters; the same is likely here
(inferred).

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | very probably both cursor buttons, held at power-on | on the Orbit: a hidden diagnostics menu, some of whose tests replace all user presets | some tests | inferred (from the [Orbit's code](https://wiki.jamtronix.com/orbit-9090/boot-and-firmware/index.md#B2)); not documented for the Planet Phatt |

The Planet Phatt manual documents no power-on keys.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | An update is an EPROM swap: no loader or update message is documented, and the Orbit's code has none | inferred |
| U2 | Back up first with Send MIDI Data (user presets, beats, master settings) | documented |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether any Planet Phatt or Carnaval versions besides 1.01 and 1.00 exist |
| Q2 | Whether the diagnostics key and checks match the Orbit's |
| Q3 | How far the Planet Phatt and Carnaval code differs from the Orbit's V2.00 |
