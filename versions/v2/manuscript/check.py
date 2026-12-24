"""Exact enumeration on P^1(F_17), with 17 denoting infinity."""
from itertools import combinations, product
from collections import Counter

if not __debug__:
    raise RuntimeError("Run Python with assertions enabled")
q = 17
X = range(q + 1)
F = range(q)
coords = [(u, 1) for u in F] + [(1, 0)]
pairs = list(combinations(X, 2))
forms = [(1, b, c) for b, c in product(F, repeat=2) if (b*b-c) % q]
forms += [(0, 1, c) for c in F]
assert len(forms) == 289
bad = set()
witness = frozenset([0, 1, 4, 8, 11, 16])
counts = Counter()
for a, b, c in forms:
    edges = []
    for i, j in pairs:
        u, s = coords[i]
        v, t = coords[j]
        if (a*u*v + b*(u*t + v*s) + c*s*t) % q == 0:
            edges.append(frozenset((i, j)))
    assert len(set().union(*edges)) == 2 * len(edges)
    counts[sum(e <= witness for e in edges)] += 1
    bad.update(e | f | g for e, f, g in combinations(edges, 3))
print("Witness pair multiplicities", sorted(counts.items()))
good = {frozenset(s) for s in combinations(X, 6)} - bad
assert witness in good
assert len(good) == 4896 and sum(q not in s for s in good) == 3264
print("Six points, projective and affine", len(good), sum(q not in s for s in good))
seven = [s for s in combinations(X, 7)
         if all(frozenset(t) in good for t in combinations(s, 6))]
assert not seven
print("Seven points", len(seven))

def action(a, b, c, d):
    for x, y in coords:
        den = (c*x+d*y) % q
        yield (a*x+b*y)*pow(den, -1, q) % q if den else q

group = {tuple(action(a, b, c, d)) for a, b, c, d in product(F, repeat=4)
         if (a*d-b*c) % q}
assert len(group) == 4896

def orbit(s):
    return {frozenset(g[i] for i in s) for g in group}

assert orbit([q, 0, 1, 2, 3, 5]) == good
colors = {}
for t in (2, 3, 4):
    for s in orbit([q, 0, 1, t]):
        assert s not in colors
        colors[s] = "ABC"[t-2]
assert len(colors) == 3060

def profile(s):
    return "".join(sorted(colors[frozenset(s)-{i}] for i in s))

five = set()
for a, b, size, label, allowed in [
        (2, 3, 2448, "AABBC", [5, 7, 13, 15]),
        (2, 5, 1224, "ACCCC", [3, 7, 9, 15]),
        (2, 6, 2448, "ABBCC", [15, 16]),
        (3, 7, 2448, "BBBCC", [2, 10, 11, 14])]:
    s = frozenset([q, 0, 1, a, b])
    images = orbit(s)
    assert len(images) == size and five.isdisjoint(images)
    five.update(images)
    assert all(profile(t) == label for t in images)
    assert [x for x in F if s | {x} in good] == allowed
    print(a, b, label, size, allowed)
assert len(five) == 8568
s = frozenset([q, 0, 1, 2, 3, 5])
print("Deletion profiles", [(i, profile(s-{i})) for i in sorted(s)])
assert all(sum(profile(t - {i}) == "ACCCC" for i in t) == 1 for t in good)
affine = {t for t in good if q not in t}
classes = set()
for pole in set(F) - s:
    image = {0} | {pow(x - pole, -1, q) for x in s if x != q}
    family = {frozenset((a*x + b) % q for x in image)
              for a in range(1, q) for b in F}
    assert len(family) == 272 and classes.isdisjoint(family)
    classes.update(family)
assert classes == affine
print("Affine classes of size 272", len(classes)//272)
extensions = Counter(sum(t | {i} in affine for i in F if i not in t)
                     for t in five if q not in t)
assert extensions == {1: 272, 2: 1496, 3: 1360, 4: 3060}
print("Affine extension frequencies", sorted(extensions.items()))
