# Fairlight Voicetracker VT-5

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Fairlight Instruments, Sydney, Australia (reported: [Greg Holmes's Voicetracker page](https://ghservices.com/gregh/fairligh/voicetra.htm)) |
| I2 | Model(s) covered | Voicetracker VT-5, a monophonic pitch-to-MIDI and pitch-to-CV converter with a small built-in synth and a video display output; it follows a voice or any single-line instrument and drives MIDI and CV synths from it. "5" counts its five analogue control outputs, not a version (reported: [Holmes](https://ghservices.com/gregh/fairligh/voicetra.htm), citing project manager Michael Topic) |
| I3 | Firmware studied | rev 8.0 (12-86), read 29 Dec 2026: the two 32 KB PROM images in the Internet Archive's [collection](https://archive.org/details/vintage-synth-firmware-collection) ([sources.md](https://wiki.jamtronix.com/vt-5/sources/index.md#firmware-builds-read)): the memory map, MIDI in and out, the serial port, the menus and the power-on paths. No document was found to check them against |
| I4 | Units examined | none |
| I5 | Findings as of | 29 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1985, at US$2495 (reported: [Holmes](https://ghservices.com/gregh/fairligh/voicetra.htm)); shown at NAMM in 1986 (reported: [Holmes](https://ghservices.com/gregh/fairligh/voicetra.htm)); reviewed June 1986 at about £2,000 (reported: [International Musician & Recording World, via muzines](https://www.muzines.co.uk/articles/fairlight-voicetracker/6845)) |
| I8 | Latest official firmware | rev 8.0, December 1986, the newest seen (reported: the file names in the [firmware collection](https://archive.org/details/vintage-synth-firmware-collection)); whether a later revision exists is not known. Harmony was added within a year of launch (reported: [Holmes](https://ghservices.com/gregh/fairligh/voicetra.htm)) |
| I9 | Program storage | Two 32 KB PROMs, rev 8.0 (code); `vt5r1` at `0x0000`, `vt5r2` at `0x8000`, one flat 64 KB program with no banking (code; [hardware.md](https://wiki.jamtronix.com/vt-5/hardware/index.md#memory-map)); whether they are socketed is not known |
| I10 | Update path | New PROMs: the program has no loader, and neither MIDI nor the serial port can take code (code); the software was revised often, so Fairlight very probably supplied new PROMs (inferred from [Holmes](https://ghservices.com/gregh/fairligh/voicetra.htm)) |
| I11 | Tools to start with | Ghidra's built-in `68000:BE:32:default` on the 64 KB program at 0 (code); our labels file is in the [Ghidra quick start](https://wiki.jamtronix.com/vt-5/boot-and-firmware/index.md#ghidra-quick-start) |
| I12 | Hazards | the preset restores on the Utilities page (code); system, synth, harmony, internal and total restores set presets back to the factory's; a warm-boot word in RAM keeps the presets through a restart only while it holds (code) |
| I13 | How a custom build gets in | New EPROMs in place of the rev 8 pair, written for the flat map at `0x0000`–`0xFFFF` (code: the map; inferred: the route); the stock pair refitted undoes it; no custom firmware is known |

Rows I9 to I13 are the device's firmware starter: the wiki shows each one's first clause, up to the first `;`, in a box
at the top of the device page.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | none found: no owner's manual or MIDI chart is online; what it sends is from a review, an owner's page and the code | [midi-documented.md](https://wiki.jamtronix.com/vt-5/midi-documented/index.md) |
| S2 | Undocumented MIDI | none: the code has no SysEx at all; MIDI In takes notes as a second source; MIDI Out's controller numbers are set on a page | [midi-undocumented.md](https://wiki.jamtronix.com/vt-5/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the memory map and I/O from the code; the CPU reported | [hardware.md](https://wiki.jamtronix.com/vt-5/hardware/index.md) |
| S4 | Boot and firmware update | rev 8.0 (its screen says Version 3); the start from the code; no test mode; Ghidra quick start | [boot-and-firmware.md](https://wiki.jamtronix.com/vt-5/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | four range presets and six harmony set-ups; storage not known | [file-formats.md](https://wiki.jamtronix.com/vt-5/file-formats/index.md) |
| S6 | Menu map | the five panel functions and the monitor menu, from the review; no remote panel known | [menu-map.md](https://wiki.jamtronix.com/vt-5/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | The firmware is public: rev 8.0 of December 1986, two 32 KB PROM images, in the Internet Archive's [firmware collection](https://archive.org/details/vintage-synth-firmware-collection), ready for a firmware read | reported (the file list) |
| F2 | The CPU is an 8 MHz Motorola 68008, programmed in assembler, which standard 68000 tools read | reported ([Holmes](https://ghservices.com/gregh/fairligh/voicetra.htm)); the tools inferred |
| F3 | It has MIDI In, Out and Thru, five 0 to +5 V control outputs (pitch at 1 V per octave, gate, envelope, brightness, purity), a serial port for a computer, and a video output for a monitor, which is its only full display | reported ([Holmes](https://ghservices.com/gregh/fairligh/voicetra.htm), [IM&RW 1986](https://www.muzines.co.uk/articles/fairlight-voicetracker/6845)); the serial port is, in rev 8.0's code, a one-way printer port for screen dumps ([F8](#F8)) |
| F4 | It sends notes, velocity, pitch bend and other controllers; sending amplitude and timbre as MIDI can be switched; the monitor menu holds the MIDI assignments and the RS-232 settings | reported ([Holmes](https://ghservices.com/gregh/fairligh/voicetra.htm), [IM&RW 1986](https://www.muzines.co.uk/articles/fairlight-voicetracker/6845)) |
| F5 | Pitch detection rests on a patent for autocorrelation of zero crossings (US 4,429,609, David Warrender, 1984) and takes about 1 ms plus a few cycles of the input | reported ([Holmes](https://ghservices.com/gregh/fairligh/voicetra.htm)) |
| F6 | Service and operating manuals exist in owners' hands (one 2012 sale included both) but none is online | reported ([MATRIXSYNTH, 2012](https://www.matrixsynth.com/2012/02/fairlight-voicetracker-vt-5.html)) |
| F7 | **No SysEx at all**: the code compares no received byte with `F0`, `F7` or any real-time byte. MIDI In, when switched on, is a second note source that plays the engine in place of the microphone; MIDI Out sends notes (with up to seven harmony notes), pitch bend, program change and three controllers for amplitude, brightness and purity whose numbers are set on a page | code |
| F8 | **The serial port prints the screen**: a one-way port to a printer (HP LaserJet, Epson FX-80 or FX-100, Okidata 93), with XON/XOFF and a set baud rate, started by footswitch 1; it is not a code loader, a remote link or a debug console | code |
| F9 | **Shown on a TV or monitor**: the whole interface is drawn into a 16 KB framebuffer by a 6845-type video controller, with a PAL/NTSC switch read at start-up; the panel is a button matrix with footswitches; so very probably a desktop box driving an external screen | code; inferred (the box) |
| F10 | A hidden credits screen names its makers: devised by David Warrender, developed by Andrew Henderson, Andrew Tolmie, Wayne Connolly and Michael Topic | code |

## Sources

[sources.md](https://wiki.jamtronix.com/vt-5/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
