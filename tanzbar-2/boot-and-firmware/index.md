# MFB Tanzbär 2: boot and firmware

## Firmware images

None is held here, and none was read. MFB posted its updates on mfberlin.de as a tools package (the Bootloader and
Sample Transfer tools with the OS files); that site is gone, so the maker's file can survive only in a web-archive copy of it; whether one does was not checked.
The maker's package was `wp-content/sysex/tanzbaer2_tools.zip` on mfberlin.de (reported).

| ID | Build | Where | Tag |
|---|---|---|---|
| V1 | OS 1.03 | the newest when the manuals were made (Dec 2018) | documented (both editions, p. 25) |
| V2 | OS 1.07 | in MFB's last tools package | reported ([Gearspace, Tanzbar 2 thread](https://gearspace.com/threads/tanzbar-2.1214164/page-14)) |
| V3 | OS 1.08b | in the same package; the "b" marks a beta. Some owners report lost patterns on it and a return to 1.07, others no trouble | reported ([Gearspace, Tanzbar 2 thread](https://gearspace.com/threads/tanzbar-2.1214164/page-14)) |

The unit shows its OS version on the display after an update (documented); where else it shows it is not stated.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | Manual Mode (not Step Mode) is the factory setting; the state after power-on is not stated, Manual-Trigger mode (MAN TRG/RECORD light green) is likely | documented; power-on state inferred |
| B2 | the clock and note-send settings confirmed with Select are kept through power-off; those confirmed with Shift held last only until power-off | documented |

### Power-on keys

| ID | Keys held at power-on | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **DATA3 + DATA4** (keys), by the English edition; **DATA1 + DATA2** (the encoders, pressed), by the German edition | the update loader: the display says the unit can be updated, and it waits for the Bootloader tool's `.syx` at MIDI In | not stated | documented ([EN manual](https://www.allfordj.ru/upload/iblock/fc5/rukovodstvo_polzovatelya_mfb_tanzbar_2.pdf), [DE manual](https://cdn.korn.eu/documents/product/265803_m.pdf), p. 25); which pair is right is not known |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | download MFB's Bootloader tool and the OS `.syx`; connect a MIDI interface to MIDI In (USB will not do) | documented |
| U2 | start the unit in the loader (K1), pick the interface and the `.syx` in the tool, start | documented |
| U3 | the tool, the display and the red step lights, filling left to right, show progress; the display then says done; switch off and on, and the new version shows | documented |
| U4 | one owner who sent the file with a generic SysEx tool, not MFB's Bootloader, was left stuck in bootloader mode; owners advise MFB's tool and a DIN MIDI interface | reported ([Gearspace, Tanzbar 2 thread](https://gearspace.com/threads/tanzbar-2.1214164/page-14)) |
| U5 | that the loader is kept apart from the OS (since a unit that failed an update still entered it) | inferred |

## Open questions

| ID | Question |
|---|---|
| Q1 | Which key pair opens the loader: DATA3 + DATA4 (EN) or DATA1 + DATA2 pressed (DE); perhaps both, or it changed between OS versions |
| Q2 | Whether a 1.05 was released (named in owners' reports, not confirmed by us) |
| Q3 | How a unit stuck in the loader is recovered, and why a generic SysEx tool fails: pacing, the frame, or a reply the tool must wait for |
| Q4 | The controller: a photo of the main board would settle it |
| Q5 | The OS file's frame and checksum, for a firmware read once a maker's copy is fetched |
