# Roland TR-8: boot and firmware

## Firmware images

Roland distributes the system program as a single file, `TR8_UPD.BIN`, inside a zip (`tr8_sys_vNNN.zip`). The file
is a **raw 4 MiB flash image** (file offset = flash offset) followed by a 16-byte trailer. It carries four modules;
there is **no encryption and no signature** [code].

| ID | Flash offset | Module | Tag |
|---|---|---|---|
| F1 | `0x8000` | updater | code |
| F2 | `0x30000` | main application (runs at `0x60000000`) | code |
| F3 | `0x280000` | second-processor firmware (audio DSP; `BSSESC2`) | code |
| F4 | trailer (last 16 bytes) | `{0x30, 0x3DF, 0x1000, 0x400000}` = first block, last block, block size, image size | code |

Each module has a 0x40-byte header (name, load address, compressed size, a **32-bit byte-sum** of the compressed
payload, destination, decompressed size). The payload is **Okumura LZSS** (4096-byte ring, initial position
`0xFEE`). The byte-sums verify, and the LZSS round-trips, for all three compressed modules in v1.61 [code]. A
bootloader occupies the start of the flash below the updater.

## Boot sequence

- The bootloader selects which module to run: normally the application; if a specific power-on input is set it runs
  the **updater** instead. Roland's update procedure has you hold **step button [1]** at power-on, which is that
  input [reported].
- For a normal boot it first sends the second-processor module to the audio DSP over an internal link, then
  decompresses the application to `0x60000000` and jumps to it [reported; code].
- The bootloader checks **no checksum and no signature** before running the application [code].

### Power-on modes (service entries)

Once running, the application's panel task starts in one of several **boot modes** chosen by the buttons held at
power-on. The selector reads the 16 step buttons into a bitmap and matches a small table; modes numbered 4 and above
lock the knobs [code]. The table has three entries, and the step buttons must match one exactly [code]:

| ID | Hold at power-on | Mode | What it is | Tag |
|---|---|---|---|---|
| B1 | step **[14] + [16]** | 4 | the **factory test menu**, pages M-1 to M-9. M-1 shows the firmware version; **M-9 is a factory reset** | code; reported ([yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re), as the version check) |
| B2 | step **[2]** | 7 | **USB backup and restore** of kits and patterns, from v1.10 | documented; code |
| B3 | step **[15]** | 9 | a **version page**: pads 1–5 show the application, updater and boot loader versions and the build numbers | code |

If none of the three matches, the application also looks for PTN SELECT (setup), CLEAR (factory reset) and steps
[2] + [4] (all pads lit) [documented (the first two); code]. The updater is a separate entry, step [1], and belongs to the
bootloader. Every page these open is in [menu-map.md](https://wiki.jamtronix.com/tr-8/menu-map/index.md).

### Factory / test mode

The v1.61 image contains a factory **test mode** that Roland does not describe;
[yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re) uses its first page as the version check [code]:

- Holding **[14] + [16]** at power-on opens it (B1). Eight of its nine pages test the panel, memory, MIDI, USB and audio.
  **Page M-9 erases all patterns, kits and settings on one press of START/STOP, without asking**, and any of pads 9–16 in
  the menu jumps to it. See [menu-map.md](https://wiki.jamtronix.com/tr-8/menu-map/index.md).
- It has its own parameter database (source `hmi\parameter\hmi_prm_testmode.cpp`, strings `"HMI PrmDB Testmode"`,
  `"Testmode"`) with about 33 parameters, the first five labelled **"Debug Val 1"–"Debug Val 5"**.
- A stepped self-test (`driver\dev_test.cpp`, four tests, the first an erase-and-program test of one spare flash sector)
  runs only when the unit is started into the test menu or the version page, not on a normal power-on.
  `dsp_firm\dsp_efx\dsp_test0.cpp` is a DSP self-test; when it runs was not read.

## Firmware update

- The update is applied over **USB mass storage**: with the TR-8 held in update mode (step [1] at power-on) it
  mounts as a drive; you copy `TR8_UPD.BIN` to it and start the update from the panel [documented].
- The updater writes **only flash blocks `0x30`–`0x3DF`** (the application and second-processor modules), verifying each block
  by read-back and each module by its byte-sum. It **never rewrites the bootloader or the updater** [code].
- Recovery: because the updater is never overwritten, step [1] at power-on always reaches it, so the original file
  can be reflashed if a modified application fails to boot [code; reported]. The one unrecoverable case is a power
  cut during the flash write, which Roland warns against.

## Open questions

| ID | Question |
|---|---|
| Q1 | What the seven settings of the audio test page (M-8) play |
| Q2 | What the second-processor (`BSSESC2`) module is, in detail — the SYSTEM-1/8 ESC DSP is covered by [enorrmann/roland-plugout-reveng](https://github.com/enorrmann/roland-plugout-reveng) |
