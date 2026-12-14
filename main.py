"""Exact minimum vertex cover for a batch of graphs (N <= 40, T <= 64).

Reads the batch from /input/<id>.in (or MAKEFUN_INPUT_DIR) and writes one
integer per graph to /output/<id>.out.  Method: split each graph into
connected components, apply the leaf reduction (a degree-1 vertex is
covered by taking its neighbour), then solve each remaining core as a
maximum independent set, i.e. a maximum clique in the complement graph,
with a bitmask branch-and-bound whose bound is a greedy colouring of the
complement (a clique cover of the original).  A greedy minimum-degree
independent set seeds the bound.  Deterministic, standard library only.
"""

import os
import sys


def comp_solve(adj, comp, n):
    cost = 0
    rem = comp
    while True:
        m = rem
        leaf_nb = 0
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            m ^= lsb
            nb = adj[v] & rem
            if nb:
                if nb & (nb - 1) == 0:
                    leaf_nb = nb
                    break
            else:
                rem &= ~lsb
        if leaf_nb:
            cost += 1
            rem &= ~leaf_nb
            continue
        break
    if rem == 0:
        return cost
    if cost:
        first = rem & -rem
        seen = first
        frontier = first
        while frontier:
            nxt = 0
            m = frontier
            while m:
                lsb = m & -m
                m ^= lsb
                nxt |= adj[lsb.bit_length() - 1]
            frontier = nxt & rem & ~seen
            seen |= frontier
        if seen != rem:
            total = cost
            rest = rem
            while rest:
                c = rest & -rest
                frontier = c
                seen2 = c
                while frontier:
                    nxt = 0
                    m = frontier
                    while m:
                        lsb = m & -m
                        m ^= lsb
                        nxt |= adj[lsb.bit_length() - 1]
                    frontier = nxt & rest & ~seen2
                    seen2 |= frontier
                    c |= frontier
                rest &= ~c
                total += comp_solve(adj, c, n)
            return total
    k = rem.bit_count()
    r = rem
    best = 0
    while r:
        bv = -1
        bd = 99
        m = r
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            m ^= lsb
            d = (adj[v] & r).bit_count()
            if d < bd:
                bd = d
                bv = v
        best += 1
        r &= ~((1 << bv) | (adj[bv] & r))
    cadj = [0] * n
    m = rem
    while m:
        lsb = m & -m
        v = lsb.bit_length() - 1
        m ^= lsb
        cadj[v] = rem & ~adj[v] & ~lsb

    def expand(depth, p_all):
        nonlocal best
        verts = []
        colors = []
        p = p_all
        color = 0
        while p:
            color += 1
            avail = p
            while avail:
                lsb = avail & -avail
                v = lsb.bit_length() - 1
                verts.append(v)
                colors.append(color)
                p &= ~lsb
                avail &= ~lsb
                avail &= ~cadj[v]
        for i in range(len(verts) - 1, -1, -1):
            if depth + colors[i] <= best:
                return
            v = verts[i]
            new_p = p_all & cadj[v]
            if new_p:
                expand(depth + 1, new_p)
            elif depth + 1 > best:
                best = depth + 1
            p_all &= ~(1 << v)

    expand(0, rem)
    return cost + k - best


def solve_graph(adj, n):
    total = 0
    seen = 0
    for s in range(n):
        bit = 1 << s
        if seen & bit or adj[s] == 0:
            seen |= bit
            continue
        comp = bit
        frontier = bit
        seen |= bit
        while frontier:
            nxt = 0
            m = frontier
            while m:
                lsb = m & -m
                m ^= lsb
                nxt |= adj[lsb.bit_length() - 1]
            frontier = nxt & ~seen
            seen |= frontier
            comp |= frontier
        total += comp_solve(adj, comp, n)
    return total


def run(data):
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    out = []
    i = 1
    for _ in range(nums[0]):
        n = nums[i]
        m = nums[i + 1]
        i += 2
        adj = [0] * n
        seg = nums[i:i + 2 * m]
        i += 2 * m
        for u, v in zip(seg[0::2], seg[1::2]):
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        out.append(str(solve_graph(adj, n)))
    return ("\n".join(out) + "\n").encode()


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        names = [x for x in os.listdir(in_dir) if x.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = names[0]
        with open(os.path.join(in_dir, name), "rb") as f:
            data = f.read()
        result = run(data)
        out_name = name[:-3] + ".out"
        fd = os.open(os.path.join(out_dir, out_name),
                     os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
        try:
            os.write(fd, result)
        finally:
            os.close(fd)
    else:
        data = sys.stdin.buffer.read()
        if data:
            sys.stdout.buffer.write(run(data))


if __name__ == "__main__":
    main()
