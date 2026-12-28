# set-cover-blitz

[![make.fun](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499?utm_source=github_badge) [![make.fun rank](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/Y1azlen/set-cover-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499?utm_source=github_badge) [![make.fun reward](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/Y1azlen/set-cover-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499?utm_source=github_badge)

Exact minimum set cover solver (branch and bound) for the make.fun Set Cover Blitz bounty.

## Usage

Reads from stdin, writes to stdout:

```
python3 main.py < input.txt
```

Input: first integer `t` = number of instances. Each instance: `U M` (universe size, number of subsets), followed by `M` lines, each `k` followed by `k` element indices (0-based).

Output: one line per instance — the minimum number of subsets covering the universe, or `-1` if impossible.

## Approach

Bitmask representation, dominated-subset pruning, greedy upper bound, and branch-and-bound DFS branching on the uncovered element with fewest covering subsets, with a max-coverage lower bound.
