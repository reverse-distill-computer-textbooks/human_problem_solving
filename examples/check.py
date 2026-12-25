"""Strict parity, independently computed distances, and legal path replay."""
from itertools import product
from pathlib import Path
import subprocess
import sys
import tempfile

# Independent tuple enumeration: first coordinate is largest disk's peg.
states = list(product(range(3), repeat=3))
N = len(states)


def edge(a, b):
    i = [k for k in range(3) if a[k] != b[k]]
    if len(i) != 1:
        return False
    k = i[0]
    return all(p not in (a[k], b[k]) for p in a[k+1:])


def all_pairs():
    dist = [[0 if i == j else 1 if edge(a, b) else N for j, b in enumerate(states)]
            for i, a in enumerate(states)]
    for k in range(N):
        for i in range(N):
            for j in range(N):
                dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])
    return dist


def main():
    here = Path(__file__).resolve().parent
    fixtures = list(product(range(N), repeat=2))
    wire = "".join(f"{s} {g}\n" for s, g in fixtures)
    with tempfile.TemporaryDirectory() as tmp:
        exe = str(Path(tmp) / "search")
        subprocess.run(["rustc", "--edition=2021", "-D", "warnings",
                        str(here / "search.rs"), "-o", exe], check=True)
        results = []
        for cmd in ([sys.executable, str(here / "search.py")], [exe]):
            results.append(subprocess.run(cmd, input=wire, text=True, capture_output=True, check=True).stdout)
            for bad in ("-1 0\n", "27 0\n", "0\n", "1 2 3\n", "+1 0\n", "\n"):
                fail = subprocess.run(cmd, input=bad, text=True, capture_output=True)
                assert fail.returncode and not fail.stdout
    assert results[0] == results[1]
    lines = results[0].splitlines()
    assert len(lines) == len(fixtures)
    d = all_pairs()
    longer = 0
    total_bfs = total_greedy = 0
    example = None
    for (s, g), line in zip(fixtures, lines):
        a, b, n1, p1, n2, p2 = line.split()
        assert (int(a), int(b)) == (s, g)
        moves = []
        for counter, path_encoded in [(n1, p1), (n2, p2)]:
            path = list(map(int, path_encoded.split(",")))
            assert path[0] == s and path[-1] == g
            assert all(0 <= i < N for i in path)
            assert len(set(path)) == len(path)
            assert all(edge(states[i], states[j]) for i, j in zip(path, path[1:]))
            assert len(path) <= int(counter) <= N
            moves.append(len(path)-1)
        assert moves[0] == d[s][g] and moves[1] >= d[s][g]
        if moves[1] > moves[0]:
            longer += 1
            if example is None:
                example = s, g, *moves
        total_bfs += int(n1)
        total_greedy += int(n2)
    assert longer > 0
    print(f"{len(fixtures)} pairs; {2*len(fixtures)} paths replayed; greedy longer {longer}")
    print(f"total expanded BFS={total_bfs}; greedy={total_greedy}; first longer fixture={example}")


if __name__ == "__main__":
    main()
