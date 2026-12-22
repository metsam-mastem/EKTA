import math
import unittest

from ekta_runtime.geometry import Mat4, Vec2, Vec3, bezier_point, ray_plane_intersection


class VectorTests(unittest.TestCase):
    def test_vec2_distance_and_normalize(self):
        value = Vec2(3., 4.)
        self.assertAlmostEqual(value.norm(), 5.)
        self.assertAlmostEqual(value.normalized().norm(), 1.)

    def test_vec3_dot_cross_and_distance(self):
        x, y = Vec3(1., 0., 0.), Vec3(0., 1., 0.)
        self.assertEqual(x.dot(y), 0.)
        self.assertEqual(x.cross(y), Vec3(0., 0., 1.))
        self.assertAlmostEqual(x.distance_to(y), math.sqrt(2.))

    def test_zero_vector_cannot_be_normalized(self):
        with self.assertRaises(ValueError):
            Vec3(0., 0., 0.).normalized()

    def test_non_finite_component_is_rejected(self):
        with self.assertRaises(ValueError):
            Vec3(float("nan"), 0., 0.)


class TransformTests(unittest.TestCase):
    def test_identity_translation_scale_and_composition(self):
        point = Vec3(1., 1., 1.)
        self.assertEqual(Mat4.identity().transform_point(point), point)
        self.assertEqual(Mat4.translation(4., -2., 1.).transform_point(point),
                         Vec3(5., -1., 2.))
        self.assertEqual(Mat4.scale(2., 3., 4.).transform_point(point),
                         Vec3(2., 3., 4.))
        composed = Mat4.translation(1., 0., 0.) @ Mat4.scale(2., 2., 2.)
        self.assertEqual(composed.transform_point(point), Vec3(3., 2., 2.))


class CurveTests(unittest.TestCase):
    def test_linear_bezier_endpoints_and_midpoint(self):
        points = [Vec2(0., 0.), Vec2(2., 2.)]
        self.assertEqual(bezier_point(points, 0.), points[0])
        self.assertEqual(bezier_point(points, 1.), points[1])
        self.assertEqual(bezier_point(points, .5), Vec2(1., 1.))

    def test_cubic_bezier_midpoint(self):
        points = [Vec3(0., 0., 0.), Vec3(0., 2., 0.),
                  Vec3(2., 2., 0.), Vec3(2., 0., 0.)]
        self.assertEqual(bezier_point(points, .5), Vec3(1., 1.5, 0.))


class IntersectionTests(unittest.TestCase):
    def test_ray_plane_hit_and_behind_origin_miss(self):
        hit = ray_plane_intersection(Vec3(0., 0., 0.), Vec3(0., 0., 1.),
                                     Vec3(0., 0., 5.), Vec3(0., 0., 1.))
        self.assertEqual(hit, Vec3(0., 0., 5.))
        self.assertIsNone(ray_plane_intersection(
            Vec3(0., 0., 0.), Vec3(0., 0., -1.),
            Vec3(0., 0., 5.), Vec3(0., 0., 1.)))

    def test_parallel_and_coplanar_return_none(self):
        self.assertIsNone(ray_plane_intersection(
            Vec3(0., 0., 1.), Vec3(1., 0., 0.),
            Vec3(0., 0., 0.), Vec3(0., 0., 1.)))
        self.assertIsNone(ray_plane_intersection(
            Vec3(0., 0., 0.), Vec3(1., 0., 0.),
            Vec3(0., 0., 0.), Vec3(0., 0., 1.)))


if __name__ == "__main__":
    unittest.main()
