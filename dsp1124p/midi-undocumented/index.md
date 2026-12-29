# Behringer Feedback Destroyer Pro DSP1124P: undocumented MIDI

## Summary

Little: the 1.4 firmware handles the documented controllers and program changes and one SysEx message, the bulk
dump. **The DSP1000P's undocumented SysEx set is not here**: Behringer's ID `00 20 32` appears nowhere in the code,
and nothing answers an identify, meter, state or dump request ([DSP1000P](https://wiki.jamtronix.com/dsp1000p/midi-undocumented/index.md)). Nothing
reads the panel or presses a key, so there is no remote panel. Behringer's PC editor talked to the unit both ways
(documented), so it can only have used the controllers, program changes and dumps below (inferred).

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | `F0` … `F7`, the bulk dump | the only SysEx handled; on receipt the code checks one header byte, which must be `03`, and then unpacks 145 blocks (`0x91`), 8 bytes into 7; Behringer's ID is not checked or sent | code |
| X2 | Controllers outside 10–19 | ignored: no undocumented controller | code |
| X3 | Clock `F8` | referenced in the receive code but does nothing | code |

## How it was found

By reading the 1.4 firmware: the serial interrupt at `0x1B5A` and the message dispatch at `0x1185`
([Ghidra quick start](https://wiki.jamtronix.com/dsp1124p/boot-and-firmware/index.md#ghidra-quick-start)).

## Open questions

| ID | Question |
|---|---|
| Q1 | The dump's layout byte by byte, and where the `03` sits in its header |
| Q2 | Whether the automatic filters' settings sent in controller mode 4 use CCs 10–19 or other numbers |
