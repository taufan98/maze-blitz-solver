# 64-Maze Blitz Solver

A fast, exact shortest-path solver for batches of grid mazes, written in
Python 3.13 using only the standard library. Built for the make.fun bounty
"64-Maze Blitz: Fastest Python Solver Wins".

## What it does

`main.py` reads one test file, `/input/<id>.in`, and writes one answer per
maze to `/output/<id>.out`. Each answer is the fewest 4-directional steps
from `S` to `E`, or `-1` when `E` cannot be reached. Standard input and
output are not used.

Input format: line 1 holds `T` (1..64), the number of mazes. Each maze
starts with a line `R C`, followed by `R` lines of `C` characters:
`.` open cell, `#` wall, `S` start, `E` exit. Every maze has exactly one
`S` and one `E` on different cells, and moves never wrap around the grid
edges or cross diagonally.

## Algorithm

Bidirectional breadth-first search over a flat grid padded with walls.
Each side keeps its own visited grid (a visited cell is turned into a wall
in that side's copy, so the neighbour test is a single bytearray lookup),
and one shared signed distance array records each cell's distance from its
side. Levels are always expanded whole; when a side generates a neighbour
the other side already visited, the candidate path through that edge is
recorded. The search stops as soon as the two depths reached sum to at
least the best candidate found, which proves no shorter path is left
undiscovered. Either side running out of frontier proves the maze is
unreachable. No dicts, sets, tuples or per-cell objects are used — only
flat bytearrays, one integer list and two integer queues.

## Local check

With the bounty kit unpacked, the program can be graded on the public
examples the same way the server grades them:

```sh
node cli/makefun.mjs grade-local --kit <kit dir> --bot <this repository>
```

On the practice example (40 mazes, about 212,000 cells) it runs in roughly
55 ms wall time on this machine, including Python start-up — well inside
the 0.75 s per-test cap.

## License

MIT. See `LICENSE`.
