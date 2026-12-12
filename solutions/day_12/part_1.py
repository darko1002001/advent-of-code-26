import heapq
import logging
from collections import deque

logger = logging.getLogger(__name__)

Section = list[str]
INF = float("inf")
N, E, S, W = 0, 1, 2, 3
STEP = ((-1, 0), (0, 1), (1, 0), (0, -1))  # N E S W


def door_dists(grid: list[str]) -> list[list[float]]:
    """4x4 step distances between the N/E/S/W openings of a mundane room."""
    h, w = len(grid), len(grid[0])
    left, right = [r[0] for r in grid], [r[-1] for r in grid]
    doors = [
        (0, grid[0].index(".")),
        (right.index("."), w - 1),
        (h - 1, grid[-1].index(".")),
        (left.index("."), 0),
    ]
    out = []
    for start in doors:
        dist = {start: 0}
        q = deque([start])
        while q:
            r, c = q.popleft()
            for dr, dc in STEP:
                nr, nc = r + dr, c + dc
                if (
                    0 <= nr < h
                    and 0 <= nc < w
                    and grid[nr][nc] == "."
                    and (nr, nc) not in dist
                ):
                    dist[(nr, nc)] = dist[(r, c)] + 1
                    q.append((nr, nc))
        out.append([dist.get(d, INF) for d in doors])
    return out


def lift(grid: list[str], sub: dict[str, list[list[float]]]) -> list[list[float]]:
    """Door-to-door distances of a recursive room, given those of its sub-rooms.

    Only the middle door of each side is live, so a room at any level is still
    just a 4-door node; nodes here are (row, col, side-of-that-sub-room).
    """
    g, mid = len(grid), len(grid) // 2
    doors = [(0, mid, N), (mid, g - 1, E), (g - 1, mid, S), (mid, 0, W)]
    out = []
    for start in doors:
        dist = {start: 0}
        pq = [(0, start)]
        while pq:
            d, node = heapq.heappop(pq)
            if d > dist[node]:
                continue
            r, c, s = node
            nxt = [
                ((r, c, t), d + x)
                for t, x in enumerate(sub[grid[r][c]][s])
                if t != s and x < INF
            ]
            nr, nc = r + STEP[s][0], c + STEP[s][1]
            if 0 <= nr < g and 0 <= nc < g:
                nxt.append(((nr, nc, (s + 2) % 4), d + 1))
            for m, nd in nxt:
                if nd < dist.get(m, INF):
                    dist[m] = nd
                    heapq.heappush(pq, (nd, m))
        out.append([dist.get(d, INF) for d in doors])
    return out


def solve(inputs: list[Section], expansions: int = 8) -> int:
    recursive: dict[str, list[str]] = {}
    dists: dict[str, list[list[float]]] = {}
    for i in range(0, len(inputs), 3):
        name = next(l for l in inputs[i] if l).split('"')[1]
        recursive[name] = [l for l in inputs[i + 1] if l]
        dists[name] = door_dists([l for l in inputs[i + 2] if l])

    for level in range(expansions):
        dists = {name: lift(grid, dists) for name, grid in recursive.items()}
        logger.debug("level %d: T W->E = %s", level + 1, dists["T"][W][E])
    return int(lift(recursive["T"], dists)[W][E])


if __name__ == "__main__":
    import sys

    secs = [s.splitlines() for s in open(sys.argv[1]).read().split("\n\n") if s.strip()]
    print(solve(secs, int(sys.argv[2]) if len(sys.argv) > 2 else 8))
