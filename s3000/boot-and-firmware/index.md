# Akai S3000 family: boot and firmware

## Firmware images

The OS is in two EPROMs, even and odd bytes, 256 KB in all (reported: [MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)). No image was read for these
pages, and no copy issued by Akai was found online.

| ID | Model | Version | Seen in | Tag |
|---|---|---|---|---|
| V1 | CD3000 | before 1.3; 1.3 was to add sequential naming, SysEx control of every parameter, and a finish key while recording | [Sound On Sound, Sep 1993](https://www.muzines.co.uk/articles/akai-cd3000/10709) | reported ([Sound On Sound](https://www.muzines.co.uk/articles/akai-cd3000/10709)) |
| V2 | S3000 | 1.50 | [MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp) | reported |
| V3 | CD3000i | 1.60 | [MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp) | reported |
| V4 | S3000, CD3000i | 2.0 | [MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp); Akai's version 2.0 manual update for the CD3000 and S3000 | reported; documented (its title) |
| V5 | S2800, S3200 | not stated | — | — |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | At reset the OS ROM is in the top 256 KB of the CPU's first megabyte; the OS can later switch RAM in at the same place | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| B2 | The OS sizes the wave memory by writing a number to the memory board's identity port and checking the answer against a table; in 2.0 this routine handles up to 16 MB | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| B3 | Whether an OS on floppy or hard disk can replace the ROM's at start-up, as on the S1000, is not known; the RAM that can replace the ROM window (B1) would allow it | inferred |
| B4 | No key held at power-on was found in what was read | — |

### Hidden modes

| ID | Keys | What happens | Tag |
|---|---|---|---|
| K1 | after booting, MARK/# and NAME together (every LED lights), then +/< | wave memory test, on the S3000 and CD3000i | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| K2 | the same on the S2800 and S3200 | not described anywhere read; the same keys open the S1100's documented hardware test ([S1000 family](https://wiki.jamtronix.com/s1000/boot-and-firmware/index.md#hidden-modes)) | inferred |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Replace the two OS EPROMs; nothing else is known to write the OS | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp), for the chip layout); inferred |
| U2 | Hardware upgrades: EXM-3002 and EXM-3008 memory, IB-301S SCSI, IB-302D AES/EBU, IB-303T SMPTE, HD-108 hard disk, SMO-P301 magneto-optical drive | reported ([Music Technology](https://www.muzines.co.uk/articles/akai-3000-series-samplers/2420)) |
| U3 | No third-party OS is known for these models | — |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the OS can be loaded from disk |
| Q2 | The S2800 and S3200 OS versions, and whether the S3200 runs the same build |
| Q3 | What changed in 2.0 |
| Q4 | Whether a full hardware test, as on the S1100, sits behind K1 |
