"""Deterministic URDF subset parser and forward-kinematics engine.

Supported joint types: fixed, revolute, continuous and prismatic.
Collision checking, dynamics, mimic joints, transmissions and mesh loading
are deliberately outside this first implementation.
"""
from __future__ import annotations

import math
import xml.etree.ElementTree as ET
from collections import defaultdict
from typing import Any


class RobotModelError(ValueError):
    """Raised for invalid or unsupported robot model definitions."""


Vector3 = tuple[float, float, float]
Matrix4 = tuple[tuple[float, float, float, float], ...]


def _vector(text: str | None, default: Vector3) -> Vector3:
    if text is None:
        return default
    try:
        values = tuple(float(part) for part in text.split())
    except ValueError as exc:
        raise RobotModelError("Vector contains a non-numeric value") from exc
    if len(values) != 3 or not all(math.isfinite(v) for v in values):
        raise RobotModelError("Expected three finite vector values")
    return values  # type: ignore[return-value]


def _identity() -> Matrix4:
    return (
        (1.0, 0.0, 0.0, 0.0),
        (0.0, 1.0, 0.0, 0.0),
        (0.0, 0.0, 1.0, 0.0),
        (0.0, 0.0, 0.0, 1.0),
    )


def _multiply(a: Matrix4, b: Matrix4) -> Matrix4:
    return tuple(
        tuple(sum(a[i][k] * b[k][j] for k in range(4)) for j in range(4))
        for i in range(4)
    )  # type: ignore[return-value]


def _origin(xyz: Vector3, rpy: Vector3) -> Matrix4:
    roll, pitch, yaw = rpy
    cr, sr = math.cos(roll), math.sin(roll)
    cp, sp = math.cos(pitch), math.sin(pitch)
    cy, sy = math.cos(yaw), math.sin(yaw)
    return (
        (cy * cp, cy * sp * sr - sy * cr, cy * sp * cr + sy * sr, xyz[0]),
        (sy * cp, sy * sp * sr + cy * cr, sy * sp * cr - cy * sr, xyz[1]),
        (-sp, cp * sr, cp * cr, xyz[2]),
        (0.0, 0.0, 0.0, 1.0),
    )


def _motion(joint_type: str, axis: Vector3, position: float) -> Matrix4:
    if joint_type == "fixed":
        return _identity()
    if not math.isfinite(position):
        raise RobotModelError("Joint position must be finite")
    norm = math.sqrt(sum(v * v for v in axis))
    if norm <= 1e-12:
        raise RobotModelError("Movable joint axis must be non-zero")
    x, y, z = (v / norm for v in axis)
    if joint_type == "prismatic":
        return (
            (1.0, 0.0, 0.0, x * position),
            (0.0, 1.0, 0.0, y * position),
            (0.0, 0.0, 1.0, z * position),
            (0.0, 0.0, 0.0, 1.0),
        )
    c, s, t = math.cos(position), math.sin(position), 1.0 - math.cos(position)
    return (
        (t*x*x+c, t*x*y-s*z, t*x*z+s*y, 0.0),
        (t*x*y+s*z, t*y*y+c, t*y*z-s*x, 0.0),
        (t*x*z-s*y, t*y*z+s*x, t*z*z+c, 0.0),
        (0.0, 0.0, 0.0, 1.0),
    )


