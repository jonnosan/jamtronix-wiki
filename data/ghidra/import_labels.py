# Import a device folder's ghidra-labels.csv into the open Ghidra program.
# @category jtx-undocumented-midi-details
# @runtime PyGhidra
#
# Python 3 under PyGhidra (Ghidra 11.3 and later): start Ghidra with support/pyghidraRun, load the program as the
# folder's "Ghidra quick start" (J rows) says (language, base address, memory blocks), then run this from the Script
# Manager; it asks for the CSV. Headless: support/pyghidraRun -H PROJECT_DIR PROJECT -import IMAGE -processor LANG
# -scriptPath DIR -postScript import_labels.py LABELS.csv  (the CSV path as the script's argument). It also runs under the Jython
# extension if you have that installed: change the @runtime line to Jython.
#
# CSV columns: address,name,kind,note
#   address  hex, with or without 0x; "space::addr" for an overlay or other address space
#   name     a label name: letters, digits and underscores
#   kind     function (disassemble and make a function), table, data, ram or io (a label only)
#   note     one line, put on the address as a plate comment (functions) or an end-of-line comment
# Lines starting with # are skipped. Existing functions and labels are kept; the CSV's name is added as primary.

import csv

from ghidra.app.cmd.disassemble import DisassembleCommand
from ghidra.program.model.listing import CodeUnit
from ghidra.program.model.symbol import SourceType

KINDS = ("function", "table", "data", "ram", "io")


def parse_address(text):
    text = text.strip()
    if "::" in text:
        space, off = text.split("::", 1)
        # the CSV writes space::addr; Ghidra's AddressFactory wants one colon
        return currentProgram.getAddressFactory().getAddress(space + ":" + off.lower().replace("0x", ""))
    return toAddr(int(text, 16))


def main():
    args = getScriptArgs()
    path = args[0] if args else askFile("Labels CSV", "Import").getAbsolutePath()
    made = skipped = 0
    with open(path) as fh:
        rows = [r for r in csv.reader(fh) if r and not r[0].startswith("#")]
    if rows and rows[0][0].strip().lower() == "address":
        rows = rows[1:]
    st = currentProgram.getSymbolTable()
    listing = currentProgram.getListing()
    for r in rows:
        r = (r + ["", "", "", ""])[:4]
        addr_s, name, kind, note = [x.strip() for x in r]
        try:
            addr = parse_address(addr_s)
        except Exception:
            addr = None
        if addr is None or kind not in KINDS or not name:
            print("skipped: %s" % ",".join(r))
            skipped += 1
            continue
        if kind == "function":
            if listing.getInstructionAt(addr) is None:
                DisassembleCommand(addr, None, True).applyTo(currentProgram, monitor)
            fn = getFunctionAt(addr)
            if fn is None:
                fn = createFunction(addr, name)
            if fn is not None:
                fn.setName(name, SourceType.USER_DEFINED)
            if note:
                listing.setComment(addr, CodeUnit.PLATE_COMMENT, note)
        else:
            sym = st.createLabel(addr, name, SourceType.USER_DEFINED)
            sym.setPrimary()
            if note:
                listing.setComment(addr, CodeUnit.EOL_COMMENT, note)
        made += 1
    print("imported %d labels, skipped %d" % (made, skipped))


main()
