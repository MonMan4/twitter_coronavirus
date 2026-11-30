#!/usr/bin/env python3
import argparse, glob, json, os, re
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime
from collections import defaultdict

parser = argparse.ArgumentParser()
parser.add_argument('--hashtags', nargs='+', required=True)
parser.add_argument('--output', required=True)
args = parser.parse_args()

# outputs/geoTwitter20-MM-DD.zip.country  -> parse date
date_re = re.compile(r'geoTwitter(\d{2})-(\d{2})-(\d{2})\.zip\.(lang|country)$')

# for each hashtag, sum counts across ALL countries (or languages) per day
# use .country files so we get one number per day per hashtag
series = {h: defaultdict(int) for h in args.hashtags}

for path in glob.glob('outputs/*.country'):
    m = date_re.search(os.path.basename(path))
    if not m:
        continue
    yy, mm, dd, _ = m.groups()
    day = datetime(2000 + int(yy), int(mm), int(dd))
    with open(path) as f:
        d = json.load(f)
    for country, counts in d.items():
        for h in args.hashtags:
            series[h][day] += counts.get(h, 0)

fig, ax = plt.subplots(figsize=(12, 6))
for h in args.hashtags:
    days = sorted(series[h].keys())
    vals = [series[h][d] for d in days]
    ax.plot(days, vals, label=h, linewidth=1.5)

ax.set_xlabel('Date (2020)')
ax.set_ylabel('Tweets per day')
ax.set_title('Hashtag usage over 2020')
ax.xaxis.set_major_formatter(mdates.DateFormatter('%b'))
ax.xaxis.set_major_locator(mdates.MonthLocator())
ax.legend()
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(args.output, dpi=100)
print(f'wrote {args.output}')
