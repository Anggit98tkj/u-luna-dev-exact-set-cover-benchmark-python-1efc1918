# Exact Set Cover Benchmark (Python)

[![make.fun](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918)
[![rank](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/Anggit98tkj/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/rank.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918)
[![reward](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/Anggit98tkj/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/reward.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918)

Bounty page: https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918

Exact minimum set cover for batches of instances (U up to 40 elements,
M up to 64 subsets, T up to 64 instances), in Python 3.13 with the
standard library only. Each run reads the batch from the single file in
`/input` and writes one answer per line to the matching file in
`/output`; with no `/input` file it falls back to standard input and
standard output for local checks. An instance whose elements cannot all
be covered answers -1.

## Approach

Subsets are held as integer bitmasks. Empty, duplicate and dominated
subsets (one contained in another) are dropped first, and an element in
no subset makes the instance impossible. A greedy cover gives an upper
bound, and a size bound (the largest subsets' sizes must add up to the
universe) gives a lower bound.

The exact search then works downward from the greedy bound: it tries to
cover with one subset fewer, then another, until a budget is proved
infeasible, so the last feasible budget is the optimum. Each decision
search branches on the uncovered element with the fewest covering
subsets, trying those subsets in order of how many uncovered elements
they take and skipping any whose uncovered part is contained in one
already tried. Two bounds prune every node: a packing bound (elements
no two of which share a subset each need a different subset, packed
greedily smallest conflict set first) and a gain bound (the budget
largest gains the subsets still offer on the uncovered elements must
add up to the number uncovered). Failed states are remembered with the
largest budget that failed on them.

## Run

```bash
python3 main.py < sample_in.txt
```
