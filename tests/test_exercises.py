"""Check the library against the course exercise answers.  Run: uv run pytest -q"""
import pytest

from src import *  # noqa: F403

approx = pytest.approx


# ---------------------------------------------------------------- W1
def test_w1_atp():
    assert atp_per_day(2000) == approx(70.7, rel=0.01)
    assert atp_per_day(2500) == approx(88.4, rel=0.01)


def test_w1_capacitor():
    r = membrane_capacitor(10 * u.um, V=70 * u.mV)
    assert r["ions_inside"] == approx(4.7e10, rel=0.02)
    assert r["excess_charges"] == approx(1.2e6, rel=0.02)
    assert r["one_in"] == approx(39_000, rel=0.02)
    assert r["ATP_equivalents"] == approx(1.4e5, rel=0.05)


def test_w1_diffusion():
    assert diffusion_time(20 * u.nm) == approx(2e-7)
    assert diffusion_time(100 * u.um) == approx(5)
    assert diffusion_time(1) / u.year == approx(15.8, rel=0.01)
    assert stokes_einstein(0.22 * u.nm) == approx(9.9e-10, rel=0.02)
    assert swim_vs_wait_distance(500 * u.um**2, 30 * u.um) == approx(33.3e-6, rel=0.01)


def test_w1_osmotic():
    assert osmotic_pressure(0.3 * u.M, i=2) == approx(1.49e6, rel=0.01)
    c = concentration_from_wt_percent(26.3, 1.202, M_NaCl)
    assert osmotic_pressure(c, i=2) / u.bar == approx(268, rel=0.01)


def test_w1_capillary_flow():
    assert jurin_height(10 * u.um) == approx(1.49, rel=0.01)
    assert jurin_radius(100) == approx(1.49e-7, rel=0.01)
    assert mean_flow_speed(3000, 5 * u.um, 1 * u.cm) == approx(2.34e-4, rel=0.01)
    assert reynolds(30 * u.um, 1 * u.um) == approx(3e-5)


# ---------------------------------------------------------------- W2
SEQ_2D = ("TTGTATGAGTGTGTCTACCGCCAAGAGGTCGCTGGATGTCGTTTCTCCGGGTTCATTAGCGGAGTTTGAGGG"
          "TTCAAAATCTCGTCACGATGAAAAGAAGTAGGCTACTTTA")


def test_w2_code():
    assert translate("AUGGUCUAG") == "MV*"
    assert reverse_complement("ATGC") == "GCAT"
    assert n_encodings("MVRVAINGFG*") == 221184
    assert n_encodings("MHKW*") == 12
    assert translate(reverse_translate("MVRVAINGFG*")) == "MVRVAINGFG*"
    assert min_codon_length(2) == 5 and min_codon_length(3) == 3 and min_codon_length(4) == 3
    assert sorted([sequence_space(2, 20), sequence_space(3), sequence_space(4, "protein"),
                   sequence_space(5)]) == [64, 400, 1024, 160000]
    assert base_composition(A=30) == {"A": 30, "T": 30, "G": 20, "C": 20}


def test_w2_orfs():
    assert orf_probability(30) == approx(1.82e-4, rel=0.01)
    assert orf_probability(300) == approx(4.27e-10, rel=0.01)
    assert expected_orfs(30, 4e6) == approx(1456, rel=0.01)
    assert expected_orfs(300, 4e6) == approx(0.0034, rel=0.02)
    assert longest_orf(SEQ_2D, both_strands=False)["length_aa"] == 32


def test_w2_information():
    assert pcr_copies(10, 25) == approx(3.36e8, rel=0.01)
    assert dna_bytes(4.6e6) == approx(1.15e6)
    assert data_density_GB_per_m3(dna_bytes(4.6e6), 1 * u.um3) == approx(1.15e15)
    assert transcriptome_bytes(1800, 1000, 3) == approx(4.5e5, rel=0.01)
    assert proteome_bytes(2300, 300, 3e5) == approx(436712.5)
    assert metabolome_bytes(100, 1e8) == approx(425)
    assert ribosomes_needed(3e6, 300, 24 * u.minute) == approx(41667, rel=0.001)
    assert molecules_to_molar(1e8) == approx(0.166, rel=0.01)


# ---------------------------------------------------------------- W3
def test_w3_energy():
    assert rate_ratio(10, 25) == approx(403, rel=0.01)
    assert haber_bosch_kJ_per_mol() == approx(510)
    assert nitrogenase_kJ_per_mol() == approx(240)
    assert catalyst_mass_g() == approx(1.96e6, rel=0.01)


def test_w3_polymers_folding():
    assert force_ratio(2.2e-9, 50e-9) == approx(22.7, rel=0.01)
    assert entropic_force(5 * u.um, 10 * u.um, 50 * u.nm) == approx(6e-14, rel=0.05)
    assert folding_entropy(100) == approx(2.75e5, rel=0.01)


def test_w3_peptides_libraries():
    assert hp_sequence("YWEDKFRL") == "HHPPPHPH"
    assert peptide_mass("FGKAEL") == approx(663.77, abs=0.01)
    assert peptide_charge("FGKAEL") == 2
    assert mz(peptide_mass("FGKAEL"), 2) == approx(332.9, abs=0.05)
    assert n_single_mutants(25) == 475 and n_double_mutants(25) == 108300
    assert max_peptide_length() == 68
    assert n_peptide_species(68) == approx(2.95e20, rel=0.01)


def test_w3_antivenom():
    assert ld50_subjects(290, 0.389, 80) == approx(9.32, rel=0.01)
    assert ld50_subjects(290, 0.389, 0.025) == approx(29820, rel=0.01)
    M = weighted_molar_mass([50, 30, 14, 9.5, 28], [38.46, 19.48, 4.3, 17.8, 13.2])
    assert M == approx(33.3, rel=0.01)
    r = antivenom_vials(290, M * 1000)
    assert r["grams_antibody"] == approx(2.61, rel=0.01) and r["vials"] == 3


# ---------------------------------------------------------------- W4
def test_w4_mutations():
    wt = "ATGGAGAAGTGG"
    assert mutation_effect(wt, substitute(wt, 5, "T"), show=False)["type"] == "missense"
    assert mutation_effect(wt, substitute(wt, 6, "A"), show=False)["type"] == "silent"
    assert mutation_effect(wt, substitute(wt, 12, "A"), show=False)["type"] == "nonsense"
    assert mutation_effect(wt, delete(wt, 4), show=False)["type"] == "frameshift"
    assert mutation_effect(wt, delete(wt, 4, 3), show=False)["type"] == "in-frame deletion"
    assert point_mutation_type("A", "G") == "transition"
    assert point_mutation_type("A", "T") == "transversion"


def test_w4_alignment():
    r = needleman_wunsch("GCAT", "GAT", show=False)
    assert r["score"] == 2 and (r["align_a"], r["align_b"]) == ("GCAT", "G-AT")


# ---------------------------------------------------------------- W5
def test_w5_growth():
    assert growth_rate_from_g(1) == approx(0.693, rel=0.001)
    assert growth_rate_from_g(20 / 60) == approx(2.08, rel=0.01)
    assert generations(1, 1e9) == approx(29.9, rel=0.01)
    assert time_to_reach(1, 1e9, g=20 / 60) == approx(9.97, rel=0.01)
    assert inoculum(1e9, 9.9, mu=0.693) == approx(1.05e6, rel=0.01)
    assert inoculum(1e9, 9.9, mu=1.386) == approx(1.1e3, rel=0.01)
    assert growth_rate(1e4, 1e7, 5) == approx(1.38, rel=0.01)
