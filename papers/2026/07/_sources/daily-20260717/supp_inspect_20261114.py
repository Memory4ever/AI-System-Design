"""Read captured HTML in bounded text chunks; performs no adjudication."""
import argparse
import html
import json
from pathlib import Path
import re

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument('label')
parser.add_argument('--start', type=int, default=0)
parser.add_argument('--length', type=int, default=24000)
parser.add_argument('--headings', action='store_true')
parser.add_argument('--section')
parser.add_argument('--stop')
args = parser.parse_args()
data = json.loads((root / f'SUP_RAW_{args.label}_20261114.json').read_text())
raw = data.get('text', '')
if args.section:
    raw = raw[raw.index(f'<section id="{args.section}"'):]
if args.stop:
    raw = raw[:raw.index(f'<section id="{args.stop}"')]
if args.headings:
    for item in re.findall(r'<h[1-6][^>]*>[\s\S]*?</h[1-6]>', raw):
        print(re.sub('<[^>]+>', ' ', html.unescape(item)))
else:
    raw = re.sub(r'<(script|style)[\s\S]*?</\1>', '', raw)
    raw = re.sub(r'<(?:/p|/div|/section|/h[1-6]|/tr|br)[^>]*>', '\n', raw)
    value = html.unescape(re.sub('<[^>]+>', ' ', raw))
    value = '\n'.join(re.sub(r'\s+', ' ', line).strip() for line in value.splitlines() if line.strip())
    print('CHARACTERS', len(value), 'SLICE', args.start, args.start+args.length)
    print(value[args.start:args.start+args.length])
