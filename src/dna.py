"""Week 2 – DNA, the genetic code and information.  Sequence work uses Biopython.

    translate("AUGGUCUAG")          # 'MV*'
    reverse_complement("ATGC")      # 'GCAT'
    n_encodings("MVRVAINGFG*")      # 221184
    longest_orf(seq)                # {'length_aa': 32, ...}
"""
import math
import re

from Bio.Data import CodonTable
from Bio.Seq import Seq
from Bio.SeqUtils import seq3

from .constants import NA

_TABLE = CodonTable.unambiguous_dna_by_id[1]          # standard code
STOP_CODONS = list(_TABLE.stop_codons)                # ['TAA', 'TAG', 'TGA']
START_CODON = "ATG"

# codon (DNA) -> one-letter amino acid ('*' = stop)
AA_OF = dict(_TABLE.forward_table, **{c: "*" for c in STOP_CODONS})
# amino acid -> list of DNA codons
CODONS_FOR = {}
for _c, _aa in AA_OF.items():
    CODONS_FOR.setdefault(_aa, []).append(_c)

AA_NAMES = {
    "A": "Alanine", "R": "Arginine", "N": "Asparagine", "D": "Aspartate",
    "C": "Cysteine", "E": "Glutamate", "Q": "Glutamine", "G": "Glycine",
    "H": "Histidine", "I": "Isoleucine", "L": "Leucine", "K": "Lysine",
    "M": "Methionine", "F": "Phenylalanine", "P": "Proline", "S": "Serine",
    "T": "Threonine", "W": "Tryptophan", "Y": "Tyrosine", "V": "Valine",
    "*": "Stop",
}


# ---------------------------------------------------------------- basics

def clean(seq):
    """Uppercase and strip spaces, newlines, digits and dashes."""
    return re.sub(r"[^A-Za-z*]", "", str(seq)).upper()


def is_rna(seq):
    return "U" in clean(seq)


def to_dna(seq):
    """RNA -> DNA (U -> T)."""
    return clean(seq).replace("U", "T")


def to_rna(seq):
    """DNA -> RNA (T -> U).  Same as transcribe()."""
    return clean(seq).replace("T", "U")


def transcribe(dna):
    """DNA coding strand -> mRNA.  transcribe('ATGGTC') -> 'AUGGUC'"""
    return str(Seq(to_dna(dna)).transcribe())


def complement(seq):
    """Base-pair complement (same direction). complement('ATGC') -> 'TACG'"""
    s = clean(seq)
    out = str(Seq(to_dna(s)).complement())
    return out.replace("T", "U") if "U" in s else out


def reverse_complement(seq):
    """Other strand read 5'->3'.  reverse_complement('ATGC') -> 'GCAT'"""
    s = clean(seq)
    out = str(Seq(to_dna(s)).reverse_complement())
    return out.replace("T", "U") if "U" in s else out


def codons(seq, frame=0):
    """Split into triplets from position `frame` (0, 1, 2).
    codons('ATGGTCTAG') -> ['ATG', 'GTC', 'TAG']"""
    s = clean(seq)[frame:]
    return [s[i:i + 3] for i in range(0, len(s) - 2, 3)]


def translate(seq, frame=0, to_stop=False, three_letter=False):
    """DNA or RNA -> protein (one-letter, '*' = stop).
    translate('AUGGUCUAG') -> 'MV*' ; translate(..., three_letter=True) -> 'Met-Val-Ter'
    to_stop=True stops at the first stop codon."""
    s = to_dna(seq)[frame:]
    s = s[: len(s) - len(s) % 3]
    prot = str(Seq(s).translate(to_stop=to_stop))
    if three_letter:
        return "-".join(seq3(a) for a in prot)
    return prot


def codon_to_aa(codon):
    """One codon (DNA or RNA) -> one-letter amino acid.  codon_to_aa('GAG') -> 'E'"""
    return AA_OF[to_dna(codon)]


def codons_for(aa, rna=False):
    """All codons for one amino acid ('*' = stop).  codons_for('R') -> 6 codons."""
    cs = sorted(CODONS_FOR[aa.upper()])
    return [c.replace("T", "U") for c in cs] if rna else cs


