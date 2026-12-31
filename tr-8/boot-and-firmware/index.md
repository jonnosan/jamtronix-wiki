# Roland TR-8: boot and firmware

## Firmware images

Roland distributes the system program as a single file, `TR8_UPD.BIN`, inside a zip (`tr8_sys_vNNN.zip`). The file
is a **raw 4 MiB flash image** (file offset = flash offset) followed by a 16-byte trailer. It carries four modules;
there is **no encryption and no signature** [code].

| ID | Flash offset | Module | Tag |
|---|---|---|---|
| F1 | `0x8000` | updater | code |
| F2 | `0x30000` | main application (runs at `0x60000000`) | code |
| F3 | `0x280000` | second-processor firmware (audio DSP, USB and MIDI I/O; `BSSESC2`) | code |
| F4 | trailer (last 16 bytes) | `{0x30, 0x3DF, 0x1000, 0x400000}` = first block, last block, block size, image size | code |

Each module has a 0x40-byte header (name, load address, compressed size, a **32-bit byte-sum** of the compressed
payload, destination, decompressed size). The payload is **Okumura LZSS** (4096-byte ring, initial position
`0xFEE`). The byte-sums verify, and the LZSS round-trips, for all three compressed modules in v1.61 [code]. A
bootloader occupies the start of the flash below the updater.

## Interesting strings

From v1.61 ([B1](https://wiki.jamtronix.com/tr-8/sources/index.md#B1)); curated, not every string. Addresses are run addresses in the decompressed main
application ([B2](https://wiki.jamtronix.com/tr-8/sources/index.md#B2)), unless a row says it is the second processor's module ([B3](https://wiki.jamtronix.com/tr-8/sources/index.md#B3));
both run at `0x60000000` ([J3](#J3)). The display has four 7-segment digits, so its words are short, zero-terminated
strings padded to four characters.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x6005EF10 | version | TR-8:Appli, TR-8:Updater, ESC9 | 16-character module names, the application's and the updater's, then a chip name; very likely what the version page reads its entries by ([B3](#B3); inferred) |
| W2 | 0x6001E758 | version | BSSESC2:Appli, BSSESC2:Updater, ESC9 | the same names in the second processor's module ([F3](#F3)) |
| W3 | 0x6007D644 | version | TR-8VER2 | a tag beside the flash user-data area's bounds check; a format marker for the stored data (inferred) |
| W4 | 0x60034D28 | status | Roland, Storage, No.1 | the USB mass-storage identity, for USB backup and restore (inferred; [B2](#B2)) |
| W5 | 0x6007D408 | test mode | ERR1, ERR2, SCAT, OK, NG, SW1, SW2, SW3, SCAL, M-%d, 16PD, AUDO | the test pages' display words ([B1](#B1); [menu-map S37, S39, S42](https://wiki.jamtronix.com/tr-8/menu-map/index.md#S37)) |
| W6 | 0x6007D4B0 | test mode | o_, oo_, ooo_, Midi, USb, NG %d, End, ----, rSt | the memory/MIDI/USB self-test's progress marks and results, and the factory-reset page ([menu-map S36, S43](https://wiki.jamtronix.com/tr-8/menu-map/index.md#S36)) |
| W7 | 0x6001D0F0 | debug | Debug Val 1 … Debug Val 5 | the first five parameters of the test mode's own parameter database, `"HMI PrmDB Testmode"` at 0x6007D850 ([B1](#B1)) |
| W8 | 0x6007D6F8 | parameters | SEFB, CCDC, HCDC, RCDC, BDDC, … CCTU, HCTU, … ACLV, SELV, GRLV, EXLV | 4-character parameter codes: instrument (BD, SD, CC, HC…) plus DC decay, TU tune, LV level (inferred from the names) |
| W9 | 0x6000212C | debug | `driver\dev_test.cpp`, `hmi\parameter\hmi_prm_testmode.cpp`, `dsp_firm\dsp_efx\dsp_test0.cpp` | source paths left by the debug build's asserts, naming the test code ([J6](#J6)) |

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

## Ghidra quick start

For your own session on your own copy of v1.61 ([B1](https://wiki.jamtronix.com/tr-8/sources/index.md#firmware-builds-read)). The two processors' modules
are separate Ghidra programs, each with its labels file: [ghidra-labels-main.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/tr-8/ghidra-labels-main.csv) (7 entries
for the main application: the SysEx dispatcher, its checks and flags, the `70` write handler) and
[ghidra-labels-second.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/tr-8/ghidra-labels-second.csv) (1 entry for the second processor: the DSP task that owns the
model-`3C` channel), loaded by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).
[yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re) has a fuller map of the application and a Ghidra
pipeline of its own.

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | `TR8_UPD.BIN` v1.61, 4,194,320 bytes, hash in [sources.md](https://wiki.jamtronix.com/tr-8/sources/index.md#firmware-builds-read): a raw flash image with a 16-byte trailer ([F4](#F4)). Take the module at flash offset `0x30000` (main application) and the one at `0x280000` (second processor, `BSSESC2`): each has a 0x40-byte header giving its compressed size, byte-sum and decompressed size, then an Okumura LZSS payload (4096-byte ring, start position `0xFEE`). Check the byte-sum, then decompress; the main application comes out at 1,247,712 bytes ([B2](https://wiki.jamtronix.com/tr-8/sources/index.md#B2)) and the second processor's at 1,074,732 ([B3](https://wiki.jamtronix.com/tr-8/sources/index.md#B3)), hashes in [sources.md](https://wiki.jamtronix.com/tr-8/sources/index.md#firmware-builds-read) | code |
| J2 | Language | Ghidra's built-in `ARM:LE:32:Cortex` (Thumb-2; the ESC2 is a Cortex-M3 class core), raw binary loader, for both programs | code |
| J3 | Memory blocks | each decompressed module at `0x60000000`, in its own program. For the main application add uninitialised blocks for the mailbox and on-chip fast-code region from `0x01000000` (the `70` write handler at `0x0100923A` is copied there from the image at start) and, for the one label there, the flash as mapped from `0x03000000` (4 MB). For the second processor, the DSP memory aperture at `0x40100000` ([M6](https://wiki.jamtronix.com/tr-8/hardware/index.md#M6)) | code; the flash mapping reported |
| J4 | Entry points | the bootloader decompresses the application to `0x60000000` and jumps there ([the boot sequence](#boot-sequence)); start the second processor's module at its base too | reported; code |
| J5 | Where to start | main application: the SysEx dispatcher `0x60007FE6`, which tries the `00 20 7F` handler `0x60007F62`, the identity handler and the Roland DT1/RQ1 handler, whose checksum check is `0x60007EB0` and parameter table `0x6007E02C`; the sync-active flag `0x6007E060`. Second processor: the DSP task's handler object `0x60103CCC`, which owns the model-`3C` read and write channel ([midi-undocumented.md](https://wiki.jamtronix.com/tr-8/midi-undocumented/index.md)) | code |
| J6 | Traps | both modules run at the same address, `0x60000000`, each in its own processor's SDRAM: keep them in separate programs; calls into `0x01000000` (the shared mailbox and the fast code copied to on-chip RAM) have no bytes in either module unless you map their source; MIDI arrives on the second processor, which relays all but the model-`3C` SysEx to the main application; these are debug C++ builds, and the source-path strings name each module's parts | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | What the seven settings of the audio test page (M-8) play |
| Q2 | What the second-processor (`BSSESC2`) module is, in detail — the SYSTEM-1/8 ESC DSP is covered by [enorrmann/roland-plugout-reveng](https://github.com/enorrmann/roland-plugout-reveng) |
