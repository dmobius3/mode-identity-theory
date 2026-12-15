#!/bin/zsh
# The two-way read's failure paths at N = 16 (UA 6, UA 8, UB 9 in ADJUDICATION_twoway_impl.md), two folders at once:
#   gate:        jobs 1 and 2; the assembly tried while job 1 runs; job 1 killed (SIGKILL) during the record's set;
#                job 2 must stop at the gate, fitting nothing; then the assembly, no reading.
#   incomplete:  jobs 1 and 4; job 4 killed during set 7, after set 6 is written; the assembly tried while job 1 runs;
#                then the assembly: the reproduction and the round trip passed, sets missing, no reading.
cd "/Users/blake/Desktop/MIT/Stress Tensor/m8_carry_home/dynamics/paper3_r4"
OUT=tools/dev_twoway
PY=(python3 -I -B -u twoway_read.py)

gate() {
  local L=$1 D P1 P2 R rc
  D=$($PY --start --n16 | tail -1)
  echo "folder $D" > $L
  $PY --job 1 "$D" --n16 > /dev/null 2>&1 & P1=$!
  $PY --job 2 "$D" --n16 > /dev/null 2>&1 & P2=$!
  sleep 20
  R=$($PY --assemble "$D" --n16 2>&1); rc=$?
  echo "assembly while job 1 runs: ${R##*$'\n'} (exit $rc); assemble.out made: $([ -e "$D/assemble.out" ] && echo yes || echo no)" >> $L
  kill -9 $P1; wait $P1; echo "job 1 killed (SIGKILL), exit $?" >> $L
  wait $P2; rc=$?; echo "job 2 ended by itself, exit $rc" >> $L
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
