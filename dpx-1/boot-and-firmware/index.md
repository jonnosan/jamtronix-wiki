# Oberheim DPX-1: boot and firmware

## Firmware images

The whole program is in two 28-pin EPROMs; there is no loader. Versions, from the service manual's engineering change
orders (ECOs) and the 2.1/2.2 addendum:

| ID | Version | What changed | Kit, ECO | Tag |
|---|---|---|---|---|
| V1 | 1.0 | first release; EPROMs "DPX 1.0 H" and "DPX 1.0 L" | — | documented |
| V2 | 1.1 | update | kit 770106 | documented |
| V3 | 1.3 | fixes and three new features (described in addendum 950083, not seen) | ECO 1108, kit 770109 | documented |
| V4 | 1.4 | fixes to 1.3 | ECO 1113 | documented |
| V5 | 1.5 | named in ECO 1117 as one a unit may run before 2.2 | — | documented |
| V6 | 2.1 | Akai S900 disks, HDX-20 hard disk, filter brightness, a larger sample dump implementation | — | documented |
| V7 | 2.2 | CD-ROM interface, individual voice outputs, disk writing, MIDI echo, transposes, S900 improvements, fixes | ECO 1117 (22 Jan 1988), kit 770114 | documented |

The addendum says 2.1 includes much of 1.3, 1.4 and 1.5, so a unit updated from 1.0 or 1.1 gets all of it new
(documented).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | At switch-on the drives are tried, the 3.5" first, then the 5.25"; with neither holding a disk the display shows `nd` | documented |
| B2 | With no disk loaded, **patch 01 plays a sawtooth from ROM and 02–04 sine waves**: Oberheim's own test of the outputs after an upgrade | documented ([service manual](https://audiopro.r-massive.com/Oberheim/DPX/Oberheim%20DPX-1%20Service%20Manual.pdf)) |
| B3 | Volume (CC 7) starts at full from 2.2 | documented |
| B4 | The software version is shown under EXTENDED FUNCTIONS | documented |
| B5 | No power-on key combination is documented or reported | documented; reported (none in [Sound On Sound](https://www.muzines.co.uk/articles/oberheim-dpx1-sample-player/2478) or the owners' pages) |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Swap both EPROMs, H in U413 and L in U310; meant for an authorised service centre, and installing it yourself voided the warranty | documented |
| U2 | Going to 2.2 from anything but 2.1 (that is, from 1.x) also needs a jumper by C409 moved | documented (ECO 1117) |
| U3 | 2.1 or 2.2 must be in before the CD-ROM / voice outputs kit; the earliest units also need a 13-conductor cable added to the analogue board (kit 770107) | documented |
| U4 | No third-party firmware is known | reported (none found) |

## Open questions

| ID | Question |
|---|---|
| Q1 | The EPROM size of each version, and what the C409 jumper selects |
| Q2 | How the unit tells the HDX-20 and the CD-ROM drive apart from a floppy |
| Q3 | What 1.5 changed |
