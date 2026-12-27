# MOTU 828es: boot and firmware

## Firmware images

| ID | Item | Value | Tag |
|---|---|---|---|
| B1 | Where it lives | a 32 MB Spansion S25FL256S SPI NOR flash, split Boot / Linux / RootFs / User_Data | code (U-Boot `mtdparts`) |
| B2 | Image read | the MOTU AVB 1.3.4+157 update for 828ES/8PreES, 15,139,200 bytes ([sources.md](https://wiki.jamtronix.com/motu-828es/sources/index.md)) | code |
| B3 | Shared image | one update serves the 828ES, 8PreES and UltraLite AVB (ES); all three model strings are in the root filesystem | code |

## Boot sequence

| ID | Step | Detail | Tag |
|---|---|---|---|
| S1 | U-Boot | copies the kernel and the root filesystem from SPI NOR to RAM and runs `bootm 0xc0007fc0`; kernel load/entry `0xC0008000` | code (U-Boot env) |
| S2 | kernel | Linux 2.6.32 (DaVinci build), console `ttyS0,115200n8`, boot args `root=/dev/ram0 rw initrd=0xC1180000,16M`, `mem=32M` (NFS path) or `mem=55M` (SPI path) | code |
| S3 | root filesystem | a 16 MB ext2 RAM disk, gzip'd in the image | code |
| S4 | CPLD program | at boot, Linux programs the Altera MAX CPLD over soft-JTAG with `ssjt` (`/opt/ssjt -aPROGRAM`, `Avb828ES.jbc` / `Avb8PreES.jbc`) | code |
| S5 | control daemon | `/opt/motu/MOTUAVBController --logfile=syslog` is started and kept up by a shell watchdog | code |

## Firmware update

| ID | Item | Value | Tag |
|---|---|---|---|
| U1 | Normal method | through MOTU Pro Audio Control / the Discovery app; the current firmware is delivered that way | documented |
| U2 | Container | a small header/signature block then zero padding (not decoded; the padding's entropy is ~0, so not encryption), then the U-Boot `uImage` (`Linux-2.6.32-rc8`, ARM, load/entry `0xC0008000`) wrapping a zImage, then the gzip'd ext2 root filesystem | code |
| U3 | Network recovery/update | the U-Boot environment has a TFTP path: `dhcp && tftp 0xC0700000 avb_828es/update_script.img && source ...`, plus NFS-root boot args — a bring-up/recovery surface | code |
| U4 | Signing | not decoded; the leading block was not identified as a signature, and nothing proves or disproves a check | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | What the leading header/signature block is, and whether anything verifies the image |
| Q2 | The on-flash User_Data format, and where the unit's settings live |
| Q3 | The CPLD density (from the `.jbc`), the DDR part and size, and the OMAP-L138 speed grade |
