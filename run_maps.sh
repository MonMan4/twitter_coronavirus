#!/bin/bash
cd "$HOME/twitter_coronavirus"
mkdir -p logs
DATASET="/data/Twitter dataset"
shopt -s nullglob
files=( "$DATASET"/geoTwitter20-*-*.zip )
echo "Launching ${#files[@]} map jobs" >&2
for file in "${files[@]}"; do
    base=$(basename "$file")
    while [ "$(ps -u _jmontoya -o comm= | grep -c python3)" -ge 20 ]; do
        sleep 2
    done
    nohup python3 src/map.py "$file" > "logs/$base.log" 2>&1 &
done
wait
echo "All jobs finished" >&2
