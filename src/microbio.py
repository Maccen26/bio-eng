"""Week 5 – bacterial growth.  Time in HOURS everywhere (µ in 1/h).

    growth_rate_from_g(20/60)            # 2.08 1/h
    generations(1, 1e9)                  # 29.9
    time_to_reach(1, 1e9, g=20/60)       # 9.97 h
    inoculum(1e9, t=9.9, g=1)            # 1.05e6
"""
import math

LN2 = math.log(2)


def growth_rate_from_g(g):
    """µ = ln2 / g  [1/h], g in hours.  growth_rate_from_g(1) -> 0.693"""
    return LN2 / g


def generation_time(mu):
    """g = ln2 / µ  [h].  generation_time(1.386) -> 0.5 h"""
    return LN2 / mu


def growth_rate(N0, N, t):
    """µ = (ln N − ln N0) / t  [1/h] from two counts t hours apart.
    growth_rate(1e4, 1e7, 5) -> 1.38"""
    return (math.log(N) - math.log(N0)) / t


def cells_after(N0, t, mu=None, g=None):
    """N = N0·e^(µt).  Give µ [1/h] or g [h].  cells_after(1, 10, g=1/3) -> 1.07e9"""
    mu = mu if mu is not None else growth_rate_from_g(g)
    return N0 * math.exp(mu * t)


def generations(N0, N):
    """n = log2(N/N0).   generations(1, 1e9) -> 29.9  (NOT 9!)"""
    return math.log2(N / N0)


def time_to_reach(N0, N, mu=None, g=None):
    """t = ln(N/N0)/µ  [h].  time_to_reach(1, 1e9, g=20/60) -> 9.97 h"""
    mu = mu if mu is not None else growth_rate_from_g(g)
    return math.log(N / N0) / mu


def inoculum(N, t, mu=None, g=None):
    """N0 = N / e^(µt).  inoculum(1e9, 9.9, g=1) -> 1.05e6 cells/mL"""
    mu = mu if mu is not None else growth_rate_from_g(g)
    return N / math.exp(mu * t)


def growth_table(N0, t_end, g, step=1.0):
    """Quick table (list of (t, N)) for plotting exponential growth."""
    mu = growth_rate_from_g(g)
    n = int(t_end / step)
    return [(k * step, N0 * math.exp(mu * k * step)) for k in range(n + 1)]
