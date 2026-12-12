"""Minimum spanning tree weight, fastest-solver entry.

Reads the single graph file in the input directory and writes the MST total
weight (or -1 when the graph is disconnected) to the output directory.

Method: Kruskal over edges packed into single integers
(weight << 32 | u << 16 | v; vertices are < 2**16), so the built-in sort
orders edges by weight with plain integer compares and the union-find scan
decodes endpoints with shifts. When every weight is small (< 8192, checked
exactly after a cheap sample), edges are counting-sorted into weight buckets
instead, which beats comparison sorting on many-repeated-weights inputs.
Self-loops are dropped while packing: they can never join a spanning tree,
so they should not cost sort or union-find work either.
Weights and the total are exact Python integers (answers pass 2**63).
"""
import os


def solve(data):
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if n == 1:
        return 0
    if m < n - 1:
        return -1
    us = nums[2::3]
    vs = nums[3::3]
    ws = nums[4::3]
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1

    if m > 4096 and max(ws[::64]) < 8192:
        mx = max(ws)
        if mx < 8192:
            buckets = [[] for _ in range(mx + 1)]
            for u, v, w in zip(us, vs, ws):
                if u != v:
                    buckets[w].append((u << 16) | v)
            for w, bucket in enumerate(buckets):
                for e in bucket:
                    u = e >> 16
                    v = e & 65535
                    ru = u
                    while parent[ru] != ru:
                        parent[ru] = parent[parent[ru]]
                        ru = parent[ru]
                    rv = v
                    while parent[rv] != rv:
                        parent[rv] = parent[parent[rv]]
                        rv = parent[rv]
                    if ru != rv:
                        if size[ru] < size[rv]:
                            ru, rv = rv, ru
                        parent[rv] = ru
                        size[ru] += size[rv]
                        total += w
                        taken += 1
                        if taken == need:
                            return total
            return -1

    edges = [(w << 32) | (u << 16) | v for u, v, w in zip(us, vs, ws) if u != v]
    edges.sort()
    for e in edges:
        u = (e >> 16) & 65535
        v = e & 65535
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += e >> 32
            taken += 1
            if taken == need:
                return total
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    ans = solve(data)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write(str(ans))


if __name__ == "__main__":
    main()
