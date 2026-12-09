# 64-Maze Blitz: fastest exact shortest-path solver for batches of grid mazes.
#
# Reads the single test file /input/<id>.in and writes one answer per maze
# to /output/<id>.out: the fewest 4-directional steps from 'S' to 'E',
# or -1 when 'E' cannot be reached. Standard input/output are not used.
#
# Method: bidirectional breadth-first search over a flat grid padded with
# walls. Each side keeps its own visited grid (a visited cell is turned
# into a wall in that side's copy, so the neighbour test is a single
# bytearray lookup), and one shared signed distance array records how far
# each cell is from its side (+d for the 'S' side, -d for the 'E' side).
# A level is always expanded whole; when a side generates a neighbour the
# other side already visited, the candidate path through that edge is
# recorded. The search stops as soon as the two depths reached sum to at
# least the best candidate found, which proves no shorter path is left
# undiscovered. Either side running out of frontier proves unreachability.
# No dicts, sets, tuples or per-cell objects: only flat bytearrays, one
# int list and two int queues.

import os

# Map every input byte to 1 (open: '.', 'S', 'E') or 0 (wall '#').
_TAB = bytes(1 if c in (46, 69, 83) else 0 for c in range(256))

_INF = 1 << 30


def _solve(rows, R, C):
    W = C + 2
    g0 = bytearray((R + 2) * W)
    s = -1
    e = -1
    for i, row in enumerate(rows):
        base = (i + 1) * W + 1
        g0[base:base + C] = row.translate(_TAB)
        j = row.find(b'S')
        if j >= 0:
            s = base + j
        j = row.find(b'E')
        if j >= 0:
            e = base + j
    gs = bytearray(g0)
    ge = bytearray(g0)
    gs[s] = 0
    ge[e] = 0
    dist = [0] * len(g0)
    dist[s] = 1
    dist[e] = -1
    qs = [s]
    qe = [e]
    hs = 0
    he = 0
    ds = 0
    de = 0
    best = _INF
    aps = qs.append
    ape = qe.append
    while True:
        if len(qs) - hs <= len(qe) - he:
            if hs >= len(qs):
                return -1 if best == _INF else best
            end = len(qs)
            nd = ds + 1
            nd1 = nd + 1
            while hs < end:
                p = qs[hs]
                hs += 1
                n = p - W
                if gs[n]:
                    if ge[n]:
                        gs[n] = 0
                        dist[n] = nd1
                        aps(n)
                    else:
                        c = nd - dist[n] - 1
                        if c < best:
                            best = c
                n = p + W
                if gs[n]:
                    if ge[n]:
                        gs[n] = 0
                        dist[n] = nd1
                        aps(n)
                    else:
                        c = nd - dist[n] - 1
                        if c < best:
                            best = c
                n = p - 1
                if gs[n]:
                    if ge[n]:
                        gs[n] = 0
                        dist[n] = nd1
                        aps(n)
                    else:
                        c = nd - dist[n] - 1
                        if c < best:
                            best = c
                n = p + 1
                if gs[n]:
                    if ge[n]:
                        gs[n] = 0
                        dist[n] = nd1
                        aps(n)
                    else:
                        c = nd - dist[n] - 1
                        if c < best:
                            best = c
            ds = nd
            if ds + de >= best:
                return best
        else:
            if he >= len(qe):
                return -1 if best == _INF else best
            end = len(qe)
            nd = de + 1
            nd1 = -(nd + 1)
            while he < end:
                p = qe[he]
                he += 1
                n = p - W
                if ge[n]:
                    if gs[n]:
                        ge[n] = 0
                        dist[n] = nd1
                        ape(n)
                    else:
                        c = nd + dist[n] - 1
                        if c < best:
                            best = c
                n = p + W
                if ge[n]:
                    if gs[n]:
                        ge[n] = 0
                        dist[n] = nd1
                        ape(n)
                    else:
                        c = nd + dist[n] - 1
                        if c < best:
                            best = c
                n = p - 1
                if ge[n]:
                    if gs[n]:
                        ge[n] = 0
                        dist[n] = nd1
                        ape(n)
                    else:
                        c = nd + dist[n] - 1
                        if c < best:
                            best = c
                n = p + 1
                if ge[n]:
                    if gs[n]:
                        ge[n] = 0
                        dist[n] = nd1
                        ape(n)
                    else:
                        c = nd + dist[n] - 1
                        if c < best:
                            best = c
            de = nd
            if ds + de >= best:
                return best


def main():
    names = os.listdir('/input')
    name = names[0]
    for n in names:
        if n.endswith('.in'):
            name = n
            break
    with open('/input/' + name, 'rb') as f:
        data = f.read()
    lines = data.split(b'\n')
    t = int(lines[0])
    idx = 1
    out = []
    for _ in range(t):
        rc = lines[idx].split()
        R = int(rc[0])
        C = int(rc[1])
        idx += 1
        out.append(str(_solve(lines[idx:idx + R], R, C)))
        idx += R
    os.makedirs('/output', exist_ok=True)
    cid = name[:-3] if name.endswith('.in') else name
    with open('/output/' + cid + '.out', 'wb') as f:
        f.write(('\n'.join(out) + '\n').encode())


main()
