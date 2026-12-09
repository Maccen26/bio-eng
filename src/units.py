"""Units: multiply a number by a unit to get SI.

    from src.units import *
    x = 20 * nm          # 2e-08 m
    c = 150 * mM         # 150 mol/m^3
    E = 2000 * kcal      # 8.368e6 J
    t = 20 * minute      # 1200 s

Divide by a unit to convert back:  t / hour  -> hours.
"""

# Length [m]
km, m, cm, mm, um, nm, pm = 1e3, 1.0, 1e-2, 1e-3, 1e-6, 1e-9, 1e-12
angstrom = 1e-10

# Volume [m^3]
L = 1e-3
mL, uL = 1e-6, 1e-9
um3 = 1e-18          # 1 µm³ = 1e-18 m³ = 1e-15 L

# Mass [kg]   (gram is "gram", because g = 9.81 m/s² in constants)
kg, gram, mg, ug = 1.0, 1e-3, 1e-6, 1e-9
ton = 1e3

# Amount / concentration [mol, mol/m^3]
mol = 1.0
M = 1000.0           # 1 mol/L = 1000 mol/m³
mM, uM, nM = 1.0, 1e-3, 1e-6

# Time [s]
s, ms, us, ns = 1.0, 1e-3, 1e-6, 1e-9
minute, hour, day = 60.0, 3600.0, 86400.0
year = 365.25 * day

# Energy [J]
J, kJ, MJ, GJ = 1.0, 1e3, 1e6, 1e9
cal, kcal = 4.184, 4184.0

# Pressure [Pa]
Pa, kPa, bar, atm = 1.0, 1e3, 1e5, 101325.0

# Electric [V, F, C]
V, mV = 1.0, 1e-3
F, pF = 1.0, 1e-12

# Data
bit = 1
byte = 8
kB_data, MB, GB = 8e3, 8e6, 8e9   # in bits (1 MB = 1e6 bytes)

# Molar mass [g/mol]
Da, kDa = 1.0, 1e3


def celsius(T_c):
    """°C -> K.  celsius(25) -> 298.15"""
    return T_c + 273.15
