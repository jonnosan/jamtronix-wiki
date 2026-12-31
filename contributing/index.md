# Contributing

Everything here lives in one GitHub repository:
**[jonnosan/jtx-undocumented-midi-details](https://github.com/jonnosan/jtx-undocumented-midi-details)**. Send pull
requests there, and open [issues](https://github.com/jonnosan/jtx-undocumented-midi-details/issues) there; the
[website](https://wiki.jamtronix.com) is built from it, so a change merged there shows up on the site.

An agent sent to submit a project: [AGENTS.md](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/AGENTS.md) is the short route through this page.

Pull requests are welcome for:

| ID | Kind | What it is |
|---|---|---|
| W1 | **A new device** | a folder for a device that isn't here yet, laid out like [`TEMPLATE/`](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/README.md) |
| W2 | **Additions** | new findings for a device that is here: another firmware version, an undocumented message, a memory map, more of its menu map |
| W3 | **Corrections** | a fact here that is wrong, with the evidence that shows it |
| W4 | **A firmware project** | better sent to [altstrument](https://altstrument.org) and [Lapin/awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware), which the device pages link (`site/directories.toml`); a line in `[patched-firmware]` (`site/capabilities.toml`) is accepted too. What the project found about the device itself is W1 or W2 |

An [issue](https://github.com/jonnosan/jtx-undocumented-midi-details/issues/new) is fine too, if you'd rather report something and leave the writing to us.

## What a pull request needs

| ID | Item | Detail |
|---|---|---|
| N1 | **The template's shape** | `python3 new_device.py SLUG --maker … --model … --kind … --form …` starts one, with every entry below and a TODO wherever something is to be filled in (check.py refuses a TODO left). A new device folder has the template's files, with the template's headings in its order, a `menu-map.md` included. A row for it in the top-level README's device table and menu-map table, a line in [`site/devices.toml`](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/site/devices.toml) giving its kind and form, and an entry in [`site/processors.toml`](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/site/processors.toml): its CPU and its DSP or sound chip (family, part, the `hardware.md` row IDs that give them, and an `[emulators]` key for each chip; family `Not identified` where nobody knows) |
| N2 | **A provenance tag on every fact** | documented / code / measured / reported / inferred, as defined in the [README](https://wiki.jamtronix.com/about/index.md#provenance). A folder of documented facts only is a fine start; tag what you have and leave the rest as open questions. In a table, each row carries its tag in a Tag column or a cell, or one line `All rows: TAG (source), unless a row says otherwise.` stands above a table whose rows share one source (check.py enforces it) |
| N3 | **Measured means tried on a real unit** | give the date right after the tag (`measured 3 Jan 2027`, or a range `measured 3–5 Jan 2027`; `check.py` refuses an undated one), and say in the device's README which firmware version the unit reported and what was tried on it (rows I3 and I4). Put the exact bytes sent and the reply seen in the page's message tables |
| N4 | **Code means read from an image you can name** | the device README's I3 row names the build, and `sources.md` gives its size and SHA-256 so others can check their copy. Addresses are for that build |
| N5 | **Reported means linked** | every mention of someone else's work links straight to it (repo, article, forum post), on every page where it comes up, not only in `sources.md` |
| N6 | **Sources** | each document you used, with its version and where to get it; each firmware build you read, by version, size and SHA-256 |
| N7 | **IDs** | every table starts with an ID column (`F1`, `M2`…), unique within its file |
| N8 | **Current understanding only** | write what is true now. When you correct something, rewrite the fact in place: no "previously", "corrected" or change notes in the text. What changed goes in the folder's `changelog.md` (N10) |
| N9 | **The checks pass** | `python3 check.py` ends `check: ok` (`python3 check.py SLUG` checks one folder, and lists what is left to do in it), and `python3 menumap.py check DEVICE` passes for each folder you touched |
| N10 | **A row in `changelog.md`** | each change to a device folder gets a row at the top of its `changelog.md`: the date, the file (and `#section`), and what changed in at most 12 words; what, not why. The wiki shows it as the device's Changes tab |
| N11 | **The firmware starter rows** | the device README has rows I9 Program storage, I10 Update path, I11 Tools to start with, I12 Hazards and I13 How a custom build gets in, as in [`TEMPLATE/README.md`](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/README.md): none empty, each with a provenance tag or "not known". The first clause of each, up to the first `;`, is shown at the top of the device's page, so keep it to 100 characters and put the detail after the `;` |
| N12 | **A block diagram** | `hardware.md`'s Block diagrams section has at least one Mermaid diagram, with the colours, key and box limits set out in [`TEMPLATE/hardware.md`](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/hardware.md#block-diagrams) (check.py refuses a page without one) |
| N13 | **A Ghidra kit, if you add one** | optional, for a folder whose firmware has been read: rows J1 to J6 under `## Ghidra quick start` in `boot-and-firmware.md`, and a labels file `ghidra-labels.csv` (or one `ghidra-labels-PART.csv` per image) with the header `address,name,kind,note`, as [`ghidra/README.md`](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md) says. Addresses and our own names only, notes of at most 80 characters; never bytes of the image |
| N14 | **A panel drawing** | highly desirable, though not required: `panel.json` in the device folder (one `panel-PART.json` per model when the folder covers more than one, e.g. `panel-bass.json`), drawn above the menu map's Panel table. Each control's box or circle, its printed label and the Panel row it belongs to; one `source` with a provenance tag for the positions (a maker's panel drawing is `documented`; your own measurement of a unit is `measured` with its date). Restate positions as numbers: never trace or embed the maker's artwork. [sr18/panel.json](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/sr18/panel.json) and [lm-1/panel.json](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/lm-1/panel.json) are examples; check.py holds it to the Panel table |
| N15 | **Interesting strings, if a firmware image was read** | a `## Interesting strings` section in `boot-and-firmware.md`, as in [`TEMPLATE/boot-and-firmware.md`](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/boot-and-firmware.md#interesting-strings): a curated table (ID, address, kind, text, what it is) of credits, build dates, loader words, menu and algorithm labels and hints of hidden modes; not a raw dump |

## What can't be accepted

| ID | Never | Why |
|---|---|---|
| X1 | firmware images, decoded images, memory dumps, factory samples or presets, SysEx dumps | they are the maker's (or the owner's) to share, not ours. Give the version, size and SHA-256 instead, and a link only when the maker published the file. `check.py` refuses binaries |
| X2 | text copied from a manual or datasheet | restate the facts in your own tables and words; a quoted phrase is still a copy |
| X3 | anything identifying a unit or a person: serial numbers, photos of labels, the name of whoever shared a dump | describe a community dump's origin generically ("an owner's dump, shared in an owners' forum") |
| X4 | plans and wishlists | findings only; open questions go in each page's "Open questions" |

## AI-assisted work

Welcome; this repo's own pages are written by Claude, directed by a person. Say so in the pull request if a model
helped, and stand behind every tag: a fact tagged `measured` must have been tried on a real unit, whoever wrote it up.

## Credit

Contributors are listed in the top-level [README](https://wiki.jamtronix.com/about/index.md#contributors), and in the `sources.md` of each device
they worked on, by GitHub handle with a link to their profile. Say in the pull request if you'd rather not be
listed.

## License

Everything here is [CC0 1.0](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/LICENSE). By opening a pull request you agree that your contribution is released under
CC0 as well.

## Checklist

Copy into the pull request description:

```
- [ ] Device(s):
- [ ] Firmware version(s) studied, and how (image read / unit tried / documents only):
- [ ] Every fact has a provenance tag; every "measured" fact has a date
- [ ] README rows I9 to I13 filled (or "not known"); a changelog.md row for each change
- [ ] New folder: rows in the README's device and menu-map tables, site/devices.toml and site/processors.toml
- [ ] No firmware, dumps, presets, samples or manual text added
- [ ] python3 check.py ends "check: ok"; python3 menumap.py check DEVICE passes
- [ ] A model helped write this: yes / no
- [ ] Credit me as (GitHub handle), or: don't list me
```
