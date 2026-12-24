# Yamaha QY70: boot and firmware

From the Ver 1.10 main-CPU ROM and [reported service-manual facts](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/). The QY70's main program is a **mask ROM**: it
cannot be reflashed, so there is no in-field firmware path. **Nothing here has been tried on a unit**, including
the key combination.

## Firmware images

| ID | Item | Value | Tag |
|---|---|---|---|
| F1 | Main program | a single **mask ROM** (`XT34410` / `341MV030`), 2 MB / 16 Mbit, a 42-pin `27C160`-class device **in a socket** on the main board. There is **no update loader** in the image: a mask ROM cannot be rewritten | code; measured 24 Dec 2026 (the marking and the socket) |
| F2 | Sub CPU | a separate ROM (`XT650A0`, 8 Mbit) carries the sub-CPU firmware; it was not available to read | reported ([service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/)) |
| F3 | Wave ROM | a separate ROM (`XT346A00`, 32 Mbit) holds the SWP00's PCM; not part of the main image | reported ([service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/)) |
| F4 | Distribution | there is no owner-installable firmware file: the OS ships only on the socketed mask ROM | code; measured 24 Dec 2026 (the socket); inferred |
| F5 | Version studied | the image's version string and test-mode text read **MAIN ROM Ver 1.10, 29 May 1997**. The sub CPU reports its own version when asked ([hardware](https://wiki.jamtronix.com/qy70/hardware/index.md), K5) | code |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | The main CPU starts from the mask ROM at `0x000000` and brings up the HI8-3H kernel | code |
| B2 | It checks the battery-backed work RAM for the marker `0x51593758`. If the marker is wrong, if Factory Set was armed in test mode, or if OCT DOWN, OCT UP and the leftmost black key (F#) are held, user memory is erased without a question | code |
| B3 | At power-on it reads the key matrix at `0x480000` for three combinations: SONG + PATTERN + ▶▶ (test mode, checked first), OCT DOWN + OCT UP + leftmost F# (erase), OCT DOWN + OCT UP + leftmost white key, E (turns on the screen dump, **which can overwrite stored songs and styles**: [menu map](https://wiki.jamtronix.com/qy70/menu-map/index.md), H16) | code; reported (the matrix read, [MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymqy70.cpp)) |
| B4 | If the test-entry condition is met — either the key combination, or the test-entry flag at `0x600ee1` set by the SysEx message — the firmware starts in **TEST** mode; otherwise it starts normally | code |

### Factory test mode

The firmware has a full factory **TEST** mode with its own screens (headed `QY70 TEST`, with AUTO / MANUAL / MIDI
sub-modes). Its menu, read from the strings at `0x0d358c`, offers these items [code]:

| ID | No. | Item |
|---|---|---|
| L1 | 01 | RAM R/W |
| L2 | 02 | RAM Battery |
| L3 | 03 | Power Battery |
| L4 | 04 | LCD Check |
| L5 | 05 | LED Check |
| L6 | 06 | Panel Switch |
| L7 | 07 | MIDI (IN/OUT) |
| L8 | 08 | HOST SELECT |
| L9 | 09 | TO HOST |
| L10 | 10 | WAVE ROM |
| L11 | 11 | PCM SIN 1kHz L |
| L12 | 12 | PCM SIN 1kHz R |
| L13 | 13 | Factory Set |
| L14 | 14 | Exit |

Test mode also displays the SUB CPU version and a key-name readout for every panel key. **Factory
Set** erases user memory: from the main menu with no question, and as test 13 it is armed as soon as it opens, so answering NO
doesn't stop the next start from erasing. RAM R/W writes to 30 test addresses and puts each value back [code].

### Two ways into test mode

| ID | Entry | Detail | Tag |
|---|---|---|---|
| E1 | Power-on key combination | hold **SONG + PATTERN + ▶▶ (forward)** while switching on. From the test screen, the **Factory Set** item is the service factory-reset. (A second combination, OCT DOWN + OCT UP + the leftmost F#, erases user memory at once; it doesn't enter test mode [code; reported: [QY-70 FAQ](https://www.emmerling.it/xp-30/downloads/The_Yamaha_QY-70_FAQ.pdf)].) | reported ([Yamaha's FAQ](https://faq.yamaha.com/usa/s/article/U0003450), [MAME](https://github.com/mamedev/mame/pull/16906)) |
| E2 | Over MIDI | send `F0 43 10 18 5A 00 F7`. The handler sets the test-entry flag at `0x600ee1` and reboots; the next boot comes up on the test mode's MIDI screen | code; **untested on hardware** |

E2 is an undocumented service path found in no maker document or other project. Because test mode can run RAM-write
tests and Factory Set, treat it as **destructive until proven otherwise**: if ever tried on a unit, confirm only
far enough to see the test screen, and run no write or Factory-Set item.

## Firmware update

| ID | Item | Value | Tag |
|---|---|---|---|
| U1 | In-field update | **none**. The main program is a mask ROM with no loader; it cannot be reflashed | code |
| U2 | Custom firmware | possible in principle by **swapping the main ROM chip**, which is in a socket, so no soldering is needed. A replacement would be a programmed 42-pin 16 Mbit EPROM of the `27C160` class. **Nobody here has tried it on a unit**; the table below has what is known. The sub-CPU and wave ROMs are soldered surface-mount parts whose contents have not been read | measured 24 Dec 2026 (the socket and the soldered ROMs); inferred (the rest) |
| U3 | User data | user songs/patterns/phrases live in battery-backed SRAM and are saved/restored over MIDI or TO HOST as the native `5F` sequencer bulk format — this is data, not firmware | documented; code |

### What a replacement main ROM has to satisfy

| ID | Point | Finding | Tag |
|---|---|---|---|
| X1 | ROM self-check | **none found**. The start-up path clears RAM, reads the key matrix and sets up the chips; nothing in it sums or sweeps the ROM. Run in [MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymqy70.cpp), a normal start read about 0.6% of the ROM as data, and an image with a changed version text and a filled blank area reached the same SONG screen. The emulation has no sub CPU and the runs were 45 seconds long, so a later check is unlikely but not ruled out | code; inferred (from the emulated runs) |
| X2 | Pinout | the main ROM's 42 pins carry the same signals as an M27C160's ([ST datasheet](https://retrocdn.net/images/c/c1/M27C160_datasheet.pdf)). `BYTE`/VPP (pin 32) is tied to +5 V, so the ROM is read 16 bits at a time | documented (service manual drawing, datasheet) |
| X3 | Speed | the firmware selects the CPU's two-state access for the ROM area, the faster of its two settings; a part rated 100 ns or faster is a sensible choice | code; inferred (the rating) |
| X4 | Byte order | even addresses are on D8 to D15. Programmer software often wants each byte pair swapped: reading the original chip and comparing shows which way round | code; inferred |
| X5 | Electrically erased part | the MX29F1615 (42-pin DIP flash) is described as a pin-compatible 27C160 replacement | reported ([SukkoPera/OpenKickstartSwitcher](https://github.com/SukkoPera/OpenKickstartSwitcher)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | Confirm the SysEx test-mode entry (E2) on a unit — observe the screen only, run no write/Factory-Set item |
| Q2 | Read the MAIN and SUB ROM versions off a unit via the test screen; is it the 1.10 studied? |
| Q3 | Map the sub-CPU ROM (`XT650A0`) and the SWP00 command path. The main CPU's side of the link is in [hardware](https://wiki.jamtronix.com/qy70/hardware/index.md), K1 to K8 |
| Q4 | Does the three-key start for the screen dump work on a unit ([midi-undocumented.md](https://wiki.jamtronix.com/qy70/midi-undocumented/index.md), U6)? |
| Q5 | Does a `27C160`-class part holding an unmodified image start a unit, and then one holding a changed image (X1 to X5)? |
