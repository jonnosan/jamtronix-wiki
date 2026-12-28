# About the jamtronix wiki

Starting points for custom firmware on vintage synths, drum machines, samplers and effects. For each device the site
records its CPU and the tools that read and build code for it, where its program lives, how an update gets in, which
emulators run it, what can harm it or its data while you work, and what it does over MIDI beyond what its maker
documented: remote front panels, disk and memory commands, diagnostics, test modes and boot loaders. Most of it was
found by reading a device's firmware and trying the results on a real unit. It is here so that other owners, tool
writers and firmware authors don't have to repeat the work; [Starting a firmware project](https://wiki.jamtronix.com/topics/starting-a-firmware-project/)
is the way in.

## Where it comes from

Every page is generated from the GitHub repository
**[jonnosan/jtx-undocumented-midi-details](https://github.com/jonnosan/jtx-undocumented-midi-details)**, where the
findings are kept as Markdown, one folder per device. Nothing is edited on the site itself: a change merged in the
repository appears here at the next build. To add a device, a finding or a correction, send a pull request or open an
issue there ([Contributing](https://wiki.jamtronix.com/contributing/)).

Each device page is also served as Markdown (`/<device>/index.md`), with a JSON device index at
[/data/devices.json](https://wiki.jamtronix.com/data/devices.json) and a summary for AI agents at [/llms.txt](https://wiki.jamtronix.com/llms.txt).

## Privacy

Visits are counted with [Cloudflare Web Analytics](https://www.cloudflare.com/web-analytics/), to see which pages are
used and where readers come from. It sets no cookies and doesn't follow you to other sites. To count a visit, your
browser loads a small script from Cloudflare and tells it the page, the page you came from, and how fast it loaded;
like any request, that shows Cloudflare your IP address. A content blocker stops it, and nothing here depends on it.

The site is hosted on GitHub Pages, and [GitHub logs visitors' IP addresses](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages#data-collection)
for security. There are no accounts, forms or adverts here.

## Provenance

Every fact carries one of these tags, in a table column or in brackets after the sentence:

| ID | Tag | Meaning |
|---|---|---|
| P1 | **documented** | stated by the maker in a named document (see the device's `sources.md`) |
| P2 | **code** | read from the firmware; an address is given where it helps (addresses are for the build named in the device's README) |
| P3 | **measured** | tried on a real unit, always with the date, written right after the tag: `measured 15 Dec 2026`, `measured 11–17 Dec 2026` or `measured 11 and 17 Dec 2026`; any detail follows in brackets. Analysis of files or images is **code**, not measured |
| P4 | **inferred** | our conclusion from the above, not checked directly |
| P5 | **reported** | someone else's finding (a forum, another project), cited with a direct link to it |

"Measured" is the one that says a message has actually been sent to a unit. Code-read findings are usually right
about *what* a handler does and less reliable about *what it is for*.

## What is never here

- **No firmware images**, stock or decoded, and no factory samples or presets. Where we read an image we give its
  version, size and SHA-256 so you can check your own copy, and a link only when the file came from the maker.
- **No manual text.** Manufacturers' documents are cited, and their facts restated in our own tables and words.
- Nothing about any one owner's unit beyond what it showed us (no serial numbers).

## How this is made

The research is done in Jonno's home studio: firmware read in Ghidra, findings tried on the studio's own units over
MIDI. The reverse engineering and the writing are done by Claude (Anthropic's AI model) working in Claude Code
sessions, directed by Jonno. Treat untagged or "inferred" claims accordingly. Corrections and additions are welcome, as issues or pull requests:
see [CONTRIBUTING.md](https://wiki.jamtronix.com/contributing/index.md).

## Contributors

Everyone who has worked on this repo, with the devices they worked on. Contributors from pull requests are credited in
each device's `sources.md` too.

| ID | Contributor | Devices |
|---|---|---|
| K1 | Jonno ([jonnosan](https://github.com/jonnosan)) | all: owns the units, runs the tests on them, directs the research |
| K2 | Claude (Anthropic's AI model), in Claude Code sessions | all: firmware reading, the write-ups and the tools (see [How this is made](#how-this-is-made)) |

## License

[CC0 1.0](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/LICENSE): no rights reserved. Use any of it for anything.
