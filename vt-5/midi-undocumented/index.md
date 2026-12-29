# Fairlight Voicetracker VT-5: undocumented MIDI

## Summary

None: rev 8.0's code has no SysEx of any kind, so there is no dump, remote panel or identity reply to find. What it
does with MIDI is below.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | SysEx | none: no compare with `F0`, `F7` or `F8`–`FF` anywhere in the code | code |
| U2 | MIDI In | read under interrupt into a 128-byte ring when MIDI input is switched on (Utilities page 4.3), else read and dropped; on one channel or omni, its notes play the engine in place of the tracker | code |
| U3 | MIDI Out | queued in RAM: note on with velocity, up to seven harmony notes, pitch bend (with a centre reset), program change (an external voice patch), and three controllers for amplitude, brightness and purity on user-set numbers (page 0.3); a MIDI Throttle limits the rate; footswitches can send MIDI Halt and retrigger notes | code |

## How it was found

Nothing was read or sent. A read of the rev 8.0 images would give the MIDI parser and transmitter: the controller
numbers for amplitude and timbre, what MIDI In accepts, and whether there is any SysEx (inferred).

## Open questions

| ID | Question |
|---|---|
| Q2 | How the received notes map to harmony and the CV outputs (the routine that empties the ring was not traced) |
