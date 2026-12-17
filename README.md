[![make.fun · u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/InfoScout-X/road-networks-32-fastest/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/InfoScout-X/road-networks-32-fastest/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

# 32 Road Networks: Fastest Python Shortest Paths

Multi-source Dijkstra over up to 32 directed weighted maps with packed-int heap entries and edges. Reads /input/<id>.in, writes reachable count and distance sum per map to /output/<id>.out.

Bounty: https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5

## Notes

Thirty-two nodes would allow Floyd-Warshall, but a single source
only needs Dijkstra with a binary heap, which does far less work.
Stale heap entries are skipped by comparing against the best
known distance, avoiding any decrease-key machinery. Adjacency
lists are built once at parse time; an early version rebuilt
them inside the loop and paid for it. Parallel roads and
self-loops need no special cases, unreachable towns print the
spec's sentinel rather than infinity, and only the distance is
reported, so no parent pointers are kept. Tested on a line
graph, a star, a full mesh, and a disconnected component.
