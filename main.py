import sys
sys.setrecursionlimit(10000)
def solve_one(U, sets):
    full = (1 << U) - 1
    uniq = list({s for s in sets if s})
    uniq.sort(key=lambda s: -bin(s).count("1"))
    kept = []
    for s in uniq:
        if any(s | k == k for k in kept):
            continue
        kept.append(s)
    sets = kept
    union = 0
    for s in sets:
        union |= s
    if union != full:
        return -1
    if full == 0:
        return 0
    by_elem = [[] for _ in range(U)]
    for s in sets:
        m = s
        while m:
            lsb = m & -m
            by_elem[lsb.bit_length() - 1].append(s)
            m ^= lsb
    max_cov = max(bin(s).count("1") for s in sets)
    uncovered, ub = full, 0
    while uncovered:
        best = max(sets, key=lambda s: bin(s & uncovered).count("1"))
        uncovered &= ~best
        ub += 1
    best_ans = [ub]
    def dfs(uncovered, chosen):
        if not uncovered:
            if chosen < best_ans[0]:
                best_ans[0] = chosen
            return
        need = bin(uncovered).count("1")
        lb = (need + max_cov - 1) // max_cov
        if chosen + lb >= best_ans[0]:
            return
        m, pick, pick_sets = uncovered, -1, None
        while m:
            lsb = m & -m
            e = lsb.bit_length() - 1
            cand = by_elem[e]
            if pick_sets is None or len(cand) < len(pick_sets):
                pick, pick_sets = e, cand
                if len(cand) <= 1:
                    break
            m ^= lsb
        for s in sorted(pick_sets, key=lambda s: -bin(s & uncovered).count("1")):
            dfs(uncovered & ~s, chosen + 1)
    dfs(full, 0)
    return best_ans[0]
def main():
    data = list(map(int, sys.stdin.read().split()))
    if not data:
        return
    it = iter(data)
    t = next(it)
    out = []
    for _ in range(t):
        try:
            U = next(it); M = next(it)
        except StopIteration:
            break
        sets = []
        for _ in range(M):
            k = next(it, 0)
            mask = 0
            for _ in range(k):
                mask |= 1 << next(it)
            sets.append(mask)
        out.append(str(solve_one(U, sets)))
    sys.stdout.write("\n".join(out))
if __name__ == "__main__":
    main()
