#!/bin/zsh
# The mirror read's rehearsal at N = 16: start, the four jobs at once, the assembly once every job has ended, and the
# folder copied to tools/dev_mirror/rehearsal_n16/.
cd "/Users/blake/Desktop/MIT/Stress Tensor/m8_carry_home/dynamics/paper3_r4"
PY=(python3 -I -B -u mirror_read.py)
D=$($PY --start --n16 | tail -1)
[ -d "$D" ] || { echo "no run folder: $D"; exit 1; }
echo "run folder $D"
PIDS=()
for j in 1 2 3 4; do
  $PY --job $j "$D" --n16 > /dev/null 2>&1 &
  PIDS+=($!)
done
wait ${PIDS[@]}
for j in 1 2 3 4; do echo "job $j: $(grep -E '^(end |STOPPED|ENDED|refused)' "$D/job_$j.out" | tail -1)"; done
$PY --assemble "$D" --n16 > /dev/null 2>&1
echo "assembly exit $?"
tail -2 "$D/assemble.out"
rm -rf tools/dev_mirror/rehearsal_n16; cp -R "$D" tools/dev_mirror/rehearsal_n16
