"""Format an explicit proposal with exact, already-read disk shoulders; never save Books."""
import json
import sys
from pathlib import Path

spec = json.loads(sys.argv[1])
base = Path(__file__).parent
canonical = base / "REPAIR_20261114.md"
current = canonical.read_text()
assert ("### " + spec["section"] + " ") not in current
book = Path(spec["book"]).resolve()
assert book.is_relative_to(base.parents[4] / "books")
paragraphs = book.read_text().split("\n\n")


def shoulder(key):
    found = [p for p in paragraphs if p.startswith(spec[key])]
    assert len(found) == 1, (key, len(found))
    value = found[0]
    index = paragraphs.index(value)
    if index + 1 < len(paragraphs):
        following = paragraphs[index + 1]
        if following.startswith("<!-- source-family:") and following.endswith(" -->"):
            value += "\n\n" + following
    return value


def quote(value):
    return "\n".join("> " + line if line else ">" for line in value.splitlines())


addition = (
    "\n\n### " + spec["section"] + " " + spec["title"] + " 完整PRE\n\n"
    + spec["context"] + "\n\n"
    + "前肩全文：\n" + quote(shoulder("front")) + "\n\n"
    + "拟新增全文：\n" + quote(spec["body"]) + "\n\n"
    + "后肩全文：\n" + quote(shoulder("back")) + "\n\n"
    + "本人note全文：\n" + quote(spec["note"]) + "\n"
)
last = current.rstrip().splitlines()[-1]
assert current.count(last) == 1, "Ambiguous append anchor"
print("*** Begin Patch\n*** Update File: " + str(canonical) + "\n@@\n " + last)
for line in addition.splitlines():
    print("+" + line)
print("*** End Patch")
