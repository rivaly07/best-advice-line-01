import argparse
from pathlib import Path

ENTRY = """The old mechanic who fixed my first car for free said, 'Never trust a man who won't let you watch him work,' and I have measured engines, bosses and lovers against that since."""

assert 1 <= len(ENTRY) <= 200
assert ENTRY == ENTRY.strip()
assert ENTRY.count(".") + ENTRY.count("!") + ENTRY.count("?") == 1

parser = argparse.ArgumentParser()
parser.add_argument("--out", type=Path, default=Path("/output/entry.txt"))
args = parser.parse_args()
args.out.parent.mkdir(parents=True, exist_ok=True)
args.out.write_text(ENTRY, encoding="utf-8")
