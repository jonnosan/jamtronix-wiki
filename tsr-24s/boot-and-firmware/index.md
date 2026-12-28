# DigiTech TSR-24 and TSR-24S: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Program EPROMs | main board; count, size and sockets not found | TSR-24 builds before 2.00 (numbers not found); 2.00 on the TSR-24S and as the TSR-24 upgrade | documented (2.00); reported ([tube-tester.com](https://www.tube-tester.com/sites/gsp2101/sites/gsp2101upgrade.htm)) |

DigiTech never published an image. The 2.00 EPROMs shipped with the PPC-200 card gave the card its name.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the version shows on the display at power-on; a suffix marks the 20 MHz clock, none means 10 MHz; with the card fitted a screen says the PPC is installed | reported ([tube-tester.com](https://www.tube-tester.com/sites/tsr24/tsr24-main.htm)) |
| B2 | an optional sales banner can show at power-on until a key is pressed; set in the Utility menu | documented |
| B3 | a weak lithium cell shows as lost programs at power-off or garbled characters; below about 2.7 V it should be changed | reported ([tube-tester.com](https://www.tube-tester.com/sites/tsr24/tsr24-main.htm)) |
| B4 | a display of 888 with level LEDs stuck is reported to be a power-supply solder fault, followed by a hard reset once mended | reported ([tube-tester.com](https://www.tube-tester.com/sites/tsr24/tsr24-main.htm)) |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **Access 1** held at power-on until an asterisk shows by the DigiTech logo; release, then press **Program +** | "Resetting": a hard reset | yes: user programs and algorithms | reported ([tube-tester.com](https://www.tube-tester.com/sites/tsr24/tsr24-main.htm)) |

Not at power-on: Utility, Access 1 restores the factory programs, then optionally the global controller links
(documented).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | TSR-24 owners got 2.00 on EPROMs with the PPC-200 card; installing 2.00 needs a hard reset | reported ([tube-tester.com](https://www.tube-tester.com/sites/gsp2101/sites/gsp2101upgrade.htm), [TSR-24 page](https://www.tube-tester.com/sites/tsr24/tsr24-main.htm)) |
| U2 | the 20 MHz upgrade needs 2.00 first, and a hard reset; it speeds program changes, the display, controller response, booting and the compiling of algorithms | reported ([tube-tester.com](https://www.tube-tester.com/sites/tsr24/tsr24-main.htm)) |
| U3 | no loader over MIDI is documented or reported; a new program means new EPROMs | inferred |
| U4 | back up with a bulk dump before any change: the hard reset clears memory | documented (bulk dump); reported (reset) |

## Open questions

| ID | Question |
|---|---|
| Q1 | The host CPU, the EPROMs' count and size, and whether they are socketed |
| Q2 | The TSR-24's versions before 2.00, and what the 20 MHz upgrade changes on the board (a crystal, the CPU, or both) |
| Q3 | Whether a TSR-24S can run a GSP 2101 build, since the engine is reported to be shared |
| Q4 | How the host loads the S-DISC with a compiled algorithm |