class RobotModel:
    """Validated tree model with deterministic base-to-link transforms."""

    JOINT_TYPES = {"fixed", "revolute", "continuous", "prismatic"}

    def __init__(self, links: set[str], joints: list[dict[str, Any]]):
        if not links:
            raise RobotModelError("Robot model must contain at least one link")
        self.links = set(links)
        self.joints = joints
        self.children: dict[str, list[dict[str, Any]]] = defaultdict(list)
        child_links: set[str] = set()
        for joint in joints:
            name, parent, child = joint["name"], joint["parent"], joint["child"]
            if parent not in self.links or child not in self.links:
                raise RobotModelError(f"Joint {name} references an unknown link")
            if parent == child or child in child_links:
                raise RobotModelError(f"Invalid or multiply-parented child link: {child}")
            child_links.add(child)
            self.children[parent].append(joint)
        roots = self.links - child_links
        if len(roots) != 1:
            raise RobotModelError("Robot link graph must have exactly one root")
        self.root = next(iter(roots))
        visited: set[str] = set()

        def walk(link: str) -> None:
            if link in visited:
                raise RobotModelError("Robot link graph contains a cycle")
            visited.add(link)
            for joint in self.children[link]:
                walk(joint["child"])

        walk(self.root)
        if visited != self.links:
            raise RobotModelError("Robot link graph contains disconnected links")

    @classmethod
    def from_urdf(cls, source: str) -> "RobotModel":
        try:
            root = ET.fromstring(source)
        except ET.ParseError as exc:
            raise RobotModelError("URDF is not valid XML") from exc
        if root.tag != "robot":
            raise RobotModelError("URDF root element must be <robot>")
        links: set[str] = set()
        for element in root.findall("link"):
            name = (element.get("name") or "").strip()
            if not name or name in links:
                raise RobotModelError(f"Missing or duplicate link name: {name!r}")
            links.add(name)
        joints: list[dict[str, Any]] = []
        joint_names: set[str] = set()
        for element in root.findall("joint"):
            name = (element.get("name") or "").strip()
            kind = element.get("type", "")
            if not name or name in joint_names:
                raise RobotModelError(f"Missing or duplicate joint name: {name!r}")
            if kind not in cls.JOINT_TYPES:
                raise RobotModelError(f"Unsupported joint type: {kind!r}")
            parent_el, child_el = element.find("parent"), element.find("child")
            if parent_el is None or child_el is None:
                raise RobotModelError(f"Joint {name} must declare parent and child")
            parent, child = parent_el.get("link"), child_el.get("link")
            if not parent or not child:
                raise RobotModelError(f"Joint {name} has an empty link reference")
            origin_el = element.find("origin")
            xyz = _vector(origin_el.get("xyz") if origin_el is not None else None, (0.0, 0.0, 0.0))
            rpy = _vector(origin_el.get("rpy") if origin_el is not None else None, (0.0, 0.0, 0.0))
            axis_el = element.find("axis")
            axis = _vector(axis_el.get("xyz") if axis_el is not None else None, (1.0, 0.0, 0.0))
            if kind != "fixed" and math.sqrt(sum(v*v for v in axis)) <= 1e-12:
                raise RobotModelError(f"Joint {name} has a zero axis")
            limit_el = element.find("limit")
            lower = float(limit_el.get("lower")) if limit_el is not None and limit_el.get("lower") is not None else None
            upper = float(limit_el.get("upper")) if limit_el is not None and limit_el.get("upper") is not None else None
            if lower is not None and upper is not None and lower > upper:
                raise RobotModelError(f"Joint {name} has inverted limits")
            joints.append({
                "name": name, "type": kind, "parent": parent, "child": child,
                "xyz": xyz, "rpy": rpy, "axis": axis, "lower": lower, "upper": upper,
            })
            joint_names.add(name)
        return cls(links, joints)

    def forward_kinematics(self, joint_positions: dict[str, float] | None = None) -> dict[str, Matrix4]:
        positions = joint_positions or {}
        known = {joint["name"] for joint in self.joints}
        unknown = set(positions) - known
        if unknown:
            raise RobotModelError(f"Unknown joint positions: {sorted(unknown)}")
        transforms: dict[str, Matrix4] = {self.root: _identity()}
        queue = [self.root]
        while queue:
            parent = queue.pop(0)
            for joint in sorted(self.children[parent], key=lambda item: item["name"]):
                value = float(positions.get(joint["name"], 0.0))
                if not math.isfinite(value):
                    raise RobotModelError(f"Non-finite position for joint {joint['name']}")
                if joint["lower"] is not None and value < joint["lower"]:
                    raise RobotModelError(f"Joint {joint['name']} is below its lower limit")
                if joint["upper"] is not None and value > joint["upper"]:
                    raise RobotModelError(f"Joint {joint['name']} is above its upper limit")
                base = _origin(joint["xyz"], joint["rpy"])
                motion = _motion(joint["type"], joint["axis"], value)
                transforms[joint["child"]] = _multiply(
                    _multiply(transforms[parent], base), motion
                )
                queue.append(joint["child"])
        return transforms
