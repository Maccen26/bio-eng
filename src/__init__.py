"""27020 Bioengineering exam library.

    from src import *          # all functions + constants (NA, kBT, R, ...) + units as `u`
    find("osmotic")            # search functions by keyword
    diffusion_time(100*u.um)   # 5.0 s

Modules: physics (W1), dna (W2), proteins (W3), evolution (W4), microbio (W5),
units (u), constants, converter.
"""
import inspect as _inspect

from . import constants as c
from . import units as u
from .constants import *            # noqa: F401,F403  NA, kB, R, kBT, RT, e, eps0, g, ...
from .constants import Constants    # noqa: F401  (old API)
from .converter import Converter    # noqa: F401  (old API)
from .physics import *              # noqa: F401,F403
from .dna import *                  # noqa: F401,F403
from .proteins import *             # noqa: F401,F403
from .evolution import *            # noqa: F401,F403
from .microbio import *             # noqa: F401,F403
from . import physics, dna, proteins, evolution, microbio

_MODULES = {"W1 physics": physics, "W2 dna": dna, "W3 proteins": proteins,
            "W4 evolution": evolution, "W5 microbio": microbio}


def show(x, sig=3):
    """Print a number or dict rounded to `sig` significant figures."""
    fmt = lambda v: f"{v:.{sig}g}" if isinstance(v, float) else v  # noqa: E731
    if isinstance(x, dict):
        for k, v in x.items():
            print(f"{k:>18}: {fmt(v)}")
    else:
        print(fmt(x))


def find(keyword=""):
    """Search all functions by name or docstring.  find('orf'), find('growth'), find() lists all."""
    k = keyword.lower()
    for label, mod in _MODULES.items():
        hits = [(n, f) for n, f in _inspect.getmembers(mod, _inspect.isfunction)
                if f.__module__ == mod.__name__ and not n.startswith("_")
                and (k in n.lower() or k in (f.__doc__ or "").lower())]
        if hits:
            print(f"── {label}")
            for n, f in hits:
                first = (f.__doc__ or "").strip().splitlines()[0]
                print(f"  {n}{_inspect.signature(f)}\n      {first}")
