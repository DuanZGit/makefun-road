import os
from _heapq import heapify, heappop, heappush


def solve(n, m, hubs, vals, pos):
    # Build adjacency: one packed integer per road, (w << 13) | v.
    adj = [[] for _ in range(n)]
    end = pos + 3 * m
    if m:
        us = vals[pos:end:3]
        vs = vals[pos + 1:end:3]
        ws = vals[pos + 2:end:3]
        for u, v, w in zip(us, vs, ws):
            adj[u].append((w << 13) | v)

    INF = 1 << 62
    dist = [INF] * n
    heap = list(hubs)
    for s in hubs:
        dist[s] = 0
    if len(heap) > 1:
        heapify(heap)

    push = heappush
    pop = heappop
    count = 0
    total = 0
    while heap:
        x = pop(heap)
        d = x >> 13
        u = x & 8191
        if d != dist[u]:
            continue
        count += 1
        total += d
        dist[u] = -1
        for e in adj[u]:
            v = e & 8191
            nd = d + (e >> 13)
            if nd < dist[v]:
                dist[v] = nd
                push(heap, (nd << 13) | v)
    return count, total, end


def main():
    indir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = os.listdir(indir)
    name = None
    for cand in names:
        if cand.endswith(".in"):
            name = cand
            break
    if name is None:
        name = names[0]
    with open(os.path.join(indir, name), "rb") as f:
        data = f.read()
    vals = list(map(int, data.split()))
    pos = 0
    t = vals[pos]
    pos += 1
    out = []
    for _ in range(t):
        n = vals[pos]
        m = vals[pos + 1]
        s = vals[pos + 2]
        pos += 3
        hubs = vals[pos:pos + s]
        pos += s
        count, total, pos = solve(n, m, hubs, vals, pos)
        out.append("%d %d\n" % (count, total))
    if name.endswith(".in"):
        outname = name[:-3] + ".out"
    else:
        outname = name + ".out"
    with open(os.path.join(outdir, outname), "w", encoding="utf-8", newline="\n") as f:
        f.write("".join(out))


main()
