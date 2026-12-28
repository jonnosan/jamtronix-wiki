# Kurzweil 1000 series: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | PRO PGM (OS) | two 27C512, U21 and U32, high and low bytes | V2.2 on a GX; the "version 5" OS later | reported ([yuyoi/Kurzweil-1000-Rosetta](https://github.com/yuyoi/Kurzweil-1000-Rosetta/blob/main/docs/FINDINGS.md), [Sound On Sound](https://www.soundonsound.com/reviews/kurzweil-10001200-series)) |
| V2 | SETUP | two 27C512, U22 and U33; one set for each model and ROM fit | V2.5 on a GX | reported |
| V3 | Wave ROMs | up to twelve 512 KB parts | one set for each sound block (PXA, PXB, HXA, SXA and the base sets) | reported ([K1000.net](https://www.k1000.net/upgrades/upgradeprocess1/)) |

Kurzweil published no images. The OS chips and the SETUP chips must be the same version family and must suit the wave
ROMs fitted (reported: [K1000.net](https://www.k1000.net/upgrades/upgradeprocess1/)). Each SETUP chip ends with a
16-bit sum of its other bytes; the OS's own check was not found (reported:
[yuyoi/Kurzweil-1000-Rosetta](https://github.com/yuyoi/Kurzweil-1000-Rosetta/blob/main/docs/FINDINGS.md)).

## Boot sequence

From the GX's code ([yuyoi/Kurzweil-1000-Rosetta](https://github.com/yuyoi/Kurzweil-1000-Rosetta/blob/main/docs/FINDINGS.md)), reported, untried:

| ID | Step | Tag |
|---|---|---|
| B1 | reads the buttons at `0x700001` (`0xFF` with none held) | reported |
| B2 | `0xCF`, bits 4 and 5 low (both PROGRAM buttons): jumps to the Test Supervisor at `0x10B0A` | reported |
| B3 | `0x3F`, bits 6 and 7 low (VALUE YES and NO): clears user RAM, a hard reset | reported |
| B4 | checks the OS and SETUP version fields against each other; on a mismatch shows SVMM and stops | reported |
| B5 | walks the SETUP's blocks and indexes its objects by type and ID | reported |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | both PROGRAM buttons | Test Supervisor | some tests write RAM; not stated | reported (code; owners give Program and Parameter held: [K1000.net](https://www.k1000.net/upgrades/upgradeprocess1/)) |
| K2 | VALUE YES + NO | hard reset | yes: user programs and settings | reported (code, and [K1000.net](https://www.k1000.net/upgrades/upgradeprocess1/)) |

## Firmware update

| ID | Route | Tag |
|---|---|---|
| U1 | replace the four OS and SETUP EPROMs (27C512, 120 ns or faster), with matching wave ROMs in U50–U61; on motherboard 33037001 JP03 and JP04 change so U22 and U33 can take the 64 KB SETUP parts (the original PX has 32 KB ones) | reported ([K1000.net](https://www.k1000.net/upgrades/upgradeprocess1/)) |
| U2 | a new SETUP pair with appended objects adds programs without touching the OS ([K1000 Studio](https://github.com/yuyoi/Kurzweil-1000-Rosetta)); keep the old chips to go back | reported; untried on a unit by its authors at the time of writing |
| U3 | the original K1000 keyboard takes upgrades only with a daughterboard, no longer made | reported ([Sound On Sound](https://www.soundonsound.com/reviews/kurzweil-10001200-series)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | The OS versions between 2.2 and 5, and what each changed |
| Q2 | How the OS checks its own EPROMs |
| Q3 | Whether the PX, SX and HX read the same keys at boot as the GX |
