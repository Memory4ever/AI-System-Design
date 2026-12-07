"""Emit only an explicitly selected, independently reviewed literal delta."""
from pathlib import Path
import re
import sys

section_id, book_name = sys.argv[1:]
root = Path(__file__).parent
canonical = (root / "REPAIR_20261114.md").read_text()
match = re.search(r"^### " + re.escape(section_id) + r"\b[^\n]*\n", canonical, re.M)
assert match, section_id
tail = canonical[match.end():]
end = re.search(r"^##(?:#)? ", tail, re.M)
section = tail[:end.start()] if end else tail


def quoted(label):
    found = re.search(re.escape(label) + r"\n((?:>[^\n]*\n)+)", section)
    assert found, label
    return "\n".join(re.sub(r"^> ?", "", line) for line in found[1].splitlines()).strip()


front = quoted("前肩全文：")
body = quoted("拟新增全文：")
note = quoted("本人note全文：")
book = Path(book_name).resolve()
assert book.is_relative_to(root.parents[4] / "books"), book
text = book.read_text()
identity = re.search(r"source-family:([^ ]+)", body)[1]
assert identity not in text, identity
assert text.count(front) == 1, "Front shoulder changed or is ambiguous"
last = text.rstrip().splitlines()[-1]
assert text.count(last) == 1, "EOF anchor is ambiguous"
print("*** Begin Patch")
print("*** Update File: " + str(book))
print("@@")
for line in front.splitlines():
    print(" " + line)
print(" ")
for line in (body + "\n\n").splitlines():
    print("+" + line)
print("@@")
print(" " + last)
for line in ("\n" + note).splitlines():
    print("+" + line)
print("*** End Patch")
