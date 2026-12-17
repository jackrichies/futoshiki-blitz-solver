import os
import sys

LAYOUT = {}


def layout(n):
    got = LAYOUT.get(n)
    if got is not None:
        return got
    peers = []
    for r in range(n):
        for c in range(n):
            ps = [r * n + k for k in range(n) if k != c]
            ps += [k * n + c for k in range(n) if k != r]
            peers.append(tuple(ps))
    units = []
    for r in range(n):
        units.append(tuple(r * n + k for k in range(n)))
    for c in range(n):
        units.append(tuple(k * n + c for k in range(n)))
    got = (tuple(peers), tuple(units))
    LAYOUT[n] = got
    return got


def solve(n, givens, edges):
    m = n * n
    full = (1 << n) - 1
    peers, units = layout(n)
    adj = [[] for _ in range(m)]
    lo = [1] * m
    hi = [n] * m
    for a, b in edges:
        adj[a].append((b, 1))
        adj[b].append((a, 0))
    # Longest inequality chains bound every cell before search starts.
    moved = True
    while moved:
        moved = False
        for a, b in edges:
            if lo[b] <= lo[a]:
                lo[b] = lo[a] + 1
                moved = True
            if hi[a] >= hi[b]:
                hi[a] = hi[b] - 1
                moved = True
    dom = [0] * m
    for i in range(m):
        g = givens[i]
        if g:
            dom[i] = 1 << (g - 1)
        else:
            dom[i] = ((1 << (hi[i] - lo[i] + 1)) - 1) << (lo[i] - 1)
    degree = [len(adj[i]) for i in range(m)]
    adj = [tuple(links) for links in adj]

    def propagate(d, stack):
        inq = bytearray(m)
        for i in stack:
            inq[i] = 1
        while True:
            while stack:
                i = stack.pop()
                inq[i] = 0
                di = d[i]
                if not di:
                    return False
                if di & (di - 1) == 0:
                    for p in peers[i]:
                        dp = d[p]
                        if dp & di:
                            dp &= ~di
                            if not dp:
                                return False
                            d[p] = dp
                            if not inq[p]:
                                inq[p] = 1
                                stack.append(p)
                shrank = False
                for j, greater in adj[i]:
                    dj = d[j]
                    if greater:
                        # i < j: j sits above i's floor, i below j's ceiling.
                        low = di & -di
                        ndj = dj & (full ^ ((low << 1) - 1))
                        ceil = 1 << (dj.bit_length() - 1)
                        ndi = di & (ceil - 1)
                    else:
                        # j < i: mirror image of the case above.
                        low = dj & -dj
                        ndi = di & (full ^ ((low << 1) - 1))
                        ceil = 1 << (di.bit_length() - 1)
                        ndj = dj & (ceil - 1)
                    if ndj != dj:
                        if not ndj:
                            return False
                        d[j] = ndj
                        if not inq[j]:
                            inq[j] = 1
                            stack.append(j)
                    if ndi != di:
                        if not ndi:
                            return False
                        di = ndi
                        shrank = True
                if shrank:
                    d[i] = di
                    if not inq[i]:
                        inq[i] = 1
                        stack.append(i)
            # Hidden singles: a value with one home in a row or column.
            placed = False
            for unit in units:
                ones = 0
                twice = 0
                for i in unit:
                    di = d[i]
                    twice |= ones & di
                    ones |= di
                hidden = ones & ~twice
                if not hidden:
                    continue
                for i in unit:
                    hit = d[i] & hidden
                    if hit and hit != d[i]:
                        if hit & (hit - 1):
                            return False
                        d[i] = hit
                        placed = True
                        if not inq[i]:
                            inq[i] = 1
                            stack.append(i)
            if not placed:
                return True

    def search(d, stack):
        if not propagate(d, stack):
            return None
        pick = -1
        pick_bits = 99
        pick_deg = -1
        for i in range(m):
            bits = d[i].bit_count()
            if bits > 1 and (bits < pick_bits or
                             (bits == pick_bits and degree[i] > pick_deg)):
                pick = i
                pick_bits = bits
                pick_deg = degree[i]
                if bits == 2 and degree[i] >= 3:
                    break
        if pick < 0:
            return d
        rest = d[pick]
        while rest:
            bit = rest & -rest
            rest ^= bit
            child = d.copy()
            child[pick] = bit
            got = search(child, [pick])
            if got is not None:
                return got
        return None

    return search(dom, list(range(m)))


def run(data):
    nums = list(map(int, data.split()))
    pos = 0
    total = nums[pos]
    pos += 1
    out = []
    for _ in range(total):
        n = nums[pos]
        k = nums[pos + 1]
        pos += 2
        cells = n * n
        givens = nums[pos:pos + cells]
        pos += cells
        edges = []
        for _ in range(k):
            r1, c1, r2, c2 = nums[pos:pos + 4]
            pos += 4
            edges.append((r1 * n + c1, r2 * n + c2))
        solved = solve(n, givens, edges)
        vals = [str(d.bit_length()) for d in solved]
        for r in range(n):
            out.append(" ".join(vals[r * n:(r + 1) * n]))
    return "\n".join(out) + "\n"


def main():
    names = []
    if os.path.isdir("/input"):
        names = [x for x in sorted(os.listdir("/input"))
                 if x.endswith(".in")]
    if not names:
        sys.stdout.write(run(sys.stdin.buffer.read()))
        return
    os.makedirs("/output", exist_ok=True)
    for name in names:
        with open("/input/" + name, "rb") as fh:
            answer = run(fh.read())
        with open("/output/" + name[:-3] + ".out", "w") as fh:
            fh.write(answer)


if __name__ == "__main__":
    main()
