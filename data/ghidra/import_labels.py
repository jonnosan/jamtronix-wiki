# Import a device folder's ghidra-labels.csv into the open Ghidra program.
# @category jtx-undocumented-midi-details
# @runtime Jython
#
# Run it from Ghidra's Script Manager (Jython or PyGhidra) with the program already loaded as the folder's
# "Ghidra quick start" (J rows) says: right language, base address and memory blocks. It asks for the CSV file.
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
        return currentProgram.getAddressFactory().getAddress(space + "::" + off.lower().replace("0x", ""))
    return toAddr(int(text, 16))


def main():
    f = askFile("ghidra-labels.csv", "Import")
    made = skipped = 0
    with open(f.getAbsolutePath()) as fh:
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
