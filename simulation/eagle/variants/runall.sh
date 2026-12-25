#!/bin/bash
# Run Ink/Stitch on every variant, two at a time. usage: runall.sh /path/to/inkstitch
INK=$1; cd "$(dirname "$0")"
for pair in "tight bridge" "solid five"; do
  for v in $pair; do python run.py "$INK" $v > $v/run_log.txt 2>&1 & done
  wait
done
for v in tight bridge solid five; do echo "$v: $(tail -1 $v/run_log.txt)"; done
