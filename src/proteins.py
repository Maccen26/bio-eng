"""Week 3 – proteins.

    peptide_mass("FGKAEL")           # 663.77 g/mol
    peptide_charge("FGKAEL")         # +2 (very acidic pH)
    hp_sequence("YWEDKFRL")          # 'HHPPPHPH'
    rate_ratio(10, 25)               # 403  (barriers in kJ/mol)
"""
import math

from .constants import M_IgG, M_proton, M_water, kBT

# Free amino-acid molar masses [g/mol]. F G K A E L are the Exercise 6c values;
# the rest are standard textbook values (the exam gives you the ones you need).
AA_MASS = {
    "G": 75.067, "A": 89.094, "V": 117.15, "L": 131.175, "I": 131.17, "M": 149.21,
    "P": 115.13, "F": 165.192, "W": 204.23, "Y": 181.19, "C": 121.16, "S": 105.09,
    "T": 119.12, "N": 132.12, "Q": 146.15, "D": 133.10, "E": 147.130, "K": 146.19,
    "R": 174.20, "H": 155.16,
}

AA_CLASS = {
    **dict.fromkeys("DE", "acidic (−)"), **dict.fromkeys("KRH", "basic (+)"),
    **dict.fromkeys("FWY", "aromatic"), **dict.fromkeys("AVLIM", "aliphatic"),
    **dict.fromkeys("STNQC", "polar"), "G": "special (R = H)", "P": "special (cyclic)",
}

# HP model (course rule: aliphatic + aromatic -> H; charged + H-bonding -> P).
# G, P, C are ambiguous in the literature: here C, P -> H and G -> P.
HP = {**dict.fromkeys("AVLIMFWYCP", "H"), **dict.fromkeys("GSTNQDEKRH", "P")}

# Approximate textbook pKa values (beyond course; only for peptide_charge_at_pH)
PKA = {"Nterm": 9.0, "Cterm": 2.0, "D": 3.9, "E": 4.1, "H": 6.0, "C": 8.3,
       "Y": 10.1, "K": 10.5, "R": 12.5}


def _clean(seq):
    return "".join(ch for ch in str(seq).upper() if ch.isalpha())


# ---------------------------------------------------------------- sequence properties

def aa_info(seq):
    """Print class and HP letter of every residue."""
    for a in _clean(seq):
        print(f"{a}  {AA_CLASS[a]:<16} HP={HP[a]}  mass={AA_MASS[a]}")


def hp_sequence(seq):
    """Peptide -> HP model string.  hp_sequence('YWEDKFRL') -> 'HHPPPHPH'"""
    return "".join(HP[a] for a in _clean(seq))


def peptide_mass(seq, masses=None):
    """M = Σ free amino-acid masses − (n−1)·18.015  [g/mol].
    masses: optional dict to override AA_MASS with values given in the exam.
    peptide_mass('FGKAEL') -> 663.77"""
    m = {**AA_MASS, **(masses or {})}
    s = _clean(seq)
    return sum(m[a] for a in s) - (len(s) - 1) * M_water


def peptide_charge(seq, pH="acidic"):
    """Net charge in three regimes (course rule):
    'acidic'  -> +1 (N-term) + #K + #R + #H
    'neutral' -> #K + #R − #D − #E   (termini cancel, His ≈ 0)
    'basic'   -> −1 (C-term) − #D − #E − #Y − #C
    peptide_charge('FGKAEL') -> 2"""
    s = _clean(seq)
    n = s.count
    if pH == "acidic":
        return 1 + n("K") + n("R") + n("H")
    if pH == "neutral":
        return n("K") + n("R") - n("D") - n("E")
    if pH == "basic":
        return -1 - n("D") - n("E") - n("Y") - n("C")
    raise ValueError("pH must be 'acidic', 'neutral' or 'basic' (or use peptide_charge_at_pH)")


def peptide_charge_at_pH(seq, pH):
    """Henderson–Hasselbalch net charge at a numeric pH (approximate pKa, beyond course)."""
    s = _clean(seq)
    pos = [PKA["Nterm"]] + [PKA[a] for a in s if a in "KRH"]
    neg = [PKA["Cterm"]] + [PKA[a] for a in s if a in "DECY"]
    return sum(1 / (1 + 10 ** (pH - p)) for p in pos) - sum(1 / (1 + 10 ** (p - pH)) for p in neg)


def mz(mass, z):
    """Mass-to-charge (M + z·1.008)/z.   mz(663.77, 2) -> 332.9"""
    return (mass + z * M_proton) / z


# ---------------------------------------------------------------- enzymes & energy landscapes

def rate_ratio(dG1_kJ, dG2_kJ, RT_kJ=2.5):
    """k1/k2 = exp(−(ΔG‡1 − ΔG‡2)/RT).  Barriers in kJ/mol.
    rate_ratio(10, 25) -> 403 (step with barrier 10 is 403× faster)"""
    return math.exp(-(dG1_kJ - dG2_kJ) / RT_kJ)


def speedup(barrier_lowering_kJ, RT_kJ=2.5):
    """Rate increase when a barrier drops by ΔΔG‡ [kJ/mol].  speedup(10) -> 54.6"""
    return math.exp(barrier_lowering_kJ / RT_kJ)


