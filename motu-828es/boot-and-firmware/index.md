# MOTU 828es: boot and firmware

## Firmware images

| ID | Item | Value | Tag |
|---|---|---|---|
| B1 | Where it lives | a 32 MB Spansion S25FL256S SPI NOR flash, split Boot / Linux / RootFs / User_Data | code (U-Boot `mtdparts`) |
| B2 | Image read | the MOTU AVB 1.3.4+157 update for 828ES/8PreES, 15,139,200 bytes ([sources.md](https://wiki.jamtronix.com/motu-828es/sources/index.md)) | code |
| B3 | Shared image | one update serves the 828ES, 8PreES and UltraLite AVB (ES); all three model strings are in the root filesystem | code |

## Interesting strings

From the MOTU AVB 1.3.4+157 update ([B1](https://wiki.jamtronix.com/motu-828es/sources/index.md#B1)); curated, not every string. Addresses are file offsets in the
`.update` file. Only the header, the U-Boot environment and the kernel's decompressor are plain text in the file; the
kernel proper and the root filesystem are compressed, and their strings are not listed here.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x100 | version | 828ES,8PreES,V:1.3.4+157 | the models and version the update is for, in the header block, padded with commas ([U2](#U2)) |
| W2 | 0x184 | loader | kernel_offset=bf0000, fpga_array_offset=5c0000, splash_offset=5a0000, rootfs_offset=dd0000 | U-Boot variables: where each part sits in the flash ([B1](#B1)) |
| W3 | 0x2B8 | loader | init_lcd=sf probe 1:0 && sf read 0xc0700000 ${splash_offset} 0xA400 && sslcd d 1 && sslcd i … | U-Boot reads a splash image from the flash and shows it on the display before Linux starts, with a command of MOTU's own, `sslcd` (inferred, from its name and use) |
| W4 | 0x366 | loader | spi_flash_args=setenv bootargs mem=55M console=ttyS0,115200n8 root=/dev/ram0 … mtdparts=s25fl256s:5963776(Boot),8519680(Linux),8388608(RootFs),-(User_Data) | the normal boot's kernel arguments and the flash partitions ([S1](#S1), [S2](#S2), [B1](#B1)) |
| W5 | 0x4A5 | debug | nfs_args=setenv bootargs console=ttyS0,115200n8 noinitrd rw root=/dev/nfs nfsroot=${serverip}:${rootpath} … | a development boot with the root filesystem over the network ([S2](#S2), [U3](#U3)) |
| W6 | 0x626 | updater | fwup=ssmac i && dhcp && tftp 0xc0700000 avb_828es/update_script.img && source 0xc0700000 | the U-Boot network update path ([U3](#U3)); how it is triggered was not determined |
| W7 | 0x6401A0 | version | Linux-2.6.32-rc8 | the kernel `uImage`'s name ([U2](#U2)) |
| W8 | 0x643382 | loader | Uncompressing Linux... done, booting the kernel. | the kernel decompressor's messages, on the serial console ([H9](https://wiki.jamtronix.com/motu-828es/hardware/index.md#H9)) |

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
