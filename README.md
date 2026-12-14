# vertex-cover-kernel

[![make.fun](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/Qolbyadha14/vertex-cover-kernel/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/Qolbyadha14/vertex-cover-kernel/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

Exact minimum vertex cover solver for make.fun's Minimum Vertex Cover bounty: reads a batch of graphs (N ≤ 40, T ≤ 64) from `/input/<id>.in` and writes the exact minimum vertex cover size of each graph to `/output/<id>.out`, one integer per line.

Method: split each graph into connected components, apply the leaf reduction (a degree-1 vertex is covered by taking its neighbour), then solve each remaining core as a maximum independent set — a maximum clique in the complement graph — with a bitmask branch-and-bound bounded by a greedy colouring of the complement (a clique cover of the original), seeded by a greedy minimum-degree independent set. Python 3.13, standard library only, deterministic, no network.