def rate_limiting_step(levels):
    """Given energy levels along the path [valley, peak, valley, peak, ...] (kJ/mol),
    return (step_index, climb) of the largest valley→next-peak climb.
    rate_limiting_step([0, 30, 5, 20, -10, 40, -20]) -> (2, 50)"""
    climbs = [(i // 2, levels[i + 1] - levels[i]) for i in range(0, len(levels) - 1, 2)]
    return max(climbs, key=lambda c: c[1])


def haber_bosch_kJ_per_mol(GJ_per_ton=30, molar_mass=17):
    """Energy per mol NH3 for Haber–Bosch.  -> 510 kJ/mol"""
    return GJ_per_ton * 1e9 / (1e6 / molar_mass) / 1e3


def nitrogenase_kJ_per_mol(atp_per_nh3=8, kBT_per_atp=12, kBT_kJ_per_mol=2.5):
    """Energy per mol NH3 for nitrogenase.  -> 240 kJ/mol"""
    return atp_per_nh3 * kBT_per_atp * kBT_kJ_per_mol


def catalyst_mass_g(tons_per_hour=1, activity_umol_per_g_h=30_000, molar_mass=17):
    """Catalyst mass [g] to make `tons_per_hour` of product.  -> 1.96e6 g (≈ 2 t)"""
    mol_per_h = tons_per_hour * 1e6 / molar_mass
    return mol_per_h / (activity_umol_per_g_h * 1e-6)


# ---------------------------------------------------------------- polymers & folding

def entropic_force(R, contour_length, persistence_length, T_kBT=kBT):
    """f = 3 kBT R / (N l²),  l = 2·lp (Kuhn),  N = L/l   [N].
    entropic_force(5e-6, 10e-6, 50e-9) -> 6.2e-14 N (dsDNA, 60 fN)"""
    l = 2 * persistence_length
    N = contour_length / l
    return 3 * T_kBT * R / (N * l**2)


def force_ratio(lp_a, lp_b, L_a=1.0, L_b=1.0):
    """f_a / f_b at the same R (and T): (N_b l_b²)/(N_a l_a²) = (L_b l_b)/(L_a l_a).
    ssDNA vs dsDNA: force_ratio(2.2e-9, 50e-9) -> 22.7"""
    return (L_b * 2 * lp_b) / (L_a * 2 * lp_a)


def folding_entropy(N_residues, nu=3, RT_J=2.5e3):
    """TΔS = N·RT·ln ν  [J/mol] lost on folding.  folding_entropy(100) -> 2.75e5 J/mol"""
    return N_residues * RT_J * math.log(nu)


def levinthal_time_years(N_residues, states=3, time_per_state_s=1e-9):
    """Time to try every conformation [years].  levinthal_time_years(100) -> 1.6e31"""
    return states**N_residues * time_per_state_s / 3.156e7


# ---------------------------------------------------------------- libraries & synthesis

def n_single_mutants(n):
    """19·n.   n_single_mutants(25) -> 475"""
    return 19 * n


def n_double_mutants(n):
    """C(n,2)·19².   n_double_mutants(25) -> 108300"""
    return math.comb(n, 2) * 19**2


def n_k_mutants(n, k):
    """C(n,k)·19^k – all variants with exactly k mutations."""
    return math.comb(n, k) * 19**k


def synthesis_yield(n_couplings, p=0.99):
    """Fraction correct full-length peptide = p^n.  synthesis_yield(68) -> 0.505"""
    return p**n_couplings


def max_peptide_length(p=0.99, min_yield=0.5):
    """Largest n with p^n > min_yield.  max_peptide_length() -> 68"""
    return math.floor(math.log(min_yield) / math.log(p))


def n_peptide_species(n_couplings):
    """Each coupling works or fails -> up to 2^n species.  2**68 = 3e20"""
    return 2**n_couplings


# ---------------------------------------------------------------- toxins & antibodies

def ld50_subjects(dose_mg, ld50_mg_per_kg, body_mass_kg):
    """How many subjects a dose kills with 50 % probability.
    ld50_subjects(290, 0.389, 80) -> 9.3 ; ld50_subjects(290, 0.389, 0.025) -> 29820"""
    return dose_mg / (ld50_mg_per_kg * body_mass_kg)


def weighted_molar_mass(molar_masses, percents):
    """Σ M_i p_i / Σ p_i  (divide by the RELEVANT percent, not 100).
    weighted_molar_mass([50,30,14,9.5,28], [38.46,19.48,4.3,17.8,13.2]) -> 33.3 (kDa)"""
    return sum(m * p for m, p in zip(molar_masses, percents)) / sum(percents)


def antivenom_vials(venom_mg, toxin_molar_mass, fraction_injected=0.5,
                    antibodies_per_toxin=4, antibody_molar_mass=M_IgG, g_per_vial=1.0):
    """Antivenom dose. toxin_molar_mass in g/mol (33.3 kDa = 33315). Returns a dict.
    antivenom_vials(290, 33315) -> 2.61 g antibody -> 3 vials"""
    mol_toxin = venom_mg * 1e-3 * fraction_injected / toxin_molar_mass
    mol_ab = mol_toxin * antibodies_per_toxin
    grams = mol_ab * antibody_molar_mass
    return {"mol_toxin": mol_toxin, "mol_antibody": mol_ab,
            "grams_antibody": grams, "vials": math.ceil(grams / g_per_vial)}
