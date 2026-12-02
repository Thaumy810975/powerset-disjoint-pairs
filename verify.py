#!/usr/bin/env python3
"""Verify constructions and independently enumerate small partitions."""

from math import comb


def formula_two(n):
    return (3**n - 2**(n + 1) + 1) // 2 - (2*n + 1) * 2**(n - 2) + comb(n, 2) + 2*n


def two_membership_construction(n):
    """The pair-support block, singleton blocks, and the remaining block."""
    yield {1, 2, 3}
    for vertex in range(2, n):
        yield {1 << vertex}
    yield {mask for mask in range(1, 1 << n) if mask.bit_count() >= 2 and mask != 3}


def near_full_construction(n):
    yield {1}
    yield {2}
    for last_vertex in range(2, n):
        block = set(range(1 << last_vertex, 1 << (last_vertex+1)))
        if last_vertex == 2:
            block.add(3)
        yield block


def verify_partition(n, blocks):
    """Read the whole partition and count unordered pairs via submasks."""
    full = (1 << n) - 1
    colors = {}
    memberships = [set() for _ in range(n)]
    for color, block in enumerate(blocks):
        assert block
        for a in block:
            assert 0 < a <= full and a not in colors
            colors[a] = color
            for i in range(n):
                if a & (1 << i):
                    memberships[i].add(color)
    assert len(colors) == full and len(set(colors.values())) == n
    disjoint_pairs = 0
    for a, color in colors.items():
        rest = full ^ a
        b = rest
        while b > a:
            if colors[b] == color:
                disjoint_pairs += 1
            b = (b-1) & rest
    return max(map(len, memberships)), disjoint_pairs


def has_better_partition(n, cap, target):
    """Enumerate partitions by restricted growth, pruning monotone bounds."""
    order = sorted(range(1, 1 << n), key=lambda a: (-a.bit_count(), a))
    block_supports = []
    blocks = []

    def visit(pos, seen_pairs):
        if pos == len(order):
            return len(blocks) == n
        if len(order) - pos < n - len(blocks):
            return False

        member = order[pos]
        for color in range(min(len(blocks) + 1, n)):
            new_block = color == len(blocks)
            if new_block:
                blocks.append([])
                block_supports.append(0)
            members = blocks[color]
            total = seen_pairs + sum(a & member == 0 for a in members)
            before = block_supports[color]
            block_supports[color] |= member
            feasible = total < target and all(
                sum(s & (1 << i) != 0 for s in block_supports) <= cap
                for i in range(n)
            )
            if feasible:
                members.append(member)
                better = visit(pos + 1, total)
                members.pop()
            else:
                better = False
            block_supports[color] = before
            if new_block:
                block_supports.pop()
                blocks.pop()
            if better:
                return True
        return False

    return visit(0, 0)


def main():
    for n in range(3, 12):
        for cap, expected, construct in (
            (2, formula_two(n), two_membership_construction),
            (n-1, 1, near_full_construction),
        ):
            result = verify_partition(n, list(construct(n)))
            if result != (cap, expected):
                raise ValueError((n, cap, expected, result))
        print(f"n = {n}: cap 2 gives {formula_two(n)}; cap {n-1} gives 1.")

    for n, m in ((3, 2), (4, 2), (4, 3)):
        expected = formula_two(n) if m == 2 else 1
        if has_better_partition(n, m, expected):
            raise ValueError(f"Found a lower count at n={n}, m={m}")
        print(f"Exhaustive minimum for n = {n}, m = {m}: {expected}.")
    print("PASS: constructions and small exact minima.")


if __name__ == "__main__":
    main()
