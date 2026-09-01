class Converter:
    """A class to convert units to each other."""

    # 1 kcal = 4.184 kJ (thermochemical calorie)
    KCAL_TO_KJ = 4.184
    # 1 L = 1e-3 m^3
    L_TO_M3 = 1e-3

    def kcal_to_kj(self, kcal):
        """Convert energy in kilocalories to kilojoules."""
        return kcal * self.KCAL_TO_KJ

    def kj_to_kcal(self, kj):
        """Convert energy in kilojoules to kilocalories."""
        return kj / self.KCAL_TO_KJ

    def l_to_m3(self, litres):
        """Convert volume in litres to cubic metres."""
        return litres * self.L_TO_M3

    def m3_to_l(self, m3):
        """Convert volume in cubic metres to litres."""
        return m3 / self.L_TO_M3

    # SI prefixes: factor relative to the base unit (e.g. "milli" -> 1e-3 base units)
    SI_PREFIXES = {
        "peta": 1e15,
        "tera": 1e12,
        "giga": 1e9,
        "mega": 1e6,
        "kilo": 1e3,
        "hecto": 1e2,
        "deca": 1e1,
        "base": 1e0,
        "deci": 1e-1,
        "centi": 1e-2,
        "milli": 1e-3,
        "micro": 1e-6,
        "nano": 1e-9,
        "pico": 1e-12,
        "femto": 1e-15,
    }

    def scale(self, value, from_prefix, to_prefix):
        """Convert a value between two SI prefixes.

        Example: scale(5, "micro", "nano") -> 5000.0 (5 um = 5000 nm).
        Use "base" for the un-prefixed unit (e.g. metre, gram, litre).
        """
        factors = self.SI_PREFIXES
        for name in (from_prefix, to_prefix):
            if name not in factors:
                raise ValueError(
                    f"Unknown SI prefix '{name}'. "
                    f"Valid prefixes: {', '.join(factors)}."
                )
        return value * factors[from_prefix] / factors[to_prefix]

    def to_base(self, value, from_prefix):
        """Convert a prefixed value to the base unit (e.g. 3 'milli' -> 0.003)."""
        return self.scale(value, from_prefix, "base")

    def from_base(self, value, to_prefix):
        """Convert a base-unit value to a prefixed one (e.g. 0.003 -> 3 'milli')."""
        return self.scale(value, "base", to_prefix)

    # Time units expressed in seconds (year = 365.25 days)
    TIME_UNITS = {
        "second": 1.0,
        "minute": 60.0,
        "hour": 3600.0,
        "day": 86400.0,
        "year": 31557600.0,
    }

    def time(self, value, from_unit, to_unit):
        """Convert a duration between two time units.

        Example: time(90, "second", "minute") -> 1.5.
        Valid units: second, minute, hour, day, year.
        """
        units = self.TIME_UNITS
        for name in (from_unit, to_unit):
            if name not in units:
                raise ValueError(
                    f"Unknown time unit '{name}'. "
                    f"Valid units: {', '.join(units)}."
                )
        return value * units[from_unit] / units[to_unit]

    def to_seconds(self, value, from_unit):
        """Convert a duration to seconds (e.g. 2 'hour' -> 7200.0)."""
        return self.time(value, from_unit, "second")

    def from_seconds(self, value, to_unit):
        """Convert a duration in seconds to another unit (e.g. 7200 -> 2 'hour')."""
        return self.time(value, "second", to_unit)

    # Gas constant [J mol^-1 K^-1] and pressure conversion
    GAS_CONSTANT = 8.314
    PA_PER_BAR = 1e5

    def concentration_to_bar(self, concentration_mol_per_l, temperature_k):
        """Ideal-gas / osmotic pressure P = c*R*T, returned in bar.

        concentration_mol_per_l: concentration in mol/L
        temperature_k:           temperature in kelvin

        c is converted mol/L -> mol/m^3 (x1000) so that c*R*T comes out in
        pascals, then Pa -> bar (/1e5).
        Example: concentration_to_bar(0.15, 298) -> ~3.7 bar.
        """
        concentration_mol_per_m3 = concentration_mol_per_l * 1000
        pressure_pa = concentration_mol_per_m3 * self.GAS_CONSTANT * temperature_k
        return pressure_pa / self.PA_PER_BAR
