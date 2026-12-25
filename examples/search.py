"""Compare complete BFS and a greedy heuristic on a tiny disk puzzle."""
from collections import deque
import heapq
import sys

N = 27


def pegs(state):
    return [state // (3 ** k) % 3 for k in range(3)]


def successors(state):
    slots = pegs(state)
    top = [None] * 3
    for disk, peg in enumerate(slots):
        if top[peg] is None:
            top[peg] = disk
    options = []
    for src, disk in enumerate(top):
        if disk is None:
            continue
        for dst, other in enumerate(top):
            if src != dst and (other is None or disk < other):
                options.append(state + (dst - src) * (3 ** disk))
    return sorted(options)


def solve(start, goal, greedy):
    target = pegs(goal)
    def score(state):
        return sum(p != q for p, q in zip(pegs(state), target))
    queue = deque([start])
    heap = [(score(start), start)]
    parents = {start: None}
    expanded = 0
    while heap if greedy else queue:
        state = heapq.heappop(heap)[1] if greedy else queue.popleft()
        expanded += 1
        if state == goal:
            path = []
            while state is not None:
                path.append(state)
                state = parents[state]
            return expanded, list(reversed(path))
        for nxt in successors(state):
            if nxt in parents:
                continue
            parents[nxt] = state
            if greedy:
                heapq.heappush(heap, (score(nxt), nxt))
            else:
                queue.append(nxt)
    raise RuntimeError("connected puzzle exhausted")


def record(start, goal):
    result = [str(start), str(goal)]
    for greedy in (False, True):
        expanded, path = solve(start, goal, greedy)
        result.extend([str(expanded), ",".join(map(str, path))])
    return " ".join(result)


def main():
    for line in sys.stdin:
        values = line.split()
        if len(values) != 2 or any(not v.isascii() or not v.isdigit() or len(v) > 2 for v in values):
            sys.exit("expected two states in 0..26")
        start, goal = map(int, values)
        if not (0 <= start < N and 0 <= goal < N):
            sys.exit("expected two states in 0..26")
        print(record(start, goal))


if __name__ == "__main__":
    main()
