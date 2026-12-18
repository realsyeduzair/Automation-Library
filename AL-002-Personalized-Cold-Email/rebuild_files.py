#!/usr/bin/env python3
"""Rebuild the AL-002 workflow, spreadsheet and manual from the supplied parts."""
from pathlib import Path
from base64 import b64decode
from hashlib import sha256
import json
root = Path(__file__).resolve().parent
sources = root / "source"
workflow = "".join((sources / ("workflow.part%d.txt" % i)).read_text(encoding="utf-8") for i in (1, 2)).encode("utf-8")
sheet = b64decode("".join((sources / ("lead-sheet.part%d.txt" % i)).read_text(encoding="ascii") for i in (1, 2)), validate=True)
manual = b64decode((sources / "manual.base64.txt").read_text(encoding="ascii"), validate=True)
files = [("AL-002-workflow.json", workflow, "9815d726fefd2a7596496152b0beb843902a392b63f86faf925a84e2499a6de3"), ("AL-002-Lead-Sheet.xlsx", sheet, "314e8b004490671f97197cc62db1c484041006313f3921624855948733dabc31"), ("AL-002-User-Manual.pdf", manual, "34dcf8d84d164d3a05dbee0f6123ac3123710891797d041b56d90c8008e0f7d0")]
json.loads(workflow)
for name, data, expected in files:
    if sha256(data).hexdigest() != expected:
        raise SystemExit("Integrity check failed for " + name)
    (root / name).write_bytes(data)
    print("Created " + name)
