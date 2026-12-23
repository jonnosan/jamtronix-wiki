# Fostex MR-8mkII / MR-8HD: boot and firmware

## Firmware images

| ID | Fact | Tag |
|---|---|---|
| G1 | v1.05 ships as one Motorola S-record file, `MR8MV105.MOT` (build `07/11/01 V1.05`, 1 Nov 2007), loading at `0x60000000`. **One image serves both the MR-8mkII and the MR-8HD** (both product names are in it; update glob `MR8M*.MOT`, card label `MR8MK2_CARD`). Sizes and hashes in [sources.md](https://wiki.jamtronix.com/mr-8mk2/sources/index.md) | code |

## Lineage

The MR-8mkII/HD firmware is **the original MR-8's firmware ported to ARM and extended, not a rewrite.** The original
MR-8 (red) runs on a Hitachi SuperH; this runs on ARM — so the binary is necessarily recompiled — but the *source*
is clearly shared:

- **470 distinct strings (≥ 6 chars) are byte-identical** between the two images, including UI text with identical
  padding and spacing (`  -- Version Up --`, `    Can't Undo!    `, ` Midi Sync Out =     `, `BOUNCE 1-4~`,
  `Bar Offset`). Independent codebases do not produce byte-identical padded literals.
- The **MMC SysEx builder is the same construction byte-for-byte** (see [undocumented MIDI](https://wiki.jamtronix.com/mr-8mk2/midi-undocumented/index.md)).
- The feature set, menu structure and product behaviour match.

What is **added** on top: the ARM platform itself; the ATA hard disk (HD); USB Host mode; the tagged project-file
format (see [file-formats.md](https://wiki.jamtronix.com/mr-8mk2/file-formats/index.md)); the expanded service/test suite below; and the `DEBUGMODE` enable.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | Boots execute-in-place from flash at `0x60000000`. The first instructions write `0xaa55` to `0x80940000` (a watchdog/unlock kick, inferred), then set up the ARM CP15 MMU and caches from a page table at physical `0x60004000` (a flat identity map; see [hardware.md](https://wiki.jamtronix.com/mr-8mk2/hardware/index.md)) and run the application | code |
| B2 | **`DEBUGMODE` — a config-file debug enable.** A boot routine reads a `DEBUGMODE` key through the image's config/CSV token reader and sets a debug flag when its value is ≥ 1. So a setting on the card switches on a debug mode. What the flag gates is not yet traced | code |
| B3 | **Service / test suite.** The image carries `Fader Test`, `LED Test`, `Display Test`, `Key sw test`, `Bus Check`, a `Service Mode` / `Service(1/1)` UI, and a CSV card-access test (`a:\acc_test.csv`). This is far richer than the original MR-8, which had only a red/green-LED + key-matrix test. The power-on entry is not yet found (its strings sit in disassembled code with no resolved caller — likely a key-combo check or RAM dispatch) | code |

## Firmware update

| ID | Fact | Tag |
|---|---|---|
| U1 | Updates install from the card: the unit looks for a file matching `MR8M*.MOT` and writes flash. Recovery behaviour not determined | code |

## Related models

The original **MR-8** (red) is a different platform — Hitachi SuperH — and is documented separately
([mr-8/](https://wiki.jamtronix.com/mr-8/index.md)). This page's firmware is that one's code ported to ARM (see Lineage above).

## Open questions

| ID | Question |
|---|---|
| Q1 | The service-mode power-on entry, and what `DEBUGMODE` enables (needs a Thumb-aware re-analysis) |
| Q2 | The exact ARM SoC and the flash/DRAM/disk chips (board photos) |
| Q3 | Update recovery |
