#!/usr/bin/env python3
import argparse, glob, json
from collections import defaultdict, Counter

parser = argparse.ArgumentParser()
parser.add_argument('--input_glob', required=True)
parser.add_argument('--output_path', required=True)
args = parser.parse_args()

paths = sorted(glob.glob(args.input_glob))
merged = defaultdict(Counter)
for path in paths:
    with open(path) as f:
        d = json.load(f)
    for key, counts in d.items():
        merged[key].update(counts)

with open(args.output_path, 'w') as f:
    json.dump(merged, f, ensure_ascii=False)

print(f"merged {len(paths)} files into {args.output_path}")
