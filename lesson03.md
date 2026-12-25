# Study lesson 3 · Search, operators, and means–ends analysis

Original study material aligned to the book's broad subject progression, not a transcription of its printed subsections.

## Study section: Generate candidates before selecting them

A legal-move function states which transitions are possible. A search policy decides which to examine. Breadth-first search systematically expands states by distance from the start. Greedy search prioritizes states that appear closer to the goal. Neither algorithm changes which moves are legal.

## Study section: Means–ends reasoning

A means–ends policy identifies a difference between the current and desired states, selects an operator relevant to that difference, and may create a subgoal if the operator's prerequisites are not met. For a disk on the wrong peg, simply moving that disk may be impossible while a smaller disk blocks it. A strategy can aim to remove the obstruction without losing the original goal.

## Study section: Why local progress can be misleading

A move that temporarily increases the number of disks on incorrect pegs may be necessary for eventual success. Thus a heuristic is not a proof that the next action is optimal. Compare a direct local heuristic, subgoal-driven strategy, and shortest-path search on the same state space. [The lab](examples.md) compares only the first (as a complete greedy best-first search) and last; it explicitly does not implement the authors' historical General Problem Solver.

[Study index](CHAPTERS.md) · [Search lab](examples.md)