def n_codons(aa):
    """Number of codons for an amino acid.  n_codons('L') -> 6"""
    return len(CODONS_FOR[aa.upper()])


def aa_name(aa):
    """'E' -> 'Glutamate (Glu)'."""
    aa = aa.upper()
    return f"{AA_NAMES[aa]} ({seq3(aa)})"


def codon_table(rna=True):
    """Print the codon table grouped by amino acid."""
    for aa in sorted(CODONS_FOR, key=lambda a: (a == "*", AA_NAMES[a])):
        print(f"{aa}  {AA_NAMES[aa]:<14} {n_codons(aa)}  {' '.join(codons_for(aa, rna))}")


# ---------------------------------------------------------------- counting encodings & codes

def n_encodings(peptide):
    """Number of DNA sequences that encode a peptide = product of codon counts.
    Put '*' at the end to include the stop codon (×3).
    n_encodings('MVRVAINGFG*') -> 221184"""
    return math.prod(n_codons(a) for a in clean(peptide))


def reverse_translate(peptide, rna=False):
    """One possible DNA (or RNA) sequence for a peptide (first codon alphabetically)."""
    s = "".join(codons_for(a)[0] for a in clean(peptide))
    return s.replace("T", "U") if rna else s


def min_codon_length(n_bases, n_symbols=20):
    """Smallest codon length L with n_bases**L >= n_symbols.
    min_codon_length(2) -> 5 ; min_codon_length(4) -> 3.  Use n_symbols=21 to also need a stop."""
    L = 1
    while n_bases**L < n_symbols:
        L += 1
    return L


def sequence_space(length, alphabet=4):
    """Number of possible sequences = alphabet**length.
    alphabet: 4 (DNA/RNA), 20 (protein) or 'dna'/'protein'.  sequence_space(4, 20) -> 160000"""
    a = {"dna": 4, "rna": 4, "protein": 20}.get(str(alphabet).lower(), alphabet)
    return a**length


# ---------------------------------------------------------------- ORFs

def orf_probability(L_aa):
    """P(random DNA, one frame, contains an ORF of exactly L aa) =
    (1/64)·(61/64)^(L−1)·(3/64).  Stop not counted.  orf_probability(30) -> 1.82e-4"""
    return (1 / 64) * (61 / 64) ** (L_aa - 1) * (3 / 64)


def expected_orfs(L_aa, genome_bp, strands=2):
    """Expected chance ORFs = strands × genome_bp × P.
    expected_orfs(30, 4e6) -> ~1456 ; expected_orfs(300, 4e6) -> ~0.003"""
    return strands * genome_bp * orf_probability(L_aa)


def find_orfs(seq, both_strands=True, min_aa=1):
    """Find all ORFs (ATG ... stop, same frame). Returns a list of dicts sorted longest first:
    strand ('+' or '-'), frame, start (0-based index on that strand), length_aa (stop not
    counted), protein.  Every ATG counts as a start (also nested ones)."""
    s = to_dna(seq)
    strands = [("+", s)] + ([("-", reverse_complement(s))] if both_strands else [])
    found = []
    for name, st in strands:
        for i in range(len(st) - 2):
            if st[i:i + 3] != START_CODON:
                continue
            for j in range(i, len(st) - 2, 3):
                if st[j:j + 3] in STOP_CODONS:
                    n = (j - i) // 3
                    if n >= min_aa:
                        found.append({"strand": name, "frame": i % 3, "start": i,
                                      "length_aa": n, "protein": translate(st[i:j])})
                    break
    return sorted(found, key=lambda o: -o["length_aa"])


def longest_orf(seq, both_strands=True):
    """The longest ORF (dict) or None.  Exercise 2d -> 32 aa."""
    orfs = find_orfs(seq, both_strands)
    return orfs[0] if orfs else None


# ---------------------------------------------------------------- PCR & base composition

def pcr_copies(N0, cycles, efficiency=1.0):
    """N = N0·(1+E)^n  (perfect PCR: E = 1 → N0·2^n).  pcr_copies(10, 25) -> 3.4e8"""
    return N0 * (1 + efficiency) ** cycles


