#!/usr/bin/env python3
import argparse, json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib as mpl
mpl.rcParams['font.family'] = ['WenQuanYi Zen Hei', 'Baekmuk Batang', 'IPAMincho', 'DejaVu Sans']

parser = argparse.ArgumentParser()
parser.add_argument('--input_path', required=True)
parser.add_argument('--key', required=True)
parser.add_argument('--percent', action='store_true')
parser.add_argument('--output', required=True)
args = parser.parse_args()

with open(args.input_path) as f:
    counts = json.load(f)

data = counts[args.key] if args.key in counts else {}

if args.percent:
    data = {k: v / counts['_all'][k] for k, v in data.items() if k in counts.get('_all', {})}

top10 = sorted(data.items(), key=lambda kv: kv[1], reverse=True)[:10]
top10 = sorted(top10, key=lambda kv: kv[1])  # low -> high for plotting

keys = [k for k, _ in top10]
vals = [v for _, v in top10]

fig, ax = plt.subplots(figsize=(10, 6))
ax.barh(keys, vals, color='steelblue')
ax.set_xlabel('Percent' if args.percent else 'Count')
ax.set_ylabel('Key')
ax.set_title(f'{args.key} in {args.input_path}')
plt.tight_layout()
plt.savefig(args.output, dpi=100)
print(f'wrote {args.output}')
