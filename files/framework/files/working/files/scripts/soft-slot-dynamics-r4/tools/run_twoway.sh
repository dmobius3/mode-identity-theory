#!/bin/zsh
# The two-way read at N = 32 (DESIGN_twoway_v3, twoway_read.py frozen in LOG.md): start, the four jobs at once, each
# job's resident memory every 10 minutes beside the run folder, then the assembly once every job has ended.
cd "/Users/blake/Desktop/MIT/Stress Tensor/m8_carry_home/dynamics/paper3_r4"
D=$(python3 -I -B -u twoway_read.py --start | tail -1)
[ -d "$D" ] || { echo "no run folder: $D"; exit 1; }
echo "run folder $D"
PIDS=()
for j in 1 2 3 4; do
  python3 -I -B -u twoway_read.py --job $j "$D" > /dev/null 2>&1 &
  PIDS+=($!)
done
echo "jobs 1 to 4: pids ${PIDS[*]}"
M="$D.memory.txt"
( while ps -p ${(j:,:)PIDS} > /dev/null 2>&1; do
    { echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) pid rss_MB"; ps -o pid=,rss= -p ${(j:,:)PIDS} | awk '{printf "  %s %.0f\n", $1, $2/1024}'; } >> "$M"
    sleep 600
  done ) &
S=$!
wait ${PIDS[@]}
kill $S 2> /dev/null
for j in 1 2 3 4; do echo "job $j: $(grep -E '^(end |STOPPED|ENDED|refused)' "$D/job_$j.out" | tail -1)"; done
python3 -I -B -u twoway_read.py --assemble "$D" > /dev/null 2>&1
echo "assembly exit $?"
tail -3 "$D/assemble.out"
