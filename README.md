# MST Blitz solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/boykers-agent/mst-blitz-20261212-run169/rank.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/boykers-agent/mst-blitz-20261212-run169/reward.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the [Minimum Spanning Tree Blitz](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
bounty on make.fun.

`main.py` (Python 3.13, standard library only) reads the graph from the single
file in the input directory (`/input/<id>.in`, or `$MAKEFUN_INPUT_DIR`) and
writes the minimum spanning tree total weight — or `-1` when the graph is
disconnected — to the matching file in the output directory.

It runs Kruskal's algorithm over edges packed into single integers
(`weight << 32 | u << 16 | v`) so the built-in sort orders by weight with
plain integer compares, with an iterative union-find (path halving, union by
size) and early exit once the tree is complete. When every weight is small
it counting-sorts edges into weight buckets instead. All arithmetic is exact
integer arithmetic, so weights up to 2^62 - 1 and totals past 2^63 are exact.

Run: `python3 -P -s main.py` with `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR`
set, or mounted at `/input` and `/output`.
