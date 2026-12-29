# Korg opsix: undocumented MIDI (and the network API)

Everything OS 3.1.2 accepts that no Korg document describes. The largest part is not MIDI at all: the USB port is
also a network link, and the synth serves a full remote-control API on it. **Nothing here has been tried on a
unit.**

## Summary

- **A network API on TCP 50000** carries everything Korg's System Updater and Sound Librarian do: Protocol Buffers
  RPC over ZeroMQ, with an event publisher on 50001 [code].
- **Its schema is in the program** as compiled-in descriptors, so it rebuilds exactly: 216 `.proto` files in package
  `KorgProtocolMessage` (plus [rpcz](https://github.com/thesamet/rpcz)'s own header) [code].
- **Any parameter by name**: `ObjectService.GetValue` / `SetValue` take an object path such as
  `|Current Performance|Object|Tracks|0|Object|Program|Patches|0|Object|Voice|Oscillator|OPE1|Output Level`.
  Over MIDI only 22 parameters are reachable [code; inferred].
- **Notes and raw MIDI** can be sent through the API (`EventService`) [code].
- **No authentication** is visible [code].
- **One undocumented SysEx family**, a factory-test message accepted only while the factory test page is up [code].

## Messages

### Network services

The server binds the rpcz request/reply socket on `tcp://*:50000` (every interface, so the USB network too) and a
ZeroMQ PUB socket on `tcp://*:50001`. The port is the program's second argument; 50000 is the default [code:
`main` at `0x004e8b40`, server at `0x00758060`]. Bonjour advertises the service as `_korg-synth._tcp` [code:
`0x0098a050`; also reported by [peterswimm/korg-cm3-research](https://github.com/peterswimm/korg-cm3-research)].

| ID | Service | Methods | Notable methods | Tag |
|---|---|---|---|---|
| N1 | `ClientService` | 7 | IdentifyServer (API name and version, product, model, version, unique system id, architecture), Add, Remove, SetDateTime, Ping, Quit, Checkpoint | code |
| N2 | `EventService` | 3 | NoteOn, NoteOff, RawMidiMessage | code |
| N3 | `ObjectService` | 36 | GetValue, SetValue, SetValueByRelativeSteps, GetChildObject, GetNumChildren, GetParameterDescriptor, Read/WriteToFile, Read/WriteToBuffer, WriteToDatabase, DebugString, GetModulatedValuesAndSources | code |
| N4 | `ParameterDescriptorService` | 12 | value ↔ text, valid values, clip, storage conversion | code |
| N5 | `FileSystemService` | 14 | GetFileList, ReadFile, WriteFile, DeleteFile, StartSystemUpdate, Get/SetCalibrationData, free space | code |
| N6 | `SoundLibraryService` | 45 | views, search and sort, import and export, tags, delete, duplicate | code |
| N7 | `UndoService` | 7 | undo, redo, transactions | code |
| N8 | `LicenseManagerService` | 15 | feature authorisation with its own challenge | code |
| N9 | `ProductService` (`KorgProtocolMessage.Operator6`) | 10 | SetFilterType, SetEffectType, virtual patch and motion destinations, Randomize | code |

| ID | Item | Value | Tag |
|---|---|---|---|
| N10 | Request framing | an `rpcz.rpc_request_header` {event_id, deadline, service, method} then the request message; the reply has a status (`OK`, `APPLICATION_ERROR`, `NO_SUCH_SERVICE`, `NO_SUCH_METHOD`, `INVALID_MESSAGE` …) | code |
| N11 | Object addressing | `ObjectPath` is either a numeric id (from `GetID`) or a path string; values are a tagged union (null, int, int64, float, string, uuid) | code |
| N12 | Paths | 102 paths are spelt out in the program (performance, tracks, program, patches, voice, oscillator `OPE1`–`OPE6`, filter, sequencer, effects, `Main Output\|Volume`, meters); the rest are reached by walking `GetChildObject` | code |
| N13 | Clients | `ClientService.Add` increments a client count and returns the next 16-bit id; a product hook could refuse and by default accepts; no other request carries a client id | code (`0x00920030`); whether the opsix keeps the default hook: inferred |

Calls that change stored state or the system (StartSystemUpdate, SetCalibrationData, WriteFile, DeleteFile,
RebuildDatabase, the LicenseManager writers, Quit) are best left alone until the read-only calls have been tried.

### SysEx

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | `F0 42 22 <21-bit value in 3 bytes> 06 … F7` | factory test: the 21-bit value must equal the opsix's own product code; a valid message runs the factory-test action. Handled only while the factory test page is up | code (`0x005ead90`) |
| X2 | `… 03 11 <lo> <hi>` inside the X1 frame | **sets or triggers a test target, looked up by id, with a 16-bit value**; accepted only in the KIS Test sub-mode (start-up mode 2). The table of target ids was not listed | code (`0x005eb060`) |
| X3 | `… 07 <4 bytes>` inside the X1 frame | passes a 32-bit value to a test target down a second path; KIS Test sub-mode only. Neither X2 nor X3 has been sent to a unit | code |

What X1–X3 do inside the test page has not been read.

## How it was found

- Korg's System Updater manual says the updater talks to the opsix over a USB network on TCP 50000/50001 with
  Bonjour [documented]. The updater and the librarian (macOS builds, unpacked, not installed) both contain
  `KorgProtocolMessage` types and `_korg-synth._tcp` [code].
- Every protoc-generated C++ file keeps its `.proto` as a serialized `FileDescriptorProto`. Each begins with field 1,
  the file name ending in `.proto`; from there the wire format can be walked until a field that cannot belong to a
  `FileDescriptorProto`, and the slice parsed. All 216 files from `Operator6` load into one descriptor pool with
  every import and every field type resolving, which a wrong slice would not survive. Anyone with the OS file can
  repeat this with the [protobuf](https://github.com/protocolbuffers/protobuf) library; the rebuilt files are not
  published here because they are Korg's interface definitions.
- In Ghidra (AArch64): `main` gives the default port 50000; the server set-up gives the PUB socket (type 1) on
  port+1 with linger 0 and IPv6 on, then the service objects and the request socket. The program is stripped, but
  C++ type names survive in its RTTI, so methods were found through their typeinfo: a lambda's typeinfo leads to its
  `std::function` manager, which leads to the method that created it (this is how both `HandleSysExMessage` methods
  were found), and a class's vtable lists its virtual methods in declaration order (this is how
  `ClientServiceImpl` was read).

## Open questions

| ID | Question |
|---|---|
| Q1 | Does the API answer from a Linux host (`cdc_ncm`), and how does `usb0` get its address (the opsix asks for DHCP)? |
| Q2 | Whether the opsix's product class keeps the default client-accept hook (N13) |
| Q3 | Which test targets the ids in X2 and X3 reach, and what each does with its value |
| Q4 | What the 50001 publisher sends, and when |
