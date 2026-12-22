"""Explicit SI-dimensional units and quantities for EKTA CESA."""
from __future__ import annotations
from dataclasses import dataclass
import math

# SI base-dimension order: length, mass, time, current, temperature, amount, luminous intensity.
@dataclass(frozen=True, slots=True)
class Dimension:
    exponents: tuple[int, int, int, int, int, int, int]

    def __post_init__(self):
        if len(self.exponents) != 7 or any(type(x) is not int for x in self.exponents):
            raise ValueError("Dimension requires seven integer SI exponents")

    def __mul__(self, other):
        return Dimension(tuple(a + b for a, b in zip(self.exponents, other.exponents)))

    def __truediv__(self, other):
        return Dimension(tuple(a - b for a, b in zip(self.exponents, other.exponents)))

    def __pow__(self, power):
        if type(power) is not int:
            raise TypeError("dimension power must be an integer")
        return Dimension(tuple(power * x for x in self.exponents))

DIMENSIONLESS = Dimension((0, 0, 0, 0, 0, 0, 0))
LENGTH = Dimension((1, 0, 0, 0, 0, 0, 0))
MASS = Dimension((0, 1, 0, 0, 0, 0, 0))
TIME = Dimension((0, 0, 1, 0, 0, 0, 0))
CURRENT = Dimension((0, 0, 0, 1, 0, 0, 0))
TEMPERATURE = Dimension((0, 0, 0, 0, 1, 0, 0))
AMOUNT = Dimension((0, 0, 0, 0, 0, 1, 0))
LUMINOUS_INTENSITY = Dimension((0, 0, 0, 0, 0, 0, 1))
ANGLE = DIMENSIONLESS  # Plane angle is dimension one in SI dimensional analysis.

@dataclass(frozen=True, slots=True)
class Unit:
    symbol: str
    dimension: Dimension
    scale: float = 1.0

    def __post_init__(self):
        if not self.symbol or not math.isfinite(self.scale) or self.scale <= 0.0:
            raise ValueError("unit needs a symbol and a positive finite scale")

    def compatible_with(self, other):
        return self.dimension == other.dimension

@dataclass(frozen=True, slots=True)
class Quantity:
    value: float
    unit: Unit

    def __post_init__(self):
        if not math.isfinite(self.value):
            raise ValueError("quantity value must be finite")

    @property
    def dimension(self):
        return self.unit.dimension

    def to(self, target):
        if not self.unit.compatible_with(target):
            raise ValueError(f"incompatible units: {self.unit.symbol} and {target.symbol}")
        converted = self.value * self.unit.scale / target.scale
        if not math.isfinite(converted):
            raise ValueError("unit conversion overflowed")
        return Quantity(converted, target)

    def __add__(self, other):
        rhs = other.to(self.unit)
        return Quantity(self.value + rhs.value, self.unit)

    def __sub__(self, other):
        rhs = other.to(self.unit)
        return Quantity(self.value - rhs.value, self.unit)

    def __mul__(self, other):
        if not isinstance(other, Quantity):
            return NotImplemented
        unit = Unit(f"{self.unit.symbol}*{other.unit.symbol}",
                    self.dimension * other.dimension,
                    self.unit.scale * other.unit.scale)
        return Quantity(self.value * other.value, unit)

    def __truediv__(self, other):
        if not isinstance(other, Quantity):
            return NotImplemented
        if other.value == 0.0:
            raise ZeroDivisionError("quantity division by zero")
        unit = Unit(f"{self.unit.symbol}/{other.unit.symbol}",
                    self.dimension / other.dimension,
                    self.unit.scale / other.unit.scale)
        return Quantity(self.value / other.value, unit)

dimensionless = Unit("1", DIMENSIONLESS)
metres = Unit("m", LENGTH)
millimetres = Unit("mm", LENGTH, 1e-3)
kilometres = Unit("km", LENGTH, 1e3)
seconds = Unit("s", TIME)
milliseconds = Unit("ms", TIME, 1e-3)
kilograms = Unit("kg", MASS)
radians = Unit("rad", ANGLE)
degrees = Unit("deg", ANGLE, math.pi / 180.0)
UNITS = {u.symbol: u for u in (dimensionless, metres, millimetres, kilometres,
                                seconds, milliseconds, kilograms, radians, degrees)}