def pcr_cycles_needed(N0, N, efficiency=1.0):
    """Cycles to go from N0 to N copies.  pcr_cycles_needed(1, 1e12) -> 39.9"""
    return math.log(N / N0) / math.log(1 + efficiency)


def base_composition(A=None, T=None, G=None, C=None):
    """Chargaff: give one percentage, get all four (%A=%T, %G=%C).
    base_composition(A=30) -> {'A': 30, 'T': 30, 'G': 20, 'C': 20}"""
    if A is None and T is not None: A = T
    if G is None and C is not None: G = C
    if A is not None: G = 50 - A
    else: A = 50 - G
    return {"A": A, "T": A, "G": G, "C": G}


def gc_content(seq):
    """Fraction G+C in a sequence."""
    s = to_dna(seq)
    return (s.count("G") + s.count("C")) / len(s)


# ---------------------------------------------------------------- information content

def bits_needed(n_values):
    """⌈log2 N⌉ bits to store one of N values / a copy number up to N.
    bits_needed(20) -> 5 ; bits_needed(300000) -> 19"""
    return math.ceil(math.log2(n_values))


def dna_bytes(bp):
    """Information in DNA: 2 bits per bp, /8 -> bytes.  dna_bytes(4.6e6) -> 1.15e6 bytes"""
    return bp * 2 / 8


def protein_bytes(n_aa):
    """5 bits per amino acid -> bytes."""
    return n_aa * 5 / 8


def transcriptome_bytes(n_transcripts, length_nt, max_copy):
    """n × (2·length + ⌈log2 max_copy⌉) / 8.  transcriptome_bytes(1800, 1000, 3) -> 4.5e5"""
    return n_transcripts * (2 * length_nt + bits_needed(max_copy)) / 8


def proteome_bytes(n_proteins, length_aa, max_copy):
    """n × (5·length + ⌈log2 max_copy⌉) / 8.  proteome_bytes(2300, 300, 3e5) -> 4.4e5"""
    return n_proteins * (5 * length_aa + bits_needed(max_copy)) / 8


def metabolome_bytes(n_species, max_copy):
    """n × (⌈log2 n⌉ + ⌈log2 max_copy⌉) / 8.  metabolome_bytes(100, 1e8) -> 425"""
    return n_species * (bits_needed(n_species) + bits_needed(max_copy)) / 8


def data_density_GB_per_m3(n_bytes, volume_m3):
    """Data density [GB/m³].  data_density_GB_per_m3(1.15e6, 1e-18) -> 1.15e15"""
    return n_bytes / 1e9 / volume_m3


def ribosomes_needed(n_proteins, length_aa, doubling_time_s, aa_per_s=15):
    """N_ribo = proteins × length / (doubling time × speed).
    ribosomes_needed(3e6, 300, 24*60) -> 41667"""
    return n_proteins * length_aa / (doubling_time_s * aa_per_s)


def molecules_to_molar(N, volume_L=1e-15):
    """c = N / (NA·V) [mol/L].  Default V = 1 µm³ = 1e-15 L.  molecules_to_molar(1e8) -> 0.166 M"""
    return N / (NA * volume_L)


def molar_to_molecules(c_molar, volume_L=1e-15):
    """N = c·NA·V.  molar_to_molecules(1e-9) -> 0.6 molecules per µm³"""
    return c_molar * NA * volume_L


# ---------------------------------------------------------------- kinetic proofreading

def proofreading_error(equilibrium_ratio=0.1, extra_steps=1):
    """Error ratio after kinetic proofreading: each extra (energy-consuming) step
    multiplies by the equilibrium ratio again → ratio**(1+extra_steps).
    proofreading_error(0.1, 1) -> 0.01"""
    return equilibrium_ratio ** (1 + extra_steps)


def equilibrium_error(delta_eps_J, kBT_J=4.1e-21):
    """P_err/P_corr = exp(−Δε/kBT) for a binding-energy difference Δε [J]."""
    return math.exp(-delta_eps_J / kBT_J)
