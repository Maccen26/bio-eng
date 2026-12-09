from sympy.physics.units import avogadro_constant


class Constants:
    """A class to hold physical constants."""

    avogadro_number = avogadro_constant.scale_factor
    """Avogadro's number (exact SymPy value) [mol^-1]: entities per mole of substance."""

    # Fundamental constants
    NA = 6.02e23
    """Avogadro's number [mol^-1]: number of elementary entities in one mole."""

    kB = 1.38e-23
    """Boltzmann constant [J/K]: links temperature to the average thermal energy of a particle."""

    R = 8.314
    """Gas constant R = NA*kB [J mol^-1 K^-1]: energy per mole per kelvin in the ideal gas law."""

    e = 1.60e-19
    """Elementary charge [C]: magnitude of the electric charge carried by a single proton/electron."""

    epsilon_0 = 8.85e-12
    """Vacuum permittivity [F/m]: how strongly an electric field is transmitted through free space."""

    kBT = 4.1e-21
    """Thermal energy kB*T at room temperature (~298 K) [J]: typical scale of random thermal motion."""

    g = 9.81
    """Standard gravity [m/s^2]: acceleration of a free-falling body near Earth's surface."""

    # Water properties
    water_viscosity = 1.0e-3
    """Dynamic viscosity eta of water [Pa s]: resistance of water to flow / shear."""

    water_surface_tension = 0.073
    """Surface tension gamma of water [N/m]: energy per unit area of a water surface."""

    water_density = 1000
    """Density rho of water [kg/m^3]: mass per unit volume."""


# ---------------------------------------------------------------------------
# Short module-level names (course values). Use: from src.constants import *
# ---------------------------------------------------------------------------
NA = 6.02e23          # Avogadro [1/mol]
kB = 1.38e-23         # Boltzmann [J/K]
R = 8.314             # gas constant [J/(mol K)]
T_room = 298.0        # room temperature [K]
kBT = 4.1e-21         # thermal energy per molecule at room T [J]
RT = 2.5e3            # thermal energy per mole at room T [J/mol] (course: 2.5 kJ/mol)
e = 1.60e-19          # elementary charge [C]
eps0 = 8.85e-12       # vacuum permittivity [F/m]
g = 9.81              # gravity [m/s^2]
eta_water = 1.0e-3    # viscosity of water [Pa s]
gamma_water = 0.073   # surface tension of water [N/m]
rho_water = 1000.0    # density of water [kg/m^3]

ATP_J_per_mol = 30e3  # energy of ATP hydrolysis / synthesis [J/mol]
ATP_J = ATP_J_per_mol / NA   # per molecule [J] (~5e-20 J)
M_ATP = 507.0         # molar mass ATP [g/mol]
M_water = 18.015      # molar mass H2O [g/mol]
M_proton = 1.008      # molar mass H+ [g/mol]
M_NH3 = 17.0          # molar mass ammonia [g/mol]
M_NaCl = 58.44        # molar mass NaCl [g/mol]
M_IgG = 150_000.0     # molar mass IgG antibody [g/mol]
