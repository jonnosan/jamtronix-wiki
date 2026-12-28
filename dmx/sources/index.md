# DMX: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Oberheim, DMX service manual | March 1982 | [polynominal.com](https://polynominal.com/repair/oberheim-dmx/oberheim-dmx-service-manual.pdf) | specifications, improvements and ECOs, software history and version display, theory of operation, I/O ports, cassette and sync formats, the diagnostic EPROM's tests, connectors |
| D2 | Oberheim, DMX owner's manual | third edition, June 1982 | [Internet Archive](https://archive.org/details/JL11362) | panel and modes (cited; the cassette keys not restated) |
| D3 | Oberheim, DMX Revision 4 owner's manual addendum, DMX MIDI / Memory Expansion | Revision 4; scan dated 1986 | [Electrongate](https://www.electrongate.com/dmxfiles/DMX_MIDI_addendum.pdf); [Internet Archive](https://archive.org/details/JL10288) | MIDI, edit parameters 0–23, Revision 3 and 4 changes, power-on ERASE, data and RAM checks, dumps, cassette formats, the interface guide |
| D4 | Oberheim, DMX schematics | 1981–1983 | [Electrongate's Oberheim drawings](https://www.electrongate.com/obfiles/index.html) | processor, switch and voice boards (cited, not read in full) |

Facts are paraphrased from these documents, not quoted. The service manual and addendum have text layers; nothing
needed OCR.

## Firmware builds read

None.

## Tools

None.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME's DMX driver](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/dmx.cpp) | by m1macrophage: emulation of the early DMX, with the voice cards' circuits, the memory and I/O map, ROM sets 1.00, 2.21 and the debug EPROM |
| A2 | [Electrongate, The DMX Files](https://www.electrongate.com/dmxfiles/index.html) | repairs, replacement voice cards, the MRAM board, a MIDI retrofit board, voice card modification notes |
| A3 | [Electrongate DMX FAQ](https://www.electrongate.com/dmxfiles/dmxfiles_faq.html) | battery, sample coding and EPROM types, the power-on ERASE |
| A4 | [Electrongate, DMX and DX compared](https://www.electrongate.com/dmxfiles/comparison.html) | the two machines' differences and hardware configurations |
| A5 | [Electrongate, DMX MIDI upgrade](https://www.electrongate.com/dmxfiles/dmxmidiupgrade.html) | the third-party MIDI board and what it sends and receives |
| A6 | [Electrongate, MRAM board](https://www.electrongate.com/dmxfiles/mram.html) | battery RAM replacement |
| A7 | [Electrongate, DMX voice cards](https://www.electrongate.com/dmxfiles/dmxcards.html) | modifying the 1554 voice cards; component values used by MAME |
| A8 | [Electrongate, 1554E voice board](https://www.electrongate.com/dmxfiles/dmx1554e.html) | replacement voice cards taking two samples |
| A9 | [Kenton DMX MIDI interface manual, manualsdir.com](https://www.manualsdir.com/manuals/697116/kenton-dmx-oberheim.html) | Kenton's MIDI retrofit: defaults, clock modes, set-up button |
| A10 | [Wikipedia: Oberheim DMX](https://en.wikipedia.org/wiki/Oberheim_DMX) | history, the DX and DXa, sample coding, release year |
| A11 | [Vintage Synth Explorer: Oberheim DMX](https://vintagesynth.com/oberheim/dmx) | overview |
| A12 | [GForce Software, Oberheim DMX](https://www.gforcesoftware.com/products/oberheim-dmx/) | a software recreation |
| A13 | [Electronics & Music Maker: Oberheim DX](https://www.muzines.co.uk/articles/oberheim-dx/6156) | review of the DX, the DMX's cut-down sibling |
| A14 | [Electronic Soundmaker: Oberheim vs Drumulator](https://www.muzines.co.uk/articles/oberheim-vs-drumulator/3222) | the DX compared with the E-mu Drumulator |
| A15 | [antoniograzioli/VintageEmulatorStudio](https://github.com/antoniograzioli/VintageEmulatorStudio) | Vintage Emulator Studio: a plug-in and app that embeds a patched MAME 0.289 and lists the DMX among its machines (bring your own ROMs) |
