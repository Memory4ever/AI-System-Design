"""Read-only checks for this supplement's frozen baseline and Markdown links."""
from collections import Counter
from pathlib import Path
import re
import unicodedata
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent
REPORT = ROOT.parent.parent / "01" / "README.md"


def anchors(text):
    seen = Counter()
    result = set()
    for heading in re.findall(r"^#{1,6} (.+)$", text, re.M):
        slug = re.sub(r"<[^>]*>", "", heading).lower()
        slug = "".join(c for c in slug if c in " -_" or
                       unicodedata.category(c)[0] in "LN")
        slug = slug.replace(" ", "-")
        number = seen[slug]
        seen[slug] += 1
        result.add(slug + (f"-{number}" if number else ""))
    result.update(re.findall(r'<a\s+[^>]*(?:id|name)="([^"]+)"', text))
    return result


baseline = (ROOT / "baseline-before-supplement-20261104.md").read_text()
current = REPORT.read_text()
old_window = next(line for line in baseline.splitlines() if line.startswith("**窗口："))
old_rows = [line for line in baseline.splitlines()
            if line.startswith("| [Meta Agents Rule of Two]")]
old_evidence = baseline.split("## 4.", 1)[1].split("## 5.", 1)[0].rstrip()
assert old_window in current, "frozen hourly window changed"
assert len(old_rows) == 1 and old_rows[0] in current, "frozen candidate row changed"
assert old_evidence in current, "old section 4 is not contiguous"
assert len(re.findall(r"^## [1-6]\. ", current, re.M)) == 6
assert len(re.findall(r"^```", current, re.M)) % 2 == 0
print("frozen window, full candidate row, continuous old section 4, six sections: PASS")

errors = []
for source in (REPORT, ROOT / "REPAIR_20261104.md"):
    content = source.read_text()
    for line_number, line in enumerate(content.splitlines(), 1):
        if line.rstrip() != line:
            errors.append(f"{source.name}:{line_number}: trailing whitespace")
        for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", line):
            parts = urlsplit(target.strip("<>"))
            if parts.scheme or parts.netloc:
                continue
            path = (source.parent / unquote(parts.path)).resolve() if parts.path else source
            if not path.exists():
                errors.append(f"{source.name}:{line_number}: missing {target}")
            elif parts.fragment and path.suffix == ".md":
                if unquote(parts.fragment) not in anchors(path.read_text()):
                    errors.append(f"{source.name}:{line_number}: fragment {target}")
    print(f"{source.name}: local targets/fragments and whitespace checked")
for error in errors:
    print(error)
raise SystemExit(bool(errors))
