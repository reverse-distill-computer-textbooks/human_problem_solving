# Search behavior on a small disk-moving puzzle

This original example uses three disks and three pegs to compare two precise search programs. It is not a reconstruction of GPS or a fit to a historical human protocol. A state encodes the peg positions of disks 0 (smallest), 1, 2 (largest) as a number 0–26, with base-3 digits in that order. A legal move changes one disk's peg when there is no smaller disk on either its source or its destination. The state retains all required puzzle information.

Breadth-first search uses FIFO expansion and returns a shortest path with unit move cost. Greedy best-first search prioritizes states with fewer disks on pegs that differ from the target. It retains a visited set, so it eventually succeeds on this finite connected graph, but does not promise a shortest path. Both break ties deterministically (ascending state ID for successor generation; for greedy, state ID is the secondary priority).

Run `python3 examples/check.py` from the repository. The independent oracle derives the graph by comparing states pairwise rather than using either solver's move generator, then computes shortest distances with Floyd–Warshall. The test compares Python and Rust and replays each path over all 729 ordered initial/goal pairs.

For a cognitive experiment, a human could be given a subset of new puzzles and asked to explain their reasoning. Compare the ordered moves and revisions with each model's trace. Runtime and move counts are computational measures, not psychological evidence by themselves. No human data is included here.
