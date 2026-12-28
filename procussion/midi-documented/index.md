# E-mu Procussion: documented MIDI implementation

What E-mu documents, restated in our own words. Nothing was tried on a unit.

## Sources

The MIDI Specifications chapter and the Master menu pages of E-mu's
[Procussion operation manual](https://manualshive.com/en/manual/emu/procussion/2405024). Details in
[sources.md](https://wiki.jamtronix.com/procussion/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Header | `F0 18 06 dd cc … F7`: E-mu (`18`), product `06`, the device ID `dd`, the command | documented |
| N2 | Device ID | set with the MIDI mode in the Master menu; two units swapping data must have the same ID | documented |
| N3 | 14-bit words | two bytes, bits 0–6 then bits 7–13; signed two's complement, sign-extended to bit 13, for every value whatever its range | documented |
| N4 | Kit checksum | the sum of the parameter bytes after the kit number, modulo 128 | documented |
| N5 | Pacing | when sending a bank of kits, about 100 ms between kits | documented |
| N6 | Parameter number | bits 13–12 give the type: `00` kit (P in bits 0–6), `01` zone (zone 0–23 in bits 7–11), `10` stack or layer (stack 0–7 in bits 9–11, layer 0–3 in bits 7–8), `11` master (channel 0–15 in bits 7–10) | documented |

## Messages

### SysEx

| ID | Command | Message | Function | Tag |
|---|---|---|---|---|
| X1 | `00` | `F0 18 06 dd 00 ll mm F7` | kit data request; kit numbers 1024, 1025 and up ask for a whole bank (0–63, 64–127, …) | documented |
| X2 | `01` | `F0 18 06 dd 01 ll mm … cs F7` | kit data; sent in reply, and **received it replaces that kit** | documented |
| X3 | `02` | `F0 18 06 dd 02 pl pm F7` | parameter value request, for the current kit | documented |
| X4 | `03` | `F0 18 06 dd 03 pl pm vl vm F7` | parameter value: sets one parameter of the current kit, or answers `02` | documented |
| X5 | `04` / `05` | `… 04 zz F7` / `… 05 zz … F7` | user zone map request / data (map 1 or 2) | documented |
| X6 | `06` / `07` | `… 06 F7` / `… 07 … F7` | program map request / data (128 words) | documented |
| X7 | `08` / `09` | `… 08 F7` / `… 09 … F7` | master settings request / data | documented |
| X8 | `0A` | `F0 18 06 dd 0A F7` | configuration request | documented |
| X9 | `0B` | `F0 18 06 dd 0B vv r1 r2 r3 kl km sl sm s1 l1 m1 s2 l2 m2 F7` | configuration, sent only: version, a three-character revision, number of kits and stacks, each sound set's ID and instrument count | documented |
| X10 | `0C` | `F0 18 06 dd 0C ll F7` | list request: 0 kits, 1 stacks, 2 instruments | documented |
| X11 | `0D` | `F0 18 06 dd 0D ll … F7` | list data: 12 ASCII bytes and a zero per name | documented |

### Channel messages

| ID | Message | Function | Tag |
|---|---|---|---|
| M1 | Note on, off (`9n`, `8n`) | play zones; release velocity ignored. With Remote Edit on, notes 0–5 work the panel instead ([menu-map.md](menu-map.md#Remote navigation)) | documented |
| M2 | Program change | selects a kit through the program/kit map | documented |
| M3 | Channel pressure, pitch wheel | received as modulation sources | documented |
| M4 | CC 0–31 | real-time controllers, assignable in the Master menu | documented |
| M5 | CC 64–79 | footswitches, on at 64 and up | documented |
| M6 | CC 7, 10 | volume; pan (0 hard left, 127 hard right), per channel | documented |
| M7 | CC 121, 123 | reset controllers, all notes off; ignored in Omni | documented |
| M8 | CC 125, 126, 127 | Omni, Mono, Poly: each turns every note and controller off | documented |

### Parameters (for `02`, `03` and the kit layout)

| ID | Type | Parameter numbers | Tag |
|---|---|---|---|
| P1 | kit (T=0) | 0–11 name; 12–17 two modulation routings (source 0–9, destination 0–57, amount ±127); 18, 19 footswitch destinations; 20 trigger tempo 0–240; 21 velocity curve 0–9 | documented |
| P2 | zone (T=1) | 0 stack; 1, 2 low and high key; 3, 4 coarse ±48, fine; 5 volume; 6 pan −8 to +7; 7 output 0–15; 8 assignment mode 0–13; 9 nontranspose; 10–13 enables for the two patches and two footswitches | documented |
| P3 | stack (T=2) | 0–9 name; 10–21 four more modulation routings; 22, 23 footswitch destinations; 24–27 LFO amount, shape, rate, destination; 28–33 switch mode, group, source, three switch points | documented |
| P4 | layer (T=2, P 64 up) | 64 instrument; 65, 66 coarse, fine; 67 volume; 68 pan; 69 reverse; 70 delay; 71 start offset; 72 on the alternate envelope (on/off, then its times) | documented |
| P5 | master (T=3) | global and per-channel settings; the master parameter list was not read here | documented |

When kits or master settings move as a block, each parameter takes the one or two bytes its "size" gives; single
parameter messages always use two (documented).

## Where the unit differs from the documents

Nothing was tried on a unit.
