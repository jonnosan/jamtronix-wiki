# Behringer DEQ1024: boot and firmware

No firmware has been read. What follows is from opening one unit on 2 Jan 2027 and from the processors' own
documents. The controller was identified directly; how the two processors share the boot is part measured, part
inferred.

## Firmware images

| ID | Item | Value | Tag |
|---|---|---|---|
| F1 | Distribution | none known: Behringer publishes no DEQ1024 update file, and its [legacy product page](https://www.behringer.com/en/products/0821-AAG) offers none | documented (no file offered) |
| F2 | Where the application lives | in the **controller PIC18LF6621's internal flash** (64 KB). The examined unit's controller is labelled `DEQ1024 / 4 / V1.7a` | measured 2 Jan 2027 |
| F3 | The DSP's program | the DSP56364 is ROM-less for the application; there is **no separate boot flash or EPROM** on the board, so the DSP image is almost certainly a blob inside the PIC flash that the PIC streams to the DSP at reset | measured 2 Jan 2027 (no boot chip seen); documented (the DSP is ROM-less); inferred (the image is in the PIC flash) |
| F4 | Image format | not known: no image has been read | — |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | At power-on the controller runs from its internal flash, then loads the DSP56364's program. A DSP563xx part boots through its on-chip bootstrap, which can take code from its serial host interface or host port; on this board the controller is the source | measured 2 Jan 2027 (the controller and the absence of a boot chip); documented (the DSP563xx bootstrap); inferred (the controller feeds it) |
| B2 | The unit restores the settings it had at power-off: the manual says a change is stored about 2 s after it is made and recalled at the next power-on | documented |
| B3 | Power-on key combinations, if any (a test or service mode held on a fader or switch at switch-on), are not known: no firmware was read and nothing was watched on a running unit | inferred (that such a mode may exist); not known |
| B4 | A relay gives a hard bypass while the power is off, so an unpowered or dead unit still passes audio input to output | documented |

## Firmware update

| ID | Item | Value | Tag |
|---|---|---|---|
| U1 | Documented path | none. The unit has no MIDI and no data port, and no update file or procedure was published | documented |
| U2 | Reading the stored image | the only route is to read the controller's flash off the board, over in-circuit serial programming (ICSP) with a PICkit-class programmer. The controller is surface-mounted on the UI board, exposed when the two boards are opened on their ribbon; its ICSP pins (MCLR, PGC, PGD) and power must be reached at the chip or nearby copper, as there is no programming header | measured 2 Jan 2027 (the part and its mounting); inferred (the read route) |
| U3 | Code protection | a commercial PIC is often read-protected; a protected part will not read its program out. Connecting the programmer reports the device ID and the protection state in one step, before any read | inferred; documented (the PIC's configuration bits) |
| U4 | A custom build | would be a re-flash of the PIC over the same ICSP pins, if the part is not write-protected; there is no separate DSP boot chip to swap and no in-field update path to use instead | inferred |

The siblings in the older Ultra-Curve / Feedback Destroyer line (the DSP8024 and DSP1124P) kept their firmware on a
**socketed 27C256-class EPROM**, changed to update the unit (reseller listings and forum notes) [reported]. The
DEQ1024 does **not** follow that design: its firmware is inside the controller, with no socket [measured 2 Jan 2027].

## Open questions

| ID | Question |
|---|---|
| Q1 | Is the controller's flash readable, or is it code-protected? One connection of an ICSP programmer answers it |
| Q2 | Exactly how does the controller hand the DSP its program — over which of the DSP's boot interfaces, and in what format? |
| Q3 | Are there any power-on key combinations (a factory test, a reset, a hidden mode)? |
| Q4 | Which chip is the analogue codec, and is there a separate digital-out transmitter? |
