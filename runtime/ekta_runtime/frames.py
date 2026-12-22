"""Explicit coordinate-frame metadata and directed point transforms."""
from __future__ import annotations

from dataclasses import dataclass

from .geometry import Mat4, Vec3
from .units import Unit


@dataclass(frozen=True, slots=True)
class CoordinateFrame:
    frame_id: str
    handedness: str
    axes: tuple[str, str, str]
    coordinate_unit: Unit
    description: str = ""

    def __post_init__(self):
        if not self.frame_id.strip():
            raise ValueError("frame_id must be non-empty")
        if self.handedness not in ("right", "left"):
            raise ValueError("handedness must be 'right' or 'left'")
        if len(self.axes) != 3 or len(set(self.axes)) != 3:
            raise ValueError("axes must contain three unique axis labels")
        if any(not axis.strip() for axis in self.axes):
            raise ValueError("axis labels must be non-empty")


@dataclass(frozen=True, slots=True)
class FramedPoint:
    frame_id: str
    coordinates: Vec3

    def __post_init__(self):
        if not self.frame_id.strip():
            raise ValueError("point frame_id must be non-empty")


@dataclass(frozen=True, slots=True)
class FrameTransform:
    """Directed transform mapping source-frame numeric coordinates to target.

    The matrix acts on column vectors: p_target = M_target_from_source p_source.
    Its coefficients MUST include any required unit conversion and axis mapping.
    The transform does not infer scale, handedness changes or axis permutations.
    """
    source_frame_id: str
    target_frame_id: str
    matrix: Mat4

    def __post_init__(self):
        if not self.source_frame_id.strip() or not self.target_frame_id.strip():
            raise ValueError("source and target frame IDs must be non-empty")

    def apply(self, point: FramedPoint) -> FramedPoint:
        if point.frame_id != self.source_frame_id:
            raise ValueError(
                f"transform expects {self.source_frame_id}, got {point.frame_id}"
            )
        return FramedPoint(
            self.target_frame_id,
            self.matrix.transform_point(point.coordinates),
        )
