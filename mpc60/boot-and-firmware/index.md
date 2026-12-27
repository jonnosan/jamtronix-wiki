# Akai MPC60: boot and firmware

## Firmware images

The main program is on four socketed 64 KB EPROMs, read by the 80186 at `0xC0000`–`0xFFFFF`, each pair interleaved even and odd
bytes (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc60.cpp)). The panel processor has its own
program: a mask ROM inside the µPD78C11 and an 8 KB 2764 EPROM (reported: MAME). No image was read for this page.

| ID | Version | Who | What is known | Tag |
|---|---|---|---|---|
| V1 | 1.0 | Akai | the first release, reviewed in April 1988; sample length 5.2 s, 32 samples | reported ([Music Technology, April 1988](https://www.muzines.co.uk/articles/akai-mpc60/1079)) |
| V2 | 1.12 | Akai | one of MAME's three sets | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc60.cpp)) |
| V3 | 2.12 | Akai | the version 3.10 replaces; MAME's default set | documented ([3.10 overview](https://www.rogerlinndesign.com/support/support-3-10-overview)); reported (MAME) |
| V4 | 2.14 | Akai | 2.12 with SCSI support; the only Akai version shipped with SCSI fitted | documented ([Roger Linn Design FAQ](https://www.rogerlinndesign.com/support/support-mpc-3-10-faqs)); reported (MAME) |
| V5 | 3.00 | Roger Linn Design | chip labels dated 3 Nov 1995 in the installation sheet | documented |
| V6 | 3.1 (3.10) | Roger Linn Design | MPC3000 features ported back; also runs in the ASQ10 sequencer; manual dated Jan 2002 | documented |
| V7 | 3.10e | Roger Linn Design | the last 3.10 build named in owners' reports | reported ([mpc60-dev-tools](https://github.com/gzproduction95-a11y/mpc60-dev-tools/blob/main/docs/research/systems.md)) |
| V8 | 3.15 ("Vimana"), betas up to B5 | third party | built on 3.10, sold on EPROMs; adds timing values and sample tools | reported ([polynominal.com](https://www.polynominal.com/akai-mpc60/), [mpc60-dev-tools](https://github.com/gzproduction95-a11y/mpc60-dev-tools)) |
| V9 | MPC60XL | third party ([12solo](https://mfbeatz.github.io/mpc60xl/)) | an OS mod for 3.15, loaded from floppy or a Gotek, the EPROMs left unchanged; a step grid, a filter and about 30 features | reported ([MPC60XL](https://mfbeatz.github.io/mpc60xl/)) |

SHA-256 of the combined 262,144-byte program images, as published by
[mpc60-dev-tools](https://github.com/gzproduction95-a11y/mpc60-dev-tools/blob/main/docs/research/systems.md) (reported; not
checked here): 2.14 `b283eaf6fd13892c15bd2d2081d9520c0a94d3333218ebaf431e9e593ce1a165`, 3.10e
`951f1d702daa235e74a44246ab7a015b3acc41b42a5e47ddc19eec1faefa9c9f`, 3.15 B5
`8995715f6297a7e42ddf8f0552d8c2c28d025776ce83a3aa885b1516e717bee9`. MAME lists CRC32 and SHA-1 for each chip of 1.12, 2.12 and 2.14.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | Reset at `0xFFFF0`. In 2.14 a small loader at `0xFE000` up runs first; in 3.10e reset leads to the application at `0xC0000` | reported ([mpc60-dev-tools](https://github.com/gzproduction95-a11y/mpc60-dev-tools/blob/main/docs/research/systems.md)) |
| B2 | **2.14 looks for `SYSTEM.SYS` on the floppy before the application starts**, loads it as an MZ executable (header checked, relocated) and runs it; with none, start-up goes on | reported ([mpc60-dev-tools, 2.14](https://github.com/gzproduction95-a11y/mpc60-dev-tools/blob/main/docs/research/stock-214.md)) |
| B3 | **3.10e searches the floppy for `*.SYS` during its own start-up** and runs it; starting from SCSI skips this | reported ([mpc60-dev-tools, 3.10e](https://github.com/gzproduction95-a11y/mpc60-dev-tools/blob/main/docs/research/stock-310e.md)) |
| B4 | Roger Linn Design's utility disks work through B3: the MIDI File Convert disk replaces the normal functions until the power is cycled without it; another utility rebuilds a damaged floppy directory; they take about 20 s to start | documented ([Roger Linn Design FAQ](https://www.rogerlinndesign.com/support/support-mpc-3-10-faqs), 3.1 manual) |
| B5 | Auto-load (3.1): from a floppy in the drive, the first APS file and its sounds, or up to 8 PGM files, then the first ALL file; with SCSI and no floppy, `STARTUP.APS` and `STARTUP.ALL` from partition A | documented |
| B6 | Auto-load (2.14): `SYSTEM.SET` and `SYSTEM.ALL` from the floppy | reported ([mpc60-dev-tools, 2.14](https://github.com/gzproduction95-a11y/mpc60-dev-tools/blob/main/docs/research/stock-214.md)) |
| B7 | The SCSI bus is scanned at power-on and a hard disk found is made active | documented |

**Power-on keys**: none documented or reported. No test or diagnostic mode is described in the owner's documents; a service
manual exists (see [hardware.md](https://wiki.jamtronix.com/mpc60/hardware/index.md#sources)) but was not read.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Replace the four program EPROMs; there is no loader for the resident program. Each new chip's label marks its socket; with the MPC-SCSI board fitted, it folds back to reach them | documented (installation instructions) |
| U2 | Check: the screen should show text at once on power-up; if not, power off and check the chips | documented |
| U3 | System parameters survive in battery-backed memory; OTHER, then Init PAR, puts them back to factory values | documented |
| U4 | Disk-loaded software (B2–B4) changes nothing permanent | documented; reported |

Hardware upgrades:

| ID | Upgrade | What it does | Tag |
|---|---|---|---|
| X1 | EXM003 memory board | sound memory 750 KB → 1.5 MB (13.1 → 26.2 s); later also sold by Mountain International | documented |
| X2 | Marion Systems MPC-SCSI | SCSI hard disk or Zip; needs 2.14 or 3.x | documented |
| X3 | Compact Flash reader kit (JD Wilson, SCSI Card Readers) | a CF card inside on the SCSI option, up to 780 MB; untested by Roger Linn Design | documented ([Roger Linn Design FAQ](https://www.rogerlinndesign.com/support/support-mpc-3-10-faqs)) |
| X4 | Floppy emulators (Gotek and similar) | used with MPC60XL; disk images 720 KB | reported ([MPC60XL](https://mfbeatz.github.io/mpc60xl/), [mpc60-dev-tools](https://github.com/gzproduction95-a11y/mpc60-dev-tools/blob/main/docs/compatibility.md)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether 1.x and 2.12 also run a `SYSTEM.SYS` at power-on (the 2.14 loader region is reported identical to 2.12's) |
| Q2 | What the service manual's tests are and how they are entered |
| Q3 | The full list of Akai versions between 1.0 and 2.12, and their dates |
