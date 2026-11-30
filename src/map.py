#!/usr/bin/env python3
import zipfile, json, os, itertools
from collections import Counter, defaultdict
import argparse

parser = argparse.ArgumentParser()
parser.add_argument("filename")
parser.add_argument("--numdp", type=int, default=10**9)   # default = no practical limit
args = parser.parse_args()

# load hashtags from the repo's hashtags file
with open('hashtags') as f:
    hashtags = [line.strip() for line in f if line.strip()]

lang_counter    = defaultdict(Counter)
country_counter = defaultdict(Counter)

with zipfile.ZipFile(args.filename) as z:
    for name in z.namelist():
        with z.open(name) as f:
            for i, line in itertools.islice(enumerate(f), args.numdp):
                try:
                    data = json.loads(line)
                except json.JSONDecodeError:
                    continue

                text = data.get('text', '')
                lang = data.get('lang', 'und')

                # language-level counts
                for hashtag in hashtags:
                    if hashtag in text:
                        lang_counter[lang][hashtag] += 1

                # country-level counts (Task 0)
                # edge cases: no 'place' key, or place dict without 'country_code'
                place = data.get('place') or {}
                country = place.get('country_code')
                if country:
                    for hashtag in hashtags:
                        if hashtag in text:
                            country_counter[country][hashtag] += 1

# write outputs into ./outputs/ (create dir if missing)
os.makedirs('outputs', exist_ok=True)
base = os.path.basename(args.filename)          # e.g. geoTwitter20-01-01.zip
with open(os.path.join('outputs', base + '.lang'), 'w') as f:
    json.dump(lang_counter, f)
with open(os.path.join('outputs', base + '.country'), 'w') as f:
    json.dump(country_counter, f)
