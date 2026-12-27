# Solver eksak Set Cover Blitz untuk make.fun.
# Branch-and-bound atas bitmask: subset dominan dibuang, batas bawah dari
# packing elemen yang tidak bisa ditutup bersama dan dari gain maksimum,
# cabang pada elemen tak tertutup dengan pilihan subset paling sedikit.
import os
import sys

sys.setrecursionlimit(10000)


def solve_one(u, masks):
    full = (1 << u) - 1
    union = 0
    for m in masks:
        union |= m
    if union != full:
        return -1
    ordered = sorted({m for m in masks if m}, key=lambda m: -m.bit_count())
    keep = []
    for m in ordered:
        if not any(m & ~k == 0 for k in keep):
            keep.append(m)
    masks = keep
    if full in masks:
        return 1
    elem = [[] for _ in range(u)]
    for m in masks:
        x = m
        while x:
            b = x & -x
            elem[b.bit_length() - 1].append(m)
            x ^= b
    conflict = [0] * u
    for e in range(u):
        c = 0
        for m in elem[e]:
            c |= m
        conflict[e] = c
    unc = full
    best = 0
    while unc:
        m = max(masks, key=lambda s: (s & unc).bit_count())
        unc &= ~m
        best += 1
    seen = {}

    def dfs(unc, depth):
        nonlocal best
        if not unc:
            if depth < best:
                best = depth
            return
        if depth + 1 >= best:
            return
        prev = seen.get(unc)
        if prev is not None and prev <= depth:
            return
        seen[unc] = depth
        mg = 0
        for m in masks:
            g = (m & unc).bit_count()
            if g > mg:
                mg = g
        rem = unc.bit_count()
        lb = (rem + mg - 1) // mg
        if depth + lb >= best:
            return
        pack = 0
        rest = unc
        while rest:
            chosen = None
            x = rest
            while x:
                b = x & -x
                c = conflict[b.bit_length() - 1] & rest
                if chosen is None or c.bit_count() < chosen.bit_count():
                    chosen = c
                    if c.bit_count() <= 1:
                        break
                x ^= b
            pack += 1
            if depth + pack >= best:
                return
            rest &= ~chosen
        if pack > lb:
            lb = pack
        if depth + lb >= best:
            return
        branch = None
        x = unc
        while x:
            b = x & -x
            lst = elem[b.bit_length() - 1]
            if branch is None or len(lst) < len(branch):
                branch = lst
                if len(lst) <= 2:
                    break
            x ^= b
        for m in sorted(branch, key=lambda s: -(s & unc).bit_count()):
            dfs(unc & ~m, depth + 1)
            if depth + lb >= best:
                return

    dfs(full, 0)
    return best


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    t = nums[0]
    pos = 1
    out = []
    for _ in range(t):
        u = nums[pos]
        mcount = nums[pos + 1]
        pos += 2
        masks = []
        for _ in range(mcount):
            k = nums[pos]
            pos += 1
            mask = 0
            for e in nums[pos:pos + k]:
                mask |= 1 << e
            pos += k
            masks.append(mask)
        out.append(str(solve_one(u, masks)))
    return "\n".join(out) + "\n"


def main():
    try:
        names = [n for n in os.listdir("/input") if n.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = sorted(names)[0]
        with open("/input/" + name, "rb") as f:
            data = f.read()
        os.makedirs("/output", exist_ok=True)
        with open("/output/" + name[:-3] + ".out", "w") as f:
            f.write(solve(data))
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


main()
