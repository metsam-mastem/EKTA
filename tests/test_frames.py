import unittest

from ekta_runtime.frames import CoordinateFrame, FramedPoint, FrameTransform
from ekta_runtime.geometry import Mat4, Vec3
from ekta_runtime.units import metres, millimetres


class CoordinateFrameTests(unittest.TestCase):
    def test_transform_requires_matching_source_frame_and_returns_target_frame(self):
        world = CoordinateFrame("world", "right", ("x", "y", "z"), metres)
        camera = CoordinateFrame("camera", "right", ("x", "y", "z"), millimetres)
        transform = FrameTransform("world", "camera", Mat4.translation(10, 0, 0) @ Mat4.scale(1000, 1000, 1000))
        result = transform.apply(FramedPoint("world", Vec3(1, 2, 3)))
        self.assertEqual(result.frame_id, "camera")
        self.assertEqual(result.coordinates, Vec3(1010, 2000, 3000))

    def test_transform_rejects_point_in_wrong_source_frame(self):
        transform = FrameTransform("world", "camera", Mat4.identity())
        with self.assertRaises(ValueError):
            transform.apply(FramedPoint("sensor", Vec3(0, 0, 0)))

    def test_frame_requires_valid_handedness_and_axis_convention(self):
        with self.assertRaises(ValueError):
            CoordinateFrame("bad", "unknown", ("x", "y", "z"), metres)
        with self.assertRaises(ValueError):
            CoordinateFrame("bad", "right", ("x", "x", "z"), metres)


if __name__ == "__main__":
    unittest.main()
