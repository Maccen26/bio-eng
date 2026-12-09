"""Week 1 – physics of life.  All inputs and outputs in SI units (use src.units).

    from src.units import *
    diffusion_time(100*um)            # 5.0 s
    osmotic_pressure(0.3*M, i=2)      # 1.49e6 Pa
"""
import math

from .constants import (ATP_J, ATP_J_per_mol, M_ATP, NA, R, T_room, e, eps0,
                        eta_water, g, gamma_water, kBT, rho_water)

# ---------------------------------------------------------------- diffusion

def diffusion_time(x, D=1e-9):
    """t = x² / (2D)  [s].   x [m], D [m²/s] (small molecule ≈ 1e-9).
    diffusion_time(20e-9) -> 2e-07 s ; diffusion_time(100e-6) -> 5 s"""
    return x**2 / (2 * D)


def diffusion_distance(t, D=1e-9):
    """x_rms = sqrt(2 D t)  [m].   diffusion_distance(5) -> 1e-04 m"""
    return math.sqrt(2 * D * t)


def stokes_einstein(R_particle, T_kBT=kBT, eta=eta_water):
    """D = kBT / (6 π η R)  [m²/s].   R_particle = radius [m].
    stokes_einstein(0.22e-9) -> ~1e-9 m²/s (dopamine)"""
    return T_kBT / (6 * math.pi * eta * R_particle)


def stokes_radius(D, T_kBT=kBT, eta=eta_water):
    """R = kBT / (6 π η D)  [m] – inverse of Stokes–Einstein."""
    return T_kBT / (6 * math.pi * eta * D)


def fick_flux(D, dc, dx):
    """j = −D · dc/dx  [mol m⁻² s⁻¹].  dc [mol/m³] over distance dx [m]."""
    return -D * dc / dx


def drag_force(R_particle, v, eta=eta_water):
    """F = 6 π η R v  [N]."""
    return 6 * math.pi * eta * R_particle * v


def drag_power(R_particle, v, eta=eta_water):
    """P = F·v = 6 π η R v²  [W]."""
    return drag_force(R_particle, v, eta) * v


def swim_vs_wait_distance(D, v):
    """Crossover distance x* = 2D/v  [m]: swimming beats diffusion beyond x*.
    swim_vs_wait_distance(500e-12, 30e-6) -> 3.3e-05 m (33 µm)"""
    return 2 * D / v


# ---------------------------------------------------------------- osmosis

def osmotic_pressure(c, i=1, T=T_room):
    """Π = i · c · R · T  [Pa].
    c = salt concentration [mol/m³]  (0.3 M = 300 mol/m³ → use 0.3*M from src.units)
    i = particles per formula unit (NaCl 2, CaCl2 3, glucose 1), T [K].
    osmotic_pressure(300, i=2) -> 1.49e6 Pa (15 bar)"""
    return i * c * R * T


def concentration_from_wt_percent(wt_percent, density_kg_per_L, molar_mass):
    """Molar concentration [mol/m³] of a solution given weight-% and density.
    Saturated NaCl: concentration_from_wt_percent(26.3, 1.202, 58.44) -> 5409 mol/m³ (5.4 M)"""
    grams_per_L = density_kg_per_L * 1000 * wt_percent / 100
    return grams_per_L / molar_mass * 1000


# ---------------------------------------------------------------- capillarity

def jurin_height(r0, theta_deg=0, gamma=gamma_water, rho=rho_water):
    """h = 2 γ cos θ / (ρ g r₀)  [m].   r0 = capillary RADIUS [m].
    jurin_height(10e-6) -> 1.49 m"""
    return 2 * gamma * math.cos(math.radians(theta_deg)) / (rho * g * r0)


def jurin_radius(h, theta_deg=0, gamma=gamma_water, rho=rho_water):
    """r₀ = 2 γ cos θ / (ρ g h)  [m] – radius needed to lift water to height h.
    jurin_radius(100) -> 1.49e-07 m (0.15 µm)"""
    return 2 * gamma * math.cos(math.radians(theta_deg)) / (rho * g * h)


# ---------------------------------------------------------------- flow

def reynolds(u, L, rho=rho_water, eta=eta_water):
    """Re = ρ u L / η  [-].   ≪1 laminar.   reynolds(30e-6, 1e-6) -> 3e-05"""
    return rho * u * L / eta


def poiseuille_flow(dp, d, l, eta=eta_water):
    """Q = π Δp d⁴ / (128 η l)  [m³/s].   d = DIAMETER [m], dp [Pa], l [m]."""
    return math.pi * dp * d**4 / (128 * eta * l)


def mean_flow_speed(dp, d, l, eta=eta_water):
    """v̄ = Δp d² / (32 η l)  [m/s].   d = DIAMETER.
    Exercise 5: mean_flow_speed(3000, 5e-6, 0.01) -> 2.3e-4 m/s"""
    return dp * d**2 / (32 * eta * l)


# ---------------------------------------------------------------- membrane capacitor

def sphere_area(r):
    """A = 4 π r²  [m²]."""
    return 4 * math.pi * r**2


def sphere_volume(r):
    """V = 4/3 π r³  [m³]."""
    return 4 / 3 * math.pi * r**3


def capacitance(A, d, eps_r=5):
    """C = ε₀ εr A / d  [F]."""
    return eps0 * eps_r * A / d


def membrane_capacitor(diameter, V=0.07, d=5e-9, eps_r=5, c_ion=150):
    """Whole Exercise 1b in one call. Returns a dict.
    diameter [m], V [V] (use the magnitude), d membrane thickness [m],
    c_ion = salt concentration inside [mol/m³] (150 mM = 150).
    membrane_capacitor(10e-6) -> C≈2.8e-12 F, charges≈1.2e6, 1 in ~39 000, E≈6.8e-15 J, ≈1.4e5 ATP"""
    r = diameter / 2
    A = sphere_area(r)
    C = capacitance(A, d, eps_r)
    Q = C * abs(V)
    n_charges = Q / e
    n_ions = c_ion * sphere_volume(r) * NA
    E = 0.5 * Q * abs(V)
    return {"A_m2": A, "C_F": C, "Q_C": Q, "excess_charges": n_charges,
            "ions_inside": n_ions, "one_in": n_ions / n_charges,
            "energy_J": E, "ATP_equivalents": E / ATP_J}


# ---------------------------------------------------------------- energy

def atp_per_day(kcal_per_day=2000, fraction=0.5, dG=ATP_J_per_mol, molar_mass=M_ATP):
    """Mass of ATP made per day [kg].  m = kcal·4184·f / ΔG · M.
    atp_per_day(2000) -> 70.7 kg"""
    mol = kcal_per_day * 4184 * fraction / dG
    return mol * molar_mass / 1000


def joules_to_atp(E):
    """How many ATP molecules an energy E [J] corresponds to (30 kJ/mol)."""
    return E / ATP_J


def scaling_law(M, Y0, b):
    """Allometric scaling Y = Y0 · M^b."""
    return Y0 * M**b
