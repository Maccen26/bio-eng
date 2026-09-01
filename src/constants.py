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
