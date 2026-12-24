#!/bin/sh
# Runs every check in this folder on a built Dubwise simulator.
#   plan/checks/run.sh PATH_TO_DUBWISE_FM
# Build the simulator first, in dubwise-fm:  git submodule update --init base && ./build.sh --host
fm=${1:?usage: run.sh PATH_TO_DUBWISE_FM}
here=$(cd "$(dirname "$0")" && pwd)
out=$(mktemp -d)
bad=0
for t in "$here"/*.txt; do
    ok=1
    "$fm/app/build/host/dubwise_host" "$t" "$out" > "$out/log" 2>&1 || ok=0
    grep -q '^FAIL' "$out/log" && ok=0
    grep '^#wav ' "$t" > "$out/wavs"
    while read -r _ f checks; do
        # shellcheck disable=SC2086
        python3 -I "$fm/tests/wavstat.py" "$out/$f" $checks >> "$out/log" 2>&1 || ok=0
    done < "$out/wavs"
    if [ $ok = 1 ]; then echo "pass  $(basename "$t")"; else bad=1; echo "FAIL  $(basename "$t")"; grep -i 'fail' "$out/log"; fi
done
rm -rf "$out"
exit $bad
