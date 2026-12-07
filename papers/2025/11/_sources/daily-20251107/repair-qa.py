"""Scoped baseline and local-link checks; no semantic acceptance."""
import hashlib
import re
from pathlib import Path

BASE = Path(__file__).parent
REPORT = BASE.parent.parent / '07' / 'README.md'
baseline = (BASE / 'baseline-before-supplement-20261105.md').read_bytes()
current = REPORT.read_bytes()
block = baseline.split('## 4. 证据与知识整合'.encode(), 1)[1].split('## 5. 缺口与下一步'.encode(), 1)[0]
print('baseline_sha256', hashlib.sha256(baseline).hexdigest())
print('complete_baseline_section4_bytes', len(block), 'contiguous', block in current)
assert block in current
for line in baseline.splitlines():
    if line.startswith((b'| [Kimi', b'| [Custom')):
        assert line in current, line
print('frozen_candidate_rows_preserved', True)
missing = []
for link in re.findall(r'\]\(([^)]+)\)', current.decode()):
    if '://' not in link and not link.startswith('#'):
        target = link.split('#')[0]
        if not (REPORT.parent / target).exists():
            missing.append(link)
print('report_missing_local_links', missing)
print('report_sha256', hashlib.sha256(current).hexdigest())
