"""Cut a patch into pieces that stay on one sheet.

Every link gets a weight: how much more likely than not are its two ends on the same sheet, given the votes and the
climb between them (two tables of log-odds, learned once on PHerc0139, evidence.npz).  A fixed amount, ``strictness``,
is taken off every weight.  Then neighbours are joined, the strongest evidence first; the weight between two groups is
the SUM of all links between them, so one lucky link cannot tie two sheets together (greedy additive edge contraction).
"""
from __future__ import annotations

from importlib.resources import files

import numpy as np

from .fields import UNKNOWN
from .votes import ends

SHARE = np.array([0, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5, 0.55, 0.6, 0.65, 0.7, 0.75, 0.8, 0.85, 0.9, 0.95, 0.985, 1.001])
ASKED = np.array([1, 3, 6, 12, 24, 48, 10 ** 6])                 # classes of the number of votes
SCORE = np.array([0, 5, 10, 15, 22, 30, 40, 50, 70, 100, 150, 255])  # classes of the climb (x 50)


class Evidence:
    """votes[reach][asked, share] and climb[reach][score] = log-odds; prior[reach] = log-odds without any evidence"""

    def __init__(self, path=None):
        table = np.load(path or str(files("sheetvote") / "evidence.npz"))
        self.votes = {k: table[f"r{k}"] for k in (1, 3, 6)}
        self.climb = {k: table[f"f{k}"][:-1] for k in (1, 3, 6)}
        self.prior = {k: float(table[f"f{k}"][-1]) for k in (1, 3, 6)}


def weights(votes, climbs, evidence, strictness):
    """-> first place, second place, weight of every link; ``climbs`` None = votes only"""
    ok = votes["ok"]
    place = np.arange(ok.size).reshape(ok.shape)
    first, second, weight = [], [], []
    for link, yes in votes["yes"].items():
        a, b = ends(link)
        reach = max(map(abs, link))
        asked = (yes + votes["no"][link])[a]
        climb = np.full(asked.shape, UNKNOWN, "u1") if climbs is None else climbs[link][a]
        use = ok[a] & ok[b] & ((asked > 0) | (climb != UNKNOWN))
        n, s, y = asked[use], climb[use], yes[a][use]
        w = np.full(len(n), evidence.prior[reach])
        k = n > 0
        w[k] = evidence.votes[reach][np.searchsorted(ASKED, n[k], "right") - 1, np.searchsorted(SHARE, y[k] / n[k], "right") - 1]
        k = s != UNKNOWN
        w[k] += evidence.climb[reach][np.searchsorted(SCORE, s[k], "right") - 1]
        first.append(place[a][use])
        second.append(place[b][use])
        weight.append(w - strictness)
    return np.concatenate(first), np.concatenate(second), np.concatenate(weight)


def contract(n, a, b, w):
    """Greedy additive edge contraction.  -> group of every one of the n places"""
    group = np.arange(n)
    a, b = np.minimum(a, b), np.maximum(a, b)
    while len(a):
        key = a * n + b                                          # links between the same two groups become one: their sum
        order = np.argsort(key, kind="stable")
        key = key[order]
        new = np.flatnonzero(np.r_[True, key[1:] != key[:-1]])
        w = np.add.reduceat(w[order], new)
        a, b = a[order][new], b[order][new]
        best = np.full(n, -np.inf)
        np.maximum.at(best, a, w)
        np.maximum.at(best, b, w)
        join = (w > 0) & (w >= best[a]) & (w >= best[b])         # the best link of both of its groups
        if not join.any():
            break
        i, j = a[join], b[join]
        one = np.unique(i, return_index=True)[1]                 # every group joins at most once a round
        i, j = i[one], j[one]
        one = np.unique(j, return_index=True)[1]
        i, j = i[one], j[one]
        free = ~np.isin(i, j)
        to = np.arange(n)
        to[j[free]] = i[free]
        group = to[group]
        a, b = to[a], to[b]
        apart = a != b
        a, b, w = np.minimum(a, b)[apart], np.maximum(a, b)[apart], w[apart]
    return group


def pieces(votes, climbs, evidence, strictness, least=30, tracings=1):
    """-> number of the piece on every looked-at place, the biggest is 0, -1 = not confirmed

    ``least`` = smallest piece in places; ``tracings`` = other tracings that must lie on a place
    """
    ok = votes["ok"]
    group = contract(ok.size, *weights(votes, climbs, evidence, strictness))
    group[~ok.ravel() | (votes["count"].ravel() < tracings)] = -1
    size = np.bincount(group[group >= 0], minlength=ok.size)
    name = np.full(ok.size, -1)
    for number, g in enumerate(np.argsort(-size)):
        if size[g] < least:
            break
        name[g] = number
    return np.where(group >= 0, name[group], -1).reshape(ok.shape)
