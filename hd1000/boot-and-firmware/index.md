# Ibanez HD1000: boot and firmware

No firmware has been read. This page says where the program is and why it stays there.

## Firmware images

| ID | Item | Value | Tag |
|---|---|---|---|
| F1 | Where the program is | in the 2 KB mask ROM inside the CPU, a NEC µPD7502 marked `D7502G 107`. No separate ROM or EPROM was seen on the board | measured 24 Dec 2026 (the chips); inferred (that the program is there) |
| F2 | What it does | probably the display, buttons and mode logic only. The manual gives the audio work to the other of its two processors, most likely the gate array, which has no program | documented (the split); inferred (which chip is which) |
| F3 | Reading it out | no non-destructive way found. NEC's data sheet shows no ROM read-out mode, test pin or external program bus for this part, and lists no EPROM version of it. We found no published dump, and no reader for the µPD7500 family | reported ([NEC 1987 data book](https://ftp.mirrorservice.org/sites/www.bitsavers.org/components/nec/_dataBooks/1987_Microcomputer_Products_Vol_1.pdf), from p. 3-59); inferred |
| F4 | Development tools | NEC's emulator for the family was the EVAKIT-7500B with an EV7514 add-on board, and its system evaluation board the SE-7514A; the evaluation chip µPD7500H runs from external program memory. They were NEC's customers' tools, not a field route | documented ([NEC 1987 data book](https://ftp.mirrorservice.org/sites/www.bitsavers.org/components/nec/_dataBooks/1987_Microcomputer_Products_Vol_1.pdf): the tool selection guide and the µPD7500H) |
| F5 | Emulation | MAME has no µPD7500-family core: its Roland JX-8P driver leaves the µPD7537 display CPU commented out and that chip's ROM undumped | reported ([MAME's JX-8P driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jx8p.cpp)) |

## Boot sequence

The CPU starts at program address `000H` on a high level at RESET [documented: [NEC 1987 data book](https://ftp.mirrorservice.org/sites/www.bitsavers.org/components/nec/_dataBooks/1987_Microcomputer_Products_Vol_1.pdf)]; what the program does then is not known. The manual describes no power-on key combination and no test mode [documented].

## Firmware update

None. The program is mask ROM in a soldered chip, and the unit has no data connection of any kind [inferred].

## Open questions

| ID | Question |
|---|---|
| Q1 | Does the CPU do anything in the pitch shifter, or only the panel and display? |
| Q2 | Which mode does the unit start in, and does any button held at power-on do something? |
