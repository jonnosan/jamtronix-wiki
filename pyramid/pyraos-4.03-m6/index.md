# PyraOS 4.03-M6 (pyram0d): a patched PyraOS with a SysEx monitor, a mended card driver, and SysEx send and receive

**PyraOS 4.03-M6**, called pyram0d, is our patch of Squarp's PyraOS 4.03 for the Pyramid: a SysEx monitor over the
Pyramid's own USB port or MIDI IN (read and write memory, run a routine, so a computer can read the screen, press any
control and reach the SD card), a mended card driver (SAVE FAILED and LOAD FAILED instead of a hang, cards past 4 GB,
no folder lost after a failed read), and two pages behind SAVE/LOAD that **send a `.syx` file from the card** out of
MIDI A, B or USB and **catch a SysEx dump** from MIDI IN or USB into a new file on the card. It is not a Squarp release,
and it is made from your own copy of Squarp's 4.03 file, never given as an image: the page at
[pyram0d.jamtronix.com](https://pyram0d.jamtronix.com) makes it in the browser, puts it on the card, updates it over
USB and takes it off again, and its source is in [jonnosan/pyram0d](https://github.com/jonnosan/pyram0d). Tried on one
MK1, 24–27 Dec 2026.

| ID | Link | What is there |
|---|---|---|
| L1 | [pyram0d.jamtronix.com](https://pyram0d.jamtronix.com) | the firmware made from Squarp's file, put on and taken off; the panel, the card, the SysEx pages and instrument names from the browser; a demo unit |
| L2 | [jonnosan/pyram0d](https://github.com/jonnosan/pyram0d) | the firmware's source and build ([`firmware/`](https://github.com/jonnosan/pyram0d/tree/main/firmware)), the [install guide](https://github.com/jonnosan/pyram0d/blob/main/INSTALL.md), the page's source |

**Flash at your own risk**, and keep Squarp's `PyraOs.bin`: it is your way back ([Installing](#installing)). POKE
writes any address and CALL runs any existing code, so both can crash or corrupt a running unit; they are dormant until
used. The monitor does not write flash. **Every firmware update erases the saved settings and the CV calibration**,
Squarp's own included ([boot-and-firmware.md](https://wiki.jamtronix.com/pyramid/boot-and-firmware/index.md#firmware-update), P5).

## Versions

| ID | Version | Date | What it adds | Tag |
|---|---|---|---|---|
| V1 | 4.03-M3 | 24 Dec 2026 | the SysEx monitor over USB and MIDI IN, the KEY_DUP and SD_DUP tees, the version on screen | none |
| V2 | 4.03-M4 | 25 Dec 2026 | the card driver mended: a wait for the card that ends, SAVE FAILED and LOAD FAILED, addresses past 4 GB; the name `PYRAM0D` on screen | none |
| V3 | 4.03-M5 | 26 Dec 2026 | SEND SYSEX, pad 1 of SAVE/LOAD | none |
| V4 | 4.03-M6 | 26 Dec 2026 | RECEIVE SYSEX, pad 2; the card's shared sector buffer let go after a failed read | none |

Only M6 is offered; the page updates M3, M4 and M5 to it over USB [documented]. The repo has no release tags.

## Status

Built off line, run in emulators, then flashed and used on one MK1. Everything below was done over the Pyramid's own
USB port, on macOS, unless it says otherwise. The monitor's messages, ports and queues are the same code in M3 and M6
[code]; T1–T14 were measured with 4.03-M3, T16–T22 with 4.03-M6; T15 is from the emulator.

| ID | Item | Result | Tag |
|---|---|---|---|
| T1 | Flashed by Squarp's own SD update path | the image on the card, power on holding the menu encoder; the unit booted | measured 24 Dec 2026 |
| T2 | The boot loader does not validate the app | an image with spliced and appended code boots, so there is no CRC or signature rejection (a `VERSION` check exists, our images pass it) | measured 17 and 24 Dec 2026 |
| T3 | USB | enumerates with no driver as `Pyramid MIDI USB`. **Straight after flashing, with the cable in all along, it was not seen until the unit had been switched off and on again** | measured 24 Dec 2026 |
| T4 | PEEK | 64 KB of boot loader and the added block read back right: 1,000 requests, none lost, 2.6 ms each | measured 24 Dec 2026 |
| T5 | While the sequencer runs | 10,000 requests while playing with SYNC USB on, and 10,000 stopped: none lost; the outgoing clock stayed even (20.8 ms median, 21.2 ms longest at 120 BPM) | measured 24 Dec 2026 |
| T6 | CALL | the hardware-version routine returned its result (`0x84`); 500 CALLs each followed at once by a PEEK, all answered | measured 24 Dec 2026 |
| T7 | POKE, SET_FLAGS | a byte of the patch's spare RAM written, read back and put back; KEY_DUP on and off | measured 24 Dec 2026 |
| T8 | USB bus resets with replies in flight | five of five recovered | measured 24 Dec 2026 |
| T9 | Remote panel | every panel control's code captured by KEY_DUP; keys driven back by CALL into the dispatcher switch modes, run the transport and open the menus, confirmed on the screen and in the unit's own state | measured 24 Dec 2026 |
| T10 | Inject reach | the whole panel: buttons, pads, the transport cluster, held chords, encoder clicks **and encoder turns** (scale key, tempo with BPM held, menu cursors, encoders 1 to 5). A project was picked from the LOAD list, loaded and played with nobody at the panel | measured 24 Dec 2026 |
| T11 | Screen read | the 1 KB framebuffer read by PEEK renders the live display, in 0.17 s | measured 24 Dec 2026 |
| T12 | SAVE | a project recorded and saved at the panel has a whole `core.pyr` and track file on the card | measured 24 Dec 2026 |
| T13 | MIDI IN and MIDI OUT A | 300 requests, none lost, 17 ms each; the screen in 1.2 s; 100 more while a song played, none lost; 100 with USB requests at the same moment, both answered right. Answers came out on MIDI A only, never on MIDI B or USB | measured 24 Dec 2026 |
| T14 | Off line | at each hook every register the stock code still needs matches stock's; ordinary USB MIDI reaches the stock event queue unchanged | code (emulated) |
| T15 | The card driver | SAVE and SAVE AS with the card pulled, or one bad sector, at six places each: stock hangs in every one, ours says SAVE FAILED or saves whole at its second try; an undisturbed SAVE leaves the card byte for byte as stock does | code (emulated) |
| T16 | Catching dumps | dumps of 6,470 and 119,000 bytes at MIDI IN, sent by a MIDI interface, on the card and back the same byte for byte; the same over USB | measured 27 Dec 2026 |
| T17 | Sending files | files of 200 to 60,000 bytes out of MIDI A and out of MIDI B, the same byte for byte at the other end of the lead; one stopped half-way | measured 27 Dec 2026 |
| T18 | Made in the browser | from Squarp's own file: 4.03-M6 with the right SHA-256, and the unit runs it | measured 27 Dec 2026 |
| T19 | Put on with a card reader, over Squarp's 4.03 | every step of the page, a 16 GB card formatted first | measured 27 Dec 2026 |
| T20 | Updated over USB, M5 to M6 | every step of the page | measured 27 Dec 2026 |
| T21 | Back to Squarp's 4.03 | over USB and with a card reader, from M6, every step of the page | measured 27 Dec 2026 |
| T22 | The card pulled out while the update flashed | it stopped at READY TO JUMP; card in again and the encoder held, it took the file and ran | measured 27 Dec 2026 |

What has and has not been tried, part by part, is in the project's
[README](https://github.com/jonnosan/pyram0d#what-was-tried) [documented]. Not tried: an MK2 or MK3.

## Checking which version is running

SETTINGS > INFO (hold 2ND, press FX) says **PYRAM0D M6** and **PYRAOS 4.03**, with a crossed zero; the start-up screen
shows the name too, only for a moment. Over MIDI, PEEK 7 bytes at **`0x0809B006`**: they read `4.03-M6`. Stock 4.03
answers nothing. [code; measured 27 Dec 2026]

## Installing

The page's Firmware tab and the [install guide](https://github.com/jonnosan/pyram0d/blob/main/INSTALL.md) give the
steps [documented]:

1. With Squarp's 4.03 on the unit, set SETTINGS > MISC > USB to ON and save the settings; note the settings (they will be
   erased); copy the card.
2. The SD updater reads correctly only in the first 4 GB of a card: use a card of 4 GB or less, or format a larger one
   (FAT32) before putting the file on ([boot-and-firmware.md](https://wiki.jamtronix.com/pyramid/boot-and-firmware/index.md), P6).
3. Get Squarp's own **PyraOS 4.03** `PyraOs.bin` (567,504 bytes, SHA-256 in [sources.md](https://wiki.jamtronix.com/pyramid/sources/index.md) B1;
   Squarp's [firmware page](https://squarp.net/legacy/pyramid/firmware/)). The page checks it, adds ours, checks the
   result, and writes `PyraOs.bin` (ours) and `PyraOs-stock.bin` (Squarp's) to the card, reading both back.
4. Power on holding the menu encoder, and no other key (FX held at power-on erases the CV calibration). Then switch off and
   on once more: the USB port is started only at power-on (T3).
5. Check it took: INFO, or the PEEK above.

Later updates go over the USB lead: the page writes the file under another name, reads it back, then renames it, and
looks that it lies in the first 4 GB of the card. **Recovery.** The SD updater runs in the boot loader, before the app
(T2; [boot-and-firmware.md](https://wiki.jamtronix.com/pyramid/boot-and-firmware/index.md)), so a dead app is always re-flashable: put Squarp's `PyraOs.bin` on
the card and flash it the same way (T22).

| ID | Image | Size | SHA-256 | Tag |
|---|---|---|---|---|
| K1 | Squarp PyraOS 4.03 `PyraOs.bin` | 567,504 bytes | `d81eb2e7be582c41dd7ede38075c4cb47e3dcc6e9ad085bba9c0273255266472` | code |
| K2 | 4.03-M6, made by the page or `firmware/build.py` | 590,780 bytes | `bb0392226f6bcd553d68c50cd4dcd1f9cb373cfe516fd308a904f320244659cc` | code; measured 27 Dec 2026 |

## The SysEx protocol

Every message is `F0 7D <op> … F7`. `7D` is the non-commercial manufacturer ID (so these never collide with a
real maker's SysEx on the same cable). Multi-byte addresses and lengths travel as **7-bit septets, most
significant first** (an address is five septets = 35 bits, a length two). Raw bytes (PEEK data, POKE data, CALL
results, tee payloads) travel as **two 7-bit bytes each, high nibble first**, so every transmitted byte stays
≤ `0x7F`.

| ID | Dir | Op | Message | Payload | Tag |
|---|---|---|---|---|---|
| S1 | H→P | `0x10` | **SET_FLAGS** | one byte: bit0 KEY_DUP, bit1 SD_DUP (writes the flags cell) | measured 24 Dec 2026 |
| S2 | H→P | `0x50` | **PEEK** | address (5 septets) + length (2 septets), length **capped at 16**; device replies `0x51` | measured 24 Dec 2026 |
| S3 | P→H | `0x51` | **PEEK_DATA** | the requested bytes, two nibbles each | measured 24 Dec 2026 |
| S4 | H→P | `0x52` | **POKE** | address (5 septets) + length (2 septets) + the bytes, two nibbles each. **Writes any address** (RAM or memory-mapped); no floor. Stops at its stated length. Keep it to 256 bytes a message over USB | measured 24 Dec 2026 |
| S5 | H→P | `0x54` | **CALL** | target (5) + arg0 (5) + arg1 (5 septets); the routine is run as `r0 = f(arg0, arg1)` and the device replies `0x55` | measured 24 Dec 2026 |
| S6 | P→H | `0x55` | **CALL_RESULT** | `r0`, as eight nibbles most-significant first | measured 24 Dec 2026 |
| S7 | P→H | `0x21` | **KEY_EVENT** (while KEY_DUP) | the panel event's `type` and `code`, two nibbles each | measured 24 Dec 2026 |
| S8 | P→H | `0x41` | **FILE_DATA** (while SD_DUP) | up to 30 bytes of one SD write, two nibbles each | measured 17 Dec 2026 |

Notes:

- **KEY_INJECT is CALL.** There is no separate inject op: inject a panel key by CALL-ing the panel-key dispatcher
  `0x0802C7E8` with `arg0 = type`, `arg1 = code` (the codes are in [midi-undocumented.md](https://wiki.jamtronix.com/pyramid/midi-undocumented/index.md),
  "Panel key codes"). A press then a release is a tap; hold a modifier (press with no release), tap a pad, then
  release the modifier for a chord. Let a mode button go within 0.1 s: held longer it does not switch. An encoder step is
  one message, `arg0 = 0x20 + n` or `0x10 + n`, with no release. [measured 24 Dec 2026]
- **Screen-read is PEEK.** PEEK the 1 KB framebuffer at **`0x1000C7DC`** (128×64, one bit per pixel, column-major:
  byte `x*8 + (y>>3)`, bit `y&7`). PEEK caps a reply at 16 bytes, so a full screen is 64 requests. [measured 24 Dec 2026]
- The two P→H families are emitted **only while their flag is set**: they are tees, not replies to a request. **Each port
  has its own flags and its own parser**: SET_FLAGS over USB turns the tee on for USB only. [code]
- PEEK and CALL run only when the frame is complete; any other frame is ignored. Real-time bytes inside a frame are
  skipped. One CALL can wait for the scan task at a time (it runs every 2 ms); a second one sent before the first
  has started is dropped, so wait for each `0x55`. A CALL is held back while a SEND or RECEIVE job is inside a card call.
  [code (emulated)]
- **Over USB** replies wait in a queue of 127 four-byte events and go out one packet every 2 ms. A stock send (a note, a
  clock) that lands while our packet is waiting for the host discards it, as it does stock's own, so a host should
  time out and ask again. None was lost in 20,000 (T5). Don't blindly repeat a CALL: it may have run. [code; measured 24 Dec 2026]
- **Keep a SysEx to the Pyramid under about 750 bytes over USB**: longer ones arrived damaged from there on, every time,
  sent from macOS; which side cuts them isn't known. 256 data bytes in a POKE always arrived. [measured 24 Dec 2026]
- **On MIDI OUT A** the stock ring is 128 bytes and clears on overflow, so a reply that shares the port with clock or notes
  can be lost: none of 100 was while a song played, but stop the transport to be sure. [code; measured 24 Dec 2026]
- **For a program on a computer**: the 4-byte marker `JTX5` at `0x0809B010` is followed by the addresses of SEND's status
  block, its name buffer, its SEND and STOP entries, a layout number (2), then RECEIVE's status block and its four
  entries (listen, stop listening, save, throw away), so a host can drive both pages by PEEK, POKE and CALL as the page
  does. [code]

A minimal host side, as bytes (a plain `python-rtmidi`-style port; no dependencies of ours):

```python
def septets(v, n):                      # n 7-bit bytes, most significant first
    return [(v >> (7 * (n - 1 - i))) & 0x7F for i in range(n)]

def nibbles(data):                      # each byte as two 7-bit bytes, high nibble first
    return [x for b in data for x in (b >> 4, b & 0x0F)]

def peek(addr, n):                      # n <= 16
    return [0xF0, 0x7D, 0x50, *septets(addr, 5), *septets(n, 2), 0xF7]

def poke(addr, data):                   # up to 256 bytes a message
    return [0xF0, 0x7D, 0x52, *septets(addr, 5), *septets(len(data), 2), *nibbles(data), 0xF7]

def call(target, arg0=0, arg1=0):
    return [0xF0, 0x7D, 0x54, *septets(target, 5), *septets(arg0, 5), *septets(arg1, 5), 0xF7]

def set_flags(mask):                    # bit0 KEY_DUP, bit1 SD_DUP
    return [0xF0, 0x7D, 0x10, mask & 0x7F, 0xF7]

def press(type_, code=0):               # inject a panel key: CALL the dispatcher
    return call(0x0802C7E8, type_, code)

def decode_bytes(msg):                  # a 0x51 / 0x55 / 0x21 / 0x41 payload -> bytes
    nib = msg[3:-1]
    return bytes((nib[i] << 4) | nib[i + 1] for i in range(0, len(nib) - len(nib) % 2, 2))
```

## SEND SYSEX and RECEIVE SYSEX

Both are pages behind SAVE/LOAD (2ND + TIME) and work on the card's `SYX` folder [code; measured 27 Dec 2026]:

| ID | Page | What it does | Tag |
|---|---|---|---|
| X1 | **Pad 1, SEND SYSEX** | lists the first 160 `.syx` files by name; DATA scrolls, CLICK sends, ENC 1 picks MIDI A, B or USB, STOP goes back or cancels. Opens with the transport stopped. The file is read whole into memory (at most 120,000 bytes, less with a big song loaded), checked to be F0 … F7 and nothing else, then sent at DIN speed with 100 ms after each message | code; measured 27 Dec 2026 |
| X2 | While a file goes out | only clock comes between its bytes on that port; notes, knobs and THRU for it are thrown away, and afterwards channels that lost a note's end or a pedal get CC 123 or CC 64 = 0. STOP closes the message with F7 and says STOPPED - INCOMPLETE. A Start from outside does nothing meanwhile | code (emulated) |
| X3 | **Pad 2, RECEIVE SYSEX** | ENC 1 picks MIDI IN or USB; start the dump on the other unit, messages and bytes are counted on the display; STOP when it is over, then CLICK saves and STOP throws away. Kept is F0 to F7; real-time bytes and anything between messages are left out. The whole dump goes into memory first (120,000 bytes) | code; measured 27 Dec 2026 |
| X4 | Its file | the next free `DUMP001.SYX` to `DUMP999.SYX`, written as `.TMP`, read back, compared and renamed; nothing on the card is overwritten. A damaged dump (a byte lost or garbled, a message cut off, memory full, begun before listening, USB gone) is saved as `.BAD`, and the display says why | code (emulated); measured 27 Dec 2026 (whole dumps) |
| X5 | While it listens | the chosen input reaches nobody else; Start and Stop from outside do nothing until the dump is saved or thrown away | code |
| X6 | Clock | F8 leaves as evenly as with Squarp's 4.03 during either job (32 µs after its tick at most on A, stock's 31) | code (emulated) |

## The card driver

| ID | Change | What stock does | Tag |
|---|---|---|---|
| D1 | A sector's place on the card in 64 bits (`0x0805CAAC`, `0x0805CB0E`, 8 bytes each), so addresses past 4 GB reach the card whole | wraps to the start of the card at 4 GB | code |
| D2 | The wait for the card ends (`card_wait` at the calls `0x0805CACE`, `0x0805CB30`): busy for 2 s, or no answer for 0.1 s, is a failed sector | waits for ever | code (emulated) |
| D3 | SAVE says so (`save_checked`, round SAVE's four calls): any sector that failed makes it **SAVE FAILED** | looks only at the opening of `core.pyr`, or hangs | code (emulated) |
| D4 | LOAD says so (`load_checked`, the two jumps to LOAD from the panel): **LOAD FAILED** | hangs | code (emulated) |
| D5 | After a failed read the shared sector buffer (`window_read`, `0x0806A144`) is marked as nobody's, for stock's SAVE, LOAD and DELETE too | keeps the old sector's number for it, so the next change to that sector writes the new one's bytes over it: one failed read of the FAT during a save destroyed a folder in the emulator | code (emulated) |

After SAVE FAILED, don't press SAVE again: stock makes its backup first, so a second SAVE replaces the good copy in
`BACKUP` with the half-made one; use SAVE AS with a new name, or another card. Not mended: a full card is not noticed by
SAVE, and a project loaded at start-up (AUTOLOAD) that comes in damaged is not reported. [code]

## How it is spliced in

The image is a plain app with **no checksum or signature field** ([boot-and-firmware.md](https://wiki.jamtronix.com/pyramid/boot-and-firmware/index.md) F2),
and stock leaves flash from `0x0809A8D0` to the settings sector at `0x080E0000` erased. M6 pads the stock image with
`0xFF` to `0x0809B000` and appends **21,436 bytes** of our code there: an assembler half (`pyram0d-m6.s`, the monitor,
the tees, the card mends and the hooks) and a C half (`pyram0d-m6.c`, the two pages), linked by `firmware/build.py`
[code]. Each place in Squarp's code that is changed is listed in `build.py` with what it is for:

| ID | Kind | Places | What for | Tag |
|---|---|---|---|---|
| H1 | `b.w` to a veneer (4 bytes each; the veneer runs what it displaced and returns) | `0x0807037C` MIDI IN, `0x0806EFB0` USB receive, `0x0801AAD0` panel scan (every 2 ms), `0x0802C7E8` key dispatch, `0x0806B5C0` f_write | the monitor's ports, CALLs and USB replies, the tees, the pages' keys | code |
| H2 | `b.w` to a veneer | `0x08070498`, `0x080703DA` (what MIDI A and B send next), `0x08022FF0`, `0x08023088` (USB sends), `0x0806FDA8` (Start, Continue, Stop from outside), `0x08028698`, `0x080286B0` (LOAD from the list) | sending a file, LOAD FAILED | code |
| H3 | `bl` to ours | `0x0805CACE`, `0x0805CB30` (card waits), four SAVE calls at `0x08080E90`–`0x08080FA8`, `0x0806F272` (song position), `0x0801C538` (drawing), `0x0802B618` (power-on), `0x08070378` (reading the MIDI IN byte), `0x0806A144` (a sector of a folder or the FAT) | D1–D5, the pages, receiving | code |
| H4 | text pointers | `0x08051AA4` (INFO), `0x0802B890` (start-up screen) | the name on screen | code |
| H5 | data | `0x0802B870` (the start-up box wider), `0x0808A910` and `0x0808AA09` (a crossed zero in the small font's empty place for `"`), `0x0805CAAC`, `0x0805CB0E` (D1) | the name on screen; D1 | code |

The patch keeps its state in CCM RAM that stock 4.03 never addresses, at `0x1000E400` up and `0x1000F000` up, cleared
at power-on. A CALL runs in the panel-scan task, not in the receive interrupt, so a called routine runs in a normal
thread context. Replies on MIDI OUT A go through the stock ring routine at `0x080704FC`; replies over USB are built whole,
queued, and sent from the scan task from a buffer of the patch's own, with the stock FIFO flush (`0x0806DD4A`) and
transfer start (`0x0806DBDE`). The two pages run in a task of their own made at first use. [code]

To build it: `python3 firmware/build.py PyraOs.bin OUT.bin` with Python 3.10 and clang with its ARM target; with Apple
clang 21 the result is K2 byte for byte, and another clang may compile the C half differently, which the script says
[documented].

## The two tees

**KEY_DUP** mirrors each panel event (the `type`/`code` pair the scanner dispatches) as `0x21`. Turn it on, press a
control, read its code: the key map documents itself (it is tabulated in
[midi-undocumented.md](https://wiki.jamtronix.com/pyramid/midi-undocumented/index.md)). [measured 24 Dec 2026, over USB]

**SD_DUP** mirrors the first 30 bytes of each SD write as `0x41`. It shows what a SAVE writes, but **it is not a backup**: `core.pyr`
is written one character at a time, faster than any port drains, and frames that don't fit are dropped. Over USB they are
dropped whole. On MIDI OUT A the 128-byte ring clears in the middle of a frame and leaves an `F0 …` with no `F7`, which can
stall a MIDI interface until it is reset, so leave SD_DUP off there. [code (emulated); the MIDI OUT A overflow measured 17 Dec 2026]

## Open questions

| ID | Question |
|---|---|
| Q1 | An MK2 or MK3 (Squarp says their electronics are the MK1's) |
| Q2 | A real synth's dump caught at MIDI IN (so far dumps sent by a computer through a MIDI interface) |
| Q3 | What the card does when it is pulled in the middle of a sector |
