"""Week 4 – mutations and sequence alignment.

    mutation_effect("ATGGAGAAGTGG", "ATGGTGAAGTGG")   # missense E->V, acidic (−) -> aliphatic
    point_mutation_type("A", "G")                     # 'transition'
    needleman_wunsch("GCAT", "GAT")                   # score 2, GCAT / G-AT
"""
import pandas as pd

from .dna import clean, to_dna, translate
from .proteins import AA_CLASS, HP

PURINES, PYRIMIDINES = set("AG"), set("CTU")


# ---------------------------------------------------------------- making mutations (1-based positions)

def substitute(seq, pos, base):
    """Replace the base at position `pos` (1-based).  substitute('ATGGAG', 5, 'T') -> 'ATGGTG'"""
    s = clean(seq)
    return s[: pos - 1] + base.upper() + s[pos:]


def insert(seq, pos, bases):
    """Insert `bases` AFTER position `pos` (1-based; pos=0 inserts at the start)."""
    s = clean(seq)
    return s[:pos] + bases.upper() + s[pos:]


def delete(seq, pos, n=1):
    """Delete n bases starting at position `pos` (1-based)."""
    s = clean(seq)
    return s[: pos - 1] + s[pos - 1 + n:]


def point_mutation_type(old_base, new_base):
    """'transition' (purine<->purine or pyrimidine<->pyrimidine) or 'transversion'."""
    o, n = old_base.upper(), new_base.upper()
    same = ({o, n} <= PURINES) or ({o, n} <= PYRIMIDINES)
    return "transition" if same else "transversion"


# ---------------------------------------------------------------- effect on the protein

def mutation_effect(original, mutant, frame=0, show=True):
    """Translate both sequences (from `frame`) and classify the change:
    silent / missense / nonsense / stop-loss / frameshift / in-frame indel.
    For missense it reports the property change of each changed amino acid.
    Returns a dict; prints a short report if show=True."""
    a, b = to_dna(original), to_dna(mutant)
    pa, pb = translate(a, frame), translate(b, frame)
    diff = len(b) - len(a)
    changes = [(i + 1, x, y) for i, (x, y) in enumerate(zip(pa, pb)) if x != y]

    if diff % 3:
        kind = "frameshift"
    elif diff:
        kind = "in-frame insertion" if diff > 0 else "in-frame deletion"
    elif not changes:
        kind = "silent"
    elif any(y == "*" for _, _, y in changes):
        kind = "nonsense"
    elif any(x == "*" for _, x, _ in changes):
        kind = "stop-loss"
    else:
        kind = "missense"

    details = [f"{x}{i}{y}: {AA_CLASS.get(x, 'stop')} ({HP.get(x, '-')}) -> "
               f"{AA_CLASS.get(y, 'stop')} ({HP.get(y, '-')})" for i, x, y in changes]
    result = {"type": kind, "protein_before": pa, "protein_after": pb,
              "changes": changes, "property_changes": details}
    if show:
        print(f"{kind.upper()}\n before: {pa}\n after : {pb}")
        for d in details:
            print("  ", d)
    return result


# ---------------------------------------------------------------- Needleman–Wunsch

def needleman_wunsch(a, b, match=1, mismatch=-1, gap=-1, show=True):
    """Global alignment (course scoring: match +1, mismatch −1, gap −1).
    Returns dict(score, align_a, align_b, matrix as a DataFrame).
    needleman_wunsch('GCAT', 'GAT') -> score 2, 'GCAT' / 'G-AT'"""
    a, b = clean(a), clean(b)
    n, m = len(a), len(b)
    F = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n + 1):
        F[i][0] = i * gap
    for j in range(m + 1):
        F[0][j] = j * gap
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            s = match if a[i - 1] == b[j - 1] else mismatch
            F[i][j] = max(F[i - 1][j - 1] + s, F[i - 1][j] + gap, F[i][j - 1] + gap)

    # traceback
    ra, rb, i, j = "", "", n, m
    while i > 0 or j > 0:
        s = match if i and j and a[i - 1] == b[j - 1] else mismatch
        if i and j and F[i][j] == F[i - 1][j - 1] + s:
            ra, rb, i, j = a[i - 1] + ra, b[j - 1] + rb, i - 1, j - 1
        elif i and F[i][j] == F[i - 1][j] + gap:
            ra, rb, i = a[i - 1] + ra, "-" + rb, i - 1
        else:
            ra, rb, j = "-" + ra, b[j - 1] + rb, j - 1

    matrix = pd.DataFrame(F, index=["-"] + list(a), columns=["-"] + list(b))
    if show:
        bars = "".join("|" if x == y else " " for x, y in zip(ra, rb))
        print(f"score = {F[n][m]}\n{ra}\n{bars}\n{rb}")
    return {"score": F[n][m], "align_a": ra, "align_b": rb, "matrix": matrix}


def percent_identity(align_a, align_b):
    """% identical positions in an alignment (gaps count as mismatches)."""
    same = sum(x == y and x != "-" for x, y in zip(align_a, align_b))
    return 100 * same / len(align_a)
