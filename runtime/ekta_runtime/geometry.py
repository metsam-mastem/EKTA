"""Dependency-free geometry primitives for EKTA CESA.

Coordinates carry no implicit units or frame. Matrices are stored row-major
and multiply column vectors: p' = M p. These primitives are not a CAD kernel.
"""
from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
import math


def _check_finite(values: Sequence[float], name: str) -> None:
    if any(not math.isfinite(float(value)) for value in values):
        raise ValueError(f"{name} must contain finite values")


@dataclass(frozen=True, slots=True)
class Vec2:
    x: float
    y: float

    def __post_init__(self) -> None:
        _check_finite((self.x, self.y), "Vec2")

    def __add__(self, other: "Vec2") -> "Vec2":
        return Vec2(self.x + other.x, self.y + other.y)

    def __sub__(self, other: "Vec2") -> "Vec2":
        return Vec2(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar: float) -> "Vec2":
        if not math.isfinite(scalar):
            raise ValueError("scalar must be finite")
        return Vec2(self.x * scalar, self.y * scalar)

    __rmul__ = __mul__

    def dot(self, other: "Vec2") -> float:
        return self.x * other.x + self.y * other.y

    def norm(self) -> float:
        return math.hypot(self.x, self.y)

    def distance_to(self, other: "Vec2") -> float:
        return (self - other).norm()

    def normalized(self) -> "Vec2":
        length = self.norm()
        if length == 0.0:
            raise ValueError("zero vector has no direction")
        return self * (1.0 / length)


@dataclass(frozen=True, slots=True)
class Vec3:
    x: float
    y: float
    z: float

    def __post_init__(self) -> None:
        _check_finite((self.x, self.y, self.z), "Vec3")

    def __add__(self, other: "Vec3") -> "Vec3":
        return Vec3(self.x + other.x, self.y + other.y, self.z + other.z)

    def __sub__(self, other: "Vec3") -> "Vec3":
        return Vec3(self.x - other.x, self.y - other.y, self.z - other.z)

    def __mul__(self, scalar: float) -> "Vec3":
        if not math.isfinite(scalar):
            raise ValueError("scalar must be finite")
        return Vec3(self.x * scalar, self.y * scalar, self.z * scalar)

    __rmul__ = __mul__

    def dot(self, other: "Vec3") -> float:
        return self.x * other.x + self.y * other.y + self.z * other.z

    def cross(self, other: "Vec3") -> "Vec3":
        return Vec3(self.y * other.z - self.z * other.y,
                    self.z * other.x - self.x * other.z,
                    self.x * other.y - self.y * other.x)

    def norm(self) -> float:
        return math.sqrt(self.dot(self))

    def distance_to(self, other: "Vec3") -> float:
        return (self - other).norm()

    def normalized(self) -> "Vec3":
        length = self.norm()
        if length == 0.0:
            raise ValueError("zero vector has no direction")
        return self * (1.0 / length)


@dataclass(frozen=True, slots=True)
class Mat4:
    """4x4 homogeneous matrix; row storage, column-vector multiplication."""
    rows: tuple[tuple[float, float, float, float], ...]

    def __post_init__(self) -> None:
        if len(self.rows) != 4 or any(len(row) != 4 for row in self.rows):
            raise ValueError("Mat4 requires exactly four rows of four values")
        for row in self.rows:
            _check_finite(row, "matrix row")

    @classmethod
    def identity(cls) -> "Mat4":
        return cls(((1., 0., 0., 0.), (0., 1., 0., 0.),
                    (0., 0., 1., 0.), (0., 0., 0., 1.)))

    @classmethod
    def translation(cls, x: float, y: float, z: float) -> "Mat4":
        _check_finite((x, y, z), "translation")
        return cls(((1., 0., 0., x), (0., 1., 0., y),
                    (0., 0., 1., z), (0., 0., 0., 1.)))

    @classmethod
    def scale(cls, x: float, y: float, z: float) -> "Mat4":
        _check_finite((x, y, z), "scale")
        return cls(((x, 0., 0., 0.), (0., y, 0., 0.),
                    (0., 0., z, 0.), (0., 0., 0., 1.)))

    def __matmul__(self, other: "Mat4") -> "Mat4":
        return Mat4(tuple(tuple(sum(self.rows[i][k] * other.rows[k][j]
                                    for k in range(4))
                                for j in range(4)) for i in range(4)))

    def transform_point(self, point: Vec3) -> Vec3:
        vector = (point.x, point.y, point.z, 1.)
        out = tuple(sum(self.rows[i][j] * vector[j] for j in range(4))
                    for i in range(4))
        if out[3] == 0.:
            raise ValueError("transformed point has zero homogeneous w")
        return Vec3(out[0] / out[3], out[1] / out[3], out[2] / out[3])

    def transform_direction(self, direction: Vec3) -> Vec3:
        v = (direction.x, direction.y, direction.z)
        return Vec3(*(sum(self.rows[i][j] * v[j] for j in range(3))
                      for i in range(3)))


def bezier_point(control_points: Sequence[Vec2 | Vec3],
                 t: float) -> Vec2 | Vec3:
    """Evaluate any-degree Bezier curve using de Casteljau's algorithm."""
    if not math.isfinite(t) or not 0. <= t <= 1.:
        raise ValueError("t must be finite and in [0, 1]")
    if not control_points:
        raise ValueError("at least one control point is required")
    point_type = type(control_points[0])
    if point_type not in (Vec2, Vec3) or any(type(p) is not point_type
                                              for p in control_points):
        raise ValueError("control points must all have the same 2D/3D type")
    work = list(control_points)
    while len(work) > 1:
        work = [work[i] * (1. - t) + work[i + 1] * t
                for i in range(len(work) - 1)]
    return work[0]


def ray_plane_intersection(origin: Vec3, direction: Vec3,
                           plane_point: Vec3, plane_normal: Vec3,
                           *, epsilon: float = 1e-12) -> Vec3 | None:
    """Return nearest forward ray/plane hit; None if parallel/coplanar/behind."""
    if not math.isfinite(epsilon) or epsilon < 0.:
        raise ValueError("epsilon must be finite and non-negative")
    denominator = plane_normal.dot(direction)
    numerator = plane_normal.dot(plane_point - origin)
    if abs(denominator) <= epsilon:
        return None
    t = numerator / denominator
    if t < 0.:
        return None
    return origin + direction * t
