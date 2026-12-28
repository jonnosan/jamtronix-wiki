# MOTU 828 (2024, USB-C): undocumented MIDI

## Summary

The firmware carries a host **SysEx "property" get/set** control surface — a key/index/value datastore, the same idea
as MOTU's AVB Web/OSC control model — reached over the USB connection. It is present in the strings but was **not
fully decoded**: the command byte table needs the Cortex-A15 application disassembled, which this initial pass did not
do. Whether any of it is reachable over the 5-pin DIN ports, as opposed to USB, is not known. Nothing was sent to a
unit. [code (what was located); not yet traced (the protocol)]

## Messages

None fully decoded. What was located in the strings:

| ID | Thing | What it looks like | Tag |
|---|---|---|---|
| U1 | SysEx property set | "INFO: Got SysEx Property Set (key: %u, idx: %u len: %u)", "DoSetProperty", "DoDecode" — a key/index/value write | code |
| U2 | SysEx property errors | "unexpected host sysex request: %02x", "Malformed length field in sysex property set" — a request byte and a length-checked frame | code |
| U3 | Patch apply | "INFO: Applying Patch" — a property write that reconfigures routing/mix | code |
| U4 | Framing | `F0 00 00 3B 00 01 <req> … F7`; `<req>` is direction × 64 + id: `00` SetProperty, `01` probe (answered `41`), `02` enable reporting; values 7-bit packed | reported ([esazhin/motu-828-mixer](https://github.com/esazhin/motu-828-mixer/blob/main/PROTOCOL-SPEC.md)), firmware 1.1.8 |
| U5 | After enable | the unit sends every property (about 5,970 messages, about 80 KB) in one burst, then each change as it happens | reported ([esazhin/motu-828-mixer](https://github.com/esazhin/motu-828-mixer/blob/main/PROTOCOL-SPEC.md)) |
| U6 | Port | the second USB MIDI port ("828 COM") carries it; the first ("828 MIDI", the DIN jack) ignores control messages | reported ([esazhin/motu-828-mixer](https://github.com/esazhin/motu-828-mixer/blob/main/PROTOCOL-SPEC.md)) |

The command byte values, the key/index numbering and the reply format were not extracted.

## How it was found

In the carved payload's string sections: the property-set log lines, the decode and apply routines, and the malformed
-frame error. The handlers themselves (in `.text`, Cortex-A15 ARMv7-A) were not disassembled. [code]

## Open questions

| ID | Question |
|---|---|
| Q1 | The SysEx "property" command bytes, the key/index numbering, the value encoding and the reply format |
| Q2 | Whether the control surface is USB-only, or also reachable over the DIN MIDI ports |
| Q3 | Whether the display can be read or a key injected over MIDI/USB (a colour-LCD framebuffer or text dump was not found) |
| Q4 | Anything the unit answers on real hardware (nothing was tried) |
