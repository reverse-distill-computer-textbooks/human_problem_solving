# Runnable Python and Rust search lab

## A diagnostic comparison of two policies

Use a state space with three disks and three pegs. The [Python solver](examples/search.py) and [Rust solver](examples/search.rs) implement BFS and greedy best-first search with identical move rules and deterministic policy choices. [Lab encoding and trace format](examples/README.md).

BFS gives an optimal move count when every move costs one. Greedy prioritizes the number of disks on the wrong peg and does not promise optimality. Both algorithms terminate on this tiny connected graph; the second is a full best-first search, not a pure hill-climbing algorithm or a means–ends planner.

## Reproduce the checks

Run `python3 examples/check.py` with Python 3 and Rust in PATH. The independent oracle compares whole state pairs to determine legal edges, then computes all-pairs shortest distances. It replays every proposed path and checks BFS path lengths.

Observed results in the exhaustive 729 start/goal cases:

| Measure | BFS | Greedy |
| --- | ---: | ---: |
| Total expanded states (including goal pop) | 10,206 | 6,179 |
| Pairs solved | 729 | 729 |
| Non-optimal paths | 0 | 222 |

The test verified byte-for-byte Python/Rust output parity and replayed 1,458 paths. Malformed inputs were rejected. In the first longer-path fixture, start state 0 and goal state 9, BFS took 7 moves and greedy took 11.

```bash
printf '0 9\n' | python3 examples/search.py
```

These are computational measurements on a single tiny puzzle. They do not describe a human participant's strategy. For that purpose see [the protocol discussion](lesson05.md#study-section-align-model-and-observed-events-carefully) and [model comparison](lesson11.md#study-section-move-count-versus-amount-of-search).
