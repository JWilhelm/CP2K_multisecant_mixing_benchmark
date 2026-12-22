#!/bin/bash
# run_one.sh <code version> <input name> <MPI ranks>: one calculation with one of the two CP2K libraries
# in libraries/<code version>/ (all versions share the same small executable). Output: outputs/<code version>/.
version=$1; name=$2; ranks=$3
base=$(cd "$(dirname "$0")" && pwd)
work=$base/work/${version}_${name}_n$ranks
out=$base/outputs/$version/${name}_n$ranks.out
mkdir -p "$work" "$base/outputs/$version"
cd "$work" || exit 1
rm -f "$out"
export LD_LIBRARY_PATH=$base/libraries/$version:$LD_LIBRARY_PATH
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
nice -n 10 mpirun --bind-to none -n "$ranks" "$CP2K_EXE" -i "$base/inputs/$name.inp" -o "$out" > "$work/stdout" 2>&1
cd "$base" && rm -rf "$work"
