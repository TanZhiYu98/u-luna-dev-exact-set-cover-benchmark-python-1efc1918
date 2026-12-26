import os


def reduce_rows(R, rows):
    """Apply forced choices and dominance until stable. Returns (forced, R, rows)."""
    forced = 0
    while R:
        proj = {r & R for r in rows}
        proj.discard(0)
        # remove rows that are strict subsets of another row
        lst = sorted(proj, key=lambda x: -x.bit_count())
        keep = []
        for r in lst:
            for k in keep:
                if r & k == r:
                    break
            else:
                keep.append(r)
        rows = keep
        # sole provider of an element -> forced
        once = 0
        twice = 0
        for r in rows:
            twice |= once & r
            once |= r
        sole = once & ~twice
        if not sole:
            break
        chosen = 0
        for r in rows:
            if r & sole:
                chosen |= r
                forced += 1
        R &= ~chosen
    return forced, R, rows


def solve(U, rows):
    full = (1 << U) - 1
    cover = 0
    for r in rows:
        cover |= r
    if cover != full:
        return -1
    if full in rows:
        return 1
    F, R, rows = reduce_rows(full, rows)
    if not R:
        return F
    n = len(rows)
    rows.sort(key=lambda x: -x.bit_count())
    sizes = [r.bit_count() for r in rows]
    # P[b]: sum of the b largest row sizes
    P = [0] * (n + 1)
    for i in range(n):
        P[i + 1] = P[i] + sizes[i]
    all_rows = (1 << n) - 1

    # providers per element (as lists, already in descending row size)
    prov = {}
    pmask = {}
    e_bits = R
    while e_bits:
        low = e_bits & -e_bits
        e_bits ^= low
        providers = []
        m = 0
        for i, r in enumerate(rows):
            if r & low:
                providers.append(r)
                m |= 1 << i
        prov[low] = providers
        pmask[low] = m
    order = sorted(prov, key=lambda b: len(prov[b]))

    # packing lower bound
    used = 0
    pack = 0
    for b in order:
        m = pmask[b]
        if not m & used:
            used |= m
            pack += 1
    rc = R.bit_count()
    lb = 1
    while lb < n and P[lb] < rc:
        lb += 1
    L = max(pack, lb)

    # greedy upper bound
    H = 0
    Q = R
    while Q:
        best = 0
        bc = -1
        for r in rows:
            c = (r & Q).bit_count()
            if c > bc:
                bc = c
                best = r
        Q &= ~best
        H += 1

    fail = {}
    pc = int.bit_count

    def can(R, b):
        if not R:
            return True
        if b == 0 or pc(R) > P[b if b <= n else n]:
            return False
        if fail.get(R, 0) >= b:
            return False
        for e in order:
            if R & e:
                break
        if b == 1:
            for S in prov[e]:
                if S & R == R:
                    return True
            fail[R] = 1
            return False
        if b == 2:
            largest = sizes[0]
            for S in prov[e]:
                q = R & ~S
                if not q:
                    return True
                if pc(q) > largest:
                    continue
                # A second row must provide every element left by S.
                possible = all_rows
                while q and possible:
                    bit = q & -q
                    q ^= bit
                    possible &= pmask[bit]
                if possible:
                    return True
            fail[R] = 2
            return False
        lim = P[b - 1 if b - 1 <= n else n]
        cands = []
        for S in prov[e]:
            q = R & ~S
            if pc(q) <= lim:
                cands.append((pc(q), q))
        cands.sort()
        seen = set()
        for _, q in cands:
            if q in seen:
                continue
            seen.add(q)
            if can(q, b - 1):
                return True
        if fail.get(R, 0) < b:
            fail[R] = b
        return False

    for b in range(L, H):
        if can(R, b):
            return F + b
    return F + H


def main():
    din = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    dout = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = sorted(x for x in os.listdir(din) if x.endswith(".in"))[0]
    with open(os.path.join(din, name), "r") as f:
        tok = f.read().split()
    pos = 0
    T = int(tok[pos])
    pos += 1
    out = []
    for _ in range(T):
        U = int(tok[pos])
        M = int(tok[pos + 1])
        pos += 2
        rows = []
        for _ in range(M):
            k = int(tok[pos])
            m = 0
            for j in range(pos + 1, pos + 1 + k):
                m |= 1 << int(tok[j])
            pos += 1 + k
            rows.append(m)
        out.append(solve(U, rows))
    os.makedirs(dout, exist_ok=True)
    with open(os.path.join(dout, name[:-3] + ".out"), "w", encoding="utf-8", newline="\n") as f:
        f.write("".join("%d\n" % a for a in out))


if __name__ == "__main__":
    main()
