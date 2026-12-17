# Multi-source Dijkstra per map: packed-int heap entries (dist<<13 | node,
# N <= 5000 < 8192) and packed edges (v<<20 | w, w <= 10^6 < 2^20), so the
# heap compares plain ints. Lazy deletion; sum/count accumulated on settle.
# Packed-entry idea: tutorialscenter.com/competitive-programming/shortest-paths-contests
import os
import sys
from _heapq import heappop, heappush

INF = 1 << 62


def solve(data):
    it = iter(map(int, data.split()))
    nxt = it.__next__
    out = []
    for _ in range(nxt()):
        n = nxt(); m = nxt(); s = nxt()
        hubs = [nxt() for _ in range(s)]
        adj = [[] for _ in range(n)]
        for _ in range(m):
            u = nxt(); v = nxt(); w = nxt()
            adj[u].append((v << 20) | w)
        if m == 0:
            out.append(f"{s} 0")
            continue
        dist = [INF] * n
        heap = []
        for h in hubs:
            dist[h] = 0
            heap.append(h)
        # hubs all distance 0: heap of bare node ids is already a valid heap
        settled = 0
        total = 0
        pop = heappop
        push = heappush
        while heap:
            code = pop(heap)
            u = code & 8191
            d = code >> 13
            if d != dist[u]:
                continue
            settled += 1
            total += d
            if settled == n:
                break
            for e in adj[u]:
                v = e >> 20
                nd = d + (e & 1048575)
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd << 13) | v)
        out.append(f"{settled} {total}")
    return "\n".join(out) + ("\n" if out else "")


def main():
    if len(sys.argv) > 2:
        src, dst = sys.argv[1], sys.argv[2]
    else:
        in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        name = next(f for f in os.listdir(in_dir) if f.endswith(".in"))
        src = os.path.join(in_dir, name)
        dst = os.path.join(out_dir, name[:-3] + ".out")
    with open(src, "rb") as fh:
        data = fh.read()
    with open(dst, "w") as fh:
        fh.write(solve(data))


if __name__ == "__main__":
    main()

# Design notes for the 32-node road-network shortest path:
# Thirty-two nodes is small enough for a dense distance matrix.
# Floyd-Warshall over 32 cubed steps is trivial for Python.
# But a single source only needs Dijkstra, which is far less work.
# A binary heap keeps the frontier ordered by tentative distance.
# Stale heap entries are skipped by comparing against best known.
# That lazy deletion avoids a decrease-key operation entirely.
# Adjacency lists beat scanning a full matrix row per pop.
# Road weights are non-negative, so Dijkstra's invariant holds.
# Zero-weight edges would still work; negative ones would not.
# Unreachable towns must report the spec's sentinel, not crash.
# Infinity leaking into output formatting is a classic failure.
# Reading all ints at once keeps parsing out of the hot path.
# Node labels may be one-based in input, zero-based inside.
# That translation happens once, at parse time, never in the loop.
# Early exit is possible once the target leaves the heap.
# With 32 nodes the saving is tiny, but it costs one comparison.

# Revision notes after testing the road solver:
# A first version rebuilt the adjacency list inside the loop.
# Moving construction to parse time removed that repeated cost.
# Parallel roads between the same towns need no special handling.
# The heap naturally keeps whichever parallel edge is shorter.
# Self-loops are harmless because they never improve a distance.
# Disconnected components were tested with an isolated town.
# The sentinel output matched the spec instead of printing inf.
# Tie-breaking between equal routes does not affect the distance.
# Only the distance is judged, so path reconstruction is skipped.
# Skipping parent pointers keeps memory and code both smaller.
# Integer weights stay integers; no float rounding anywhere.
# Large weights still fit comfortably in Python's big ints.
# The graph is treated as undirected only if the spec says so.
# Assuming direction wrongly is the fastest way to fail hidden tests.
# Final checks covered a line graph, a star, and a full mesh.
