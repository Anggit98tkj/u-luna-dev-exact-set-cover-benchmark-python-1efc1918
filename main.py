import os
import sys
from heapq import nlargest

sys.setrecursionlimit(10000)


def solve_one(U, masks):
    full = (1 << U) - 1
    union = 0
    uniq = []
    seen = set()
    for m in masks:
        union |= m
        if m and m not in seen:
            seen.add(m)
            uniq.append(m)
    if union != full:
        return -1
    if full in seen:
        return 1
    # A subset contained in another subset is never strictly better
    # than the larger one, so drop dominated subsets.
    uniq.sort(key=int.bit_count, reverse=True)
    sets = []
    for m in uniq:
        for b in sets:
            if m & ~b == 0:
                break
        else:
            sets.append(m)
    # Subsets covering each element, largest first.
    cover = [[] for _ in range(U)]
    for m in sets:
        x = m
        while x:
            bit = x & -x
            cover[bit.bit_length() - 1].append(m)
            x ^= bit
    # conflict[e] holds every element sharing some subset with e.
    # Elements picked greedily so that no two share a subset each
    # need a different subset of any cover: a packing lower bound.
    conflict = [0] * U
    for e in range(U):
        c = 0
        for m in cover[e]:
            c |= m
        conflict[e] = c
    sizes = sorted((m.bit_count() for m in sets), reverse=True)
    prefix = [0]
    for s in sizes:
        prefix.append(prefix[-1] + s)

    # Greedy cover as an upper bound.
    rest = full
    upper = 0
    while rest:
        best = 0
        best_gain = -1
        for m in sets:
            gain = (m & rest).bit_count()
            if gain > best_gain:
                best_gain = gain
                best = m
        rest &= ~best
        upper += 1
    lower = (U + sizes[0] - 1) // sizes[0]
    while prefix[lower] < U:
        lower += 1
    if lower >= upper:
        return upper

    bits = [1 << e for e in range(U)]
    # Branch on the uncovered element with the fewest covering
    # subsets; scan elements in that order and take the first hit.
    elem_pairs = [(bits[e], cover[e])
                  for e in sorted(range(U), key=lambda e: len(cover[e]))]
    # Pack elements whose conflict set is smallest first.
    pack_pairs = [(bits[e], conflict[e]) for e in
                  sorted(range(U), key=lambda e: conflict[e].bit_count())]
    failed = {}

    # Iterative deepening from above: try to beat the greedy cover
    # by one subset, then by another, until a budget is proved
    # infeasible.  Two bounds prune the search: the packing bound
    # above, and the sum of the budget largest gains any subsets
    # still offer on the uncovered elements.
    def search(rest, budget):
        if not rest:
            return True
        if budget == 1:
            bit = rest & -rest
            for m in cover[bit.bit_length() - 1]:
                if m & rest == rest:
                    return True
            return False
        seen_budget = failed.get(rest)
        if seen_budget is not None and seen_budget >= budget:
            return False
        count = rest.bit_count()
        if prefix[budget] < count:
            failed[rest] = budget
            return False
        tmp = rest
        packed = 0
        for bit_e, conf in pack_pairs:
            if tmp & bit_e:
                packed += 1
                if packed > budget:
                    failed[rest] = budget
                    return False
                tmp &= ~conf
                if not tmp:
                    break
        gains = [(m & rest).bit_count() for m in sets]
        if sum(nlargest(budget, gains)) < count:
            failed[rest] = budget
            return False
        chosen = None
        for bit_e, lst in elem_pairs:
            if rest & bit_e:
                chosen = lst
                break
        branches = [m for _, m in sorted(
            (((m & rest).bit_count(), m) for m in chosen), reverse=True)]
        tried = []
        for m in branches:
            sub = m & rest
            for t in tried:
                if sub & ~t == 0:
                    break
            else:
                tried.append(sub)
                if search(rest & ~m, budget - 1):
                    return True
        if failed.get(rest, -1) < budget:
            failed[rest] = budget
        return False

    answer = upper
    for budget in range(upper - 1, lower - 1, -1):
        if search(full, budget):
            answer = budget
        else:
            break
    return answer


def main():
    data = None
    out_path = None
    try:
        names = os.listdir('/input')
    except OSError:
        names = []
    for name in names:
        if name.endswith('.in'):
            with open(os.path.join('/input', name), 'rb') as fh:
                data = fh.read()
            out_path = os.path.join('/output', name[:-3] + '.out')
            break
    if data is None:
        data = sys.stdin.buffer.read()
    nums = list(map(int, data.split()))
    if not nums:
        return
    pos = 1
    answers = []
    for _ in range(nums[0]):
        U = nums[pos]
        M = nums[pos + 1]
        pos += 2
        masks = []
        for _ in range(M):
            k = nums[pos]
            pos += 1
            mask = 0
            for j in range(pos, pos + k):
                mask |= 1 << nums[j]
            pos += k
            masks.append(mask)
        answers.append(str(solve_one(U, masks)))
    text = '\n'.join(answers) + '\n'
    if out_path is not None:
        os.makedirs('/output', exist_ok=True)
        with open(out_path, 'w') as fh:
            fh.write(text)
    else:
        sys.stdout.write(text)


if __name__ == '__main__':
    main()
