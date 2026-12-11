#!/usr/bin/env python3
"""Minimum spanning tree solver (Kruskal + union-find), exact integers.

Reads the graph from /input/<id>.in (the only file in /input) and writes
the MST total weight, or -1 when disconnected, to /output/<id>.out.
Python 3.13, standard library only.
"""

import os
from operator import itemgetter

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"


def main():
    names = os.listdir(INPUT_DIR)
    name = names[0]
    for cand in names:
        if cand.endswith(".in"):
            name = cand
            break
    in_path = os.path.join(INPUT_DIR, name)
    out_id = name[:-3] if name.endswith(".in") else name
    out_path = os.path.join(OUTPUT_DIR, out_id + ".out")

    with open(in_path, "rb") as f:
        data = f.read()

    # Split off n and m first: a single vertex is always connected (0),
    # whatever edges follow, so skip parsing the rest entirely.
    head = data.split(None, 2)
    n = int(head[0])
    if n == 1:
        ans = 0
    else:
        m = int(head[1])
        if m == 0:
            ans = -1
        else:
            # Flat integer list: [u0, v0, w0, u1, v1, w1, ...]
            nums = list(map(int, head[2].split()))
            # Build (u, v, w) triples with one C-speed pass over the flat
            # list, then sort by weight only (itemgetter key beats sorting
            # (w, u, v) tuples, which also compares endpoints on ties).
            it = iter(nums)
            edges = list(zip(it, it, it))
            edges.sort(key=itemgetter(2))

            parent = list(range(n))
            size = [1] * n
            p = parent
            sz = size
            total = 0
            taken = 0
            need = n - 1

            for u, v, w in edges:
                # find(u) with path halving, inlined
                ru = u
                while p[ru] != ru:
                    p[ru] = p[p[ru]]
                    ru = p[ru]
                rv = v
                while p[rv] != rv:
                    p[rv] = p[p[rv]]
                    rv = p[rv]
                if ru != rv:
                    if sz[ru] < sz[rv]:
                        ru, rv = rv, ru
                    p[rv] = ru
                    sz[ru] += sz[rv]
                    total += w
                    taken += 1
                    if taken == need:
                        break

            ans = total if taken == need else -1

    with open(out_path, "w") as f:
        f.write(str(ans))
        f.write("\n")


if __name__ == "__main__":
    main()
