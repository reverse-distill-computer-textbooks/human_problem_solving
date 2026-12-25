# Study lesson 4 · Reasoning with symbolic arithmetic constraints

Original study material aligned to the book's broad subject progression, not a transcription of its printed subsections.

## Study section: Work with the structure of a constraint

The arithmetic task family in the book includes letter-digit puzzles. The guide uses a different miniature problem: allocate three distinct digits to boxes with a stated sum and ordering rule. The important modeling choices are variable domains, dependencies and how partial assignments are represented. This is recreational symbolic constraint reasoning, not cryptography.

## Study section: Partial information

A solver can know a variable belongs to {2, 5, 8} without choosing a particular value yet. Keeping that domain allows other constraints to remove possibilities. Selecting a value too early can create needless backtracking. If one constraint states A is larger than B, prune a pair only when it has no support under that ordering and the current domains.

## Study section: Observe how a solver revises hypotheses

Record when a candidate is proposed, why it is eliminated, and whether the solver returns to the same partial state. Distinguish a deduction from a guess that happened to be right. In an empirical study, the transcript of these changes can provide evidence about the person's representation, but only where the interpretation follows from the actual recorded behavior.

[Study index](CHAPTERS.md) · [Search lab](examples.md)
