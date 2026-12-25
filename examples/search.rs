//! Compare complete BFS and greedy best-first search on a tiny disk puzzle.
use std::cmp::Reverse;
use std::collections::{BinaryHeap, VecDeque};
use std::io::{self, BufRead, Write};

const N: usize = 27;
const POW: [usize; 3] = [1, 3, 9];

fn pegs(state: usize) -> [usize; 3] {
    POW.map(|p| state / p % 3)
}

fn successors(state: usize) -> Vec<usize> {
    let slots = pegs(state);
    let mut top = [3; 3];
    for (disk, peg) in slots.into_iter().enumerate() {
        top[peg] = top[peg].min(disk);
    }
    let mut options = Vec::new();
    for (src, disk) in top.into_iter().enumerate() {
        if disk == 3 { continue; }
        for (dst, other) in top.into_iter().enumerate() {
            if src != dst && disk < other {
                options.push(state - src * POW[disk] + dst * POW[disk]);
            }
        }
    }
    options.sort_unstable();
    options
}

fn solve(start: usize, goal: usize, greedy: bool) -> (usize, Vec<usize>) {
    let target = pegs(goal);
    let score = |s| pegs(s).into_iter().zip(target).filter(|(p,q)| p != q).count();
    let mut bfs = VecDeque::from([start]);
    let mut heap = BinaryHeap::from([Reverse((score(start), start))]);
    let mut seen = [false; N];
    let mut parents = [N; N];
    seen[start] = true;
    let mut expanded = 0;
    while let Some(mut state) = if greedy {
        heap.pop().map(|Reverse((_, state))| state)
    } else {
        bfs.pop_front()
    } {
        expanded += 1;
        if state == goal {
            let mut path = Vec::new();
            loop {
                path.push(state);
                if parents[state] == N { break; }
                state = parents[state];
            }
            path.reverse();
            return (expanded, path);
        }
        for nxt in successors(state) {
            if seen[nxt] { continue; }
            seen[nxt] = true;
            parents[nxt] = state;
            if greedy { heap.push(Reverse((score(nxt), nxt))); }
            else { bfs.push_back(nxt); }
        }
    }
    unreachable!("connected puzzle exhausted")
}

fn record(start: usize, goal: usize) -> String {
    let mut fields = vec![start.to_string(), goal.to_string()];
    for greedy in [false, true] {
        let (expanded, path) = solve(start, goal, greedy);
        fields.push(expanded.to_string());
        fields.push(path.iter().map(usize::to_string).collect::<Vec<_>>().join(","));
    }
    fields.join(" ")
}

fn main() -> io::Result<()> {
    let mut out = io::BufWriter::new(io::stdout().lock());
    for line in io::stdin().lock().lines() {
        let line = line?;
        let values: Vec<_> = line.split_whitespace().collect();
        let parse = |s: &str| {
            if s.len() > 2 || !s.bytes().all(|b| b.is_ascii_digit()) {
                return None;
            }
            s.parse::<usize>().ok().filter(|&v| v < N)
        };
        if let [s, g] = values[..] {
            if let (Some(start), Some(goal)) = (parse(s), parse(g)) {
                writeln!(out, "{}", record(start, goal))?;
                continue;
            }
        }
        eprintln!("expected two states in 0..26");
        std::process::exit(1);
    }
    out.flush()
}
