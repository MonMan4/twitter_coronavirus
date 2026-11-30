# Coronavirus Twitter Analysis

Large-scale MapReduce analysis of **1.1 billion geotagged tweets from 2020**, tracking coronavirus-related hashtag usage across languages and countries.

## What this project does

Using the MapReduce divide-and-conquer paradigm, I scanned every geotagged tweet sent in 2020 (366 daily zip files, ~200 MB each) and counted usage of 16 coronavirus-related hashtags at two levels:

- **Language** (`en`, `es`, `ja`, `ko`, …) from each tweet's `lang` field
- **Country** (2-letter ISO codes like `US`, `GB`, `JP`) from each tweet's `place.country_code`, with defensive handling for tweets lacking location data (international waters, ISS, etc.)

## Pipeline

1. **Map** (`src/map.py`): streams each day's zip, counts hashtags per language and per country, writes `outputs/<day>.lang` and `outputs/<day>.country` as JSON.
2. **Run** (`run_maps.sh`): launches 366 mapper jobs with `nohup` + `&`, throttled to 20 concurrent processes to stay under the server's per-user limit.
3. **Reduce** (`src/reduce.py`): element-wise merges 366 `.lang` files into `reduced.lang` and 366 `.country` files into `reduced.country`.
4. **Visualize** (`src/visualize.py`): top-10 bar graphs as PNG.
5. **Alternative reduce** (`src/alternative_reduce.py`): multi-hashtag time series line plot across all of 2020.

## Results

Full-year totals from the reduced data:
- **262,301** tweets used `#coronavirus` in English
- **145,367** tweets used `#coronavirus` from the US

### `#coronavirus` by country (top 10)

![coronavirus by country](img/coronavirus_country.png)

### `#coronavirus` by language (top 10)

![coronavirus by language](img/coronavirus_lang.png)

### `#코로나바이러스` (Korean) by country

![Korean hashtag by country](img/korean_country.png)

### `#코로나바이러스` (Korean) by language

![Korean hashtag by language](img/korean_lang.png)

### Hashtag usage over 2020

Daily tweet counts for `#coronavirus`, `#covid19`, and `#corona` across the year:

![hashtag time series](img/alternative_reduce.png)

The time series shows the expected pandemic arc: near-zero in January, sharp growth through February–March, peak in April, and gradual decline through the rest of 2020.

## Technical notes

- **Scale**: 366 days × ~200 MB compressed = 1.1 billion tweets processed
- **Parallelism**: 20 concurrent `python3` mappers, `nohup`'d to survive SSH disconnects
- **Robustness**: malformed JSON lines are skipped; missing `lang`/`place`/`country_code` keys handled via `.get()` chains
- **Multilingual**: CJK fonts (WenQuanYi Zen Hei) configured in matplotlib for correct rendering of Japanese/Korean/Chinese hashtags

## Stack

Python 3, matplotlib, bash, MapReduce, `nohup`/`&` process control, JSON streaming.

## Usage

```sh
# regenerate reduced data from outputs/
python3 src/reduce.py --input_glob 'outputs/*.lang' --output_path outputs/reduced.lang
python3 src/reduce.py --input_glob 'outputs/*.country' --output_path outputs/reduced.country

# top-10 bar graph
python3 src/visualize.py --input_path outputs/reduced.country --key '#coronavirus' --output img/coronavirus_country.png

# multi-hashtag time series
python3 src/alternative_reduce.py --hashtags '#coronavirus' '#covid19' '#corona' --output img/alternative_reduce.png
```
