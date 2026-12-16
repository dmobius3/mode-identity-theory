#!/bin/zsh
# The mirror read's failure paths at N = 16, as the two-way read's (tools/dev_twoway/failpath.sh), two folders at once:
#   gate:        jobs 1 and 2; once job 2 has drawn its sets and begun set 2's run, the assembly tried while job 1
#                runs, then job 1 killed (SIGKILL) during the reproduction; job 2 must run set 2, hold it, and stop
#                at the gate, fitting nothing; job 3, started after the kill, must find the gate closed before its
#                first run and run nothing; then the assembly, no reading.
#   incomplete:  jobs 1 and 4; job 4 killed during set 7, after set 6 is written; the assembly tried while job 1 runs;
#                then the assembly: the reproduction passed, sets missing, no reading.
cd "/Users/blake/Desktop/MIT/Stress Tensor/m8_carry_home/dynamics/paper3_r4"
OUT=tools/dev_mirror
PY=(python3 -I -B -u mirror_read.py)

gate() {
  local L=$1 D P1 P2 P3 R rc
  D=$($PY --start --n16 | tail -1)
  echo "folder $D" > $L
  $PY --job 1 "$D" --n16 > /dev/null 2>&1 & P1=$!
  $PY --job 2 "$D" --n16 > /dev/null 2>&1 & P2=$!
  while kill -0 $P2 2> /dev/null && ! grep -q "^set 3: H0 " "$D/job_2.out" 2> /dev/null; do sleep 2; done
  sleep 10
  R=$($PY --assemble "$D" --n16 2>&1); rc=$?
  echo "assembly while job 1 runs: ${R##*$'\n'} (exit $rc); assemble.out made: $([ -e "$D/assemble.out" ] && echo yes || echo no)" >> $L
  kill -9 $P1; wait $P1; echo "job 1 killed (SIGKILL), exit $?" >> $L
  $PY --job 3 "$D" --n16 > /dev/null 2>&1 & P3=$!
  wait $P2; rc=$?; echo "job 2 ended by itself, exit $rc" >> $L
  wait $P3; rc=$?; echo "job 3, started after the kill, ended by itself, exit $rc" >> $L
  $PY --assemble "$D" --n16 > /dev/null 2>&1; echo "assembly after, exit $?" >> $L
  rm -rf $OUT/failpath_gate; cp -R "$D" $OUT/failpath_gate
}

incomplete() {
  local L=$1 D P1 P4 R rc
  D=$($PY --start --n16 | tail -1)
  echo "folder $D" > $L
  $PY --job 1 "$D" --n16 > /dev/null 2>&1 & P1=$!
  $PY --job 4 "$D" --n16 > /dev/null 2>&1 & P4=$!
  while kill -0 $P4 2> /dev/null && ! grep -q "^sha256 [0-9a-f]* set_6.json$" "$D/job_4.out" 2> /dev/null; do sleep 5; done
  sleep 30
  kill -9 $P4; wait $P4; echo "job 4 killed (SIGKILL) during set 7, exit $?" >> $L
  R=$($PY --assemble "$D" --n16 2>&1); rc=$?
  echo "assembly while job 1 runs: ${R##*$'\n'} (exit $rc); assemble.out made: $([ -e "$D/assemble.out" ] && echo yes || echo no)" >> $L
  wait $P1; echo "job 1 ended by itself, exit $?" >> $L
  $PY --assemble "$D" --n16 > /dev/null 2>&1; echo "assembly after, exit $?" >> $L
  rm -rf $OUT/failpath_incomplete; cp -R "$D" $OUT/failpath_incomplete
}

T=$(mktemp -d)
gate $T/gate.txt & G=$!
incomplete $T/incomplete.txt & I=$!
wait $G $I
{ echo "== gate"; cat $T/gate.txt; echo "== incomplete"; cat $T/incomplete.txt; } > $OUT/failpath.txt
cat $OUT/failpath.txt
