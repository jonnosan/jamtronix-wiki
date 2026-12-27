# Emulator III: boot and firmware

## Firmware images

| ID | Item | What is known | Tag |
|---|---|---|---|
| V1 | Boot PROMs | two 27128s, E-mu parts IP380A and IP381A (high and low bytes), 32 KB in all | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp); [polynominal.com](https://www.polynominal.com/emu-emulator-iii/)) |
| V2 | Scanner | mask ROM IM368 inside the R6500/11; not dumped | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp)) |
| V3 | Operating system | on the hard disk, or a floppy; on an EMU3 disk it is a system file ([file-formats.md](https://wiki.jamtronix.com/emulator-iii/file-formats/index.md#formats)) | reported ([Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349); [emu3fs](https://github.com/dagargo/emu3fs)) |
| V4 | EIII versions | 1.21, mid-1988; newer software already existed when that review went to print | reported ([Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)) |
| V5 | EIIIX versions | 2.03 (interim, first with Akai import) and 2.1 (free upgrade, by October 1994) | reported ([Sound On Sound, Oct 1994](https://www.soundonsound.com/node/4926530)) |

MAME's source gives the boot PROMs' CRC and SHA-1 for checking a copy; no image is linked here.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the boot PROMs start the NS32016; the OS loads into 128 KB of DRAM and brings in further modules from disk as needed | reported ([polynominal.com](https://www.polynominal.com/emu-emulator-iii/)) |
| B2 | running from the hard disk, module changes are almost instant | reported ([Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)) |
| B3 | the analogue trims are read from the hard disk with the OS | documented ([diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics)) |

No key held at power-on is documented. The hidden mode is reached from the running OS:

| ID | Do | Result | Tag |
|---|---|---|---|
| D1 | Master, then Special (8), then **8**, which the menu does not list (from software 1.21) | asks for a code | documented ([diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics)) |
| D2 | enter **1-3-5-8** | the Diagnostics submodule: nine pages, chosen with the data slider or keypad | documented ([diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics)) |
| D3 | 1 Panel/Keyboard Test | all LCD pixels on; each button shows its name and toggles its LED; keys show note on, off and velocity | documented |
| D4 | 2 Sound RAM Test | finds the RAM size, then tests address and data lines and combs the whole RAM; reboot afterwards, as memory is left with test data | documented |
| D5 | 3 Serial Test | loop-back of MIDI through the SCC, and of RS-422 with a plug joining pins 4–8 and 5–9; SMPTE has no automatic test | documented |
| D6 | 4 Freq. Response Test | with mono mix out patched to the right sample input: measures every channel at 32 Hz, 1 kHz and 16 kHz, flags bad and dead ones | documented |
| D7 | 5 Analog Trims | manual and automatic trims of volume, cutoff and resonance for each channel, saved with the OS | documented |
| D8 | 6 ADC Trims | guides the input converter's offset, slope and second-harmonic trimmers | documented |
| D9 | 7 Sample Gain Check | calibrated left and right input meters | documented |
| D10 | 8 Disk Diagnostics | hard-disk read, read and reassign, **write/read/reassign (erases the drive)**, error correction state, last SCSI sense data, defect list; floppy read and **write/verify (overwrites the floppy)** | documented |
| D11 | 9 Disable Channels | silences chosen channels (also offered to users in Master, Special) | documented |

D3 to D11: documented ([diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics)). A public copy is also at [synthmania.com](https://synthmania.com/wp-content/uploads/2020/06/EmulatorIII_Diagnostics.pdf).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | a new OS comes on floppy and is loaded onto the hard disk | documented ([diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics)) |
| U2 | Disk Utilities 4 saves the OS, with the trims, from the hard disk to a floppy: E-mu advises a copy as backup against a disk failure | documented ([diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics)) |
| U3 | loading the OS from floppy onto a disk that already has an OS keeps the disk's trims; onto a disk without one it brings the floppy's trims. So to restore trims, erase the OS on the disk first | documented ([diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics)) |
| U4 | switching off during a continuous hard-disk test leaves the drive's error correction off | documented ([diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics)) |
| U5 | the boot PROMs are changed as chips | inferred |

## Open questions

| ID | Question |
|---|---|
| Q1 | How the unit boots with an empty or failed hard disk: from floppy alone? |
| Q2 | The list of EIII versions after 1.21, and their dates |
| Q3 | What MAME's debug board is, and whether production units have its connector |
