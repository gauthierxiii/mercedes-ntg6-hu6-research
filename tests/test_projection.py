# SPDX-License-Identifier: MIT
import unittest
from tools.viewport import coverage
from tools.compare_view import View, compare


class ProjectionTests(unittest.TestCase):
    base = View(480, 180, 320, 180, 120, 90)

    def test_sidebar(self):
        self.assertEqual(coverage(1280, 720, 960, 720), (.75, 1, .75))

    def test_full(self):
        self.assertEqual(coverage(1280, 720, 1280, 720), (1, 1, 1))

    def test_quarter(self):
        self.assertEqual(coverage(1280, 720, 640, 360), (.5, .5, .25))

    def test_invalid_bounds(self):
        for i in range(4):
            for bad in (0, -1):
                dims = [480, 180, 320, 180]
                dims[i] = bad
                with self.assertRaises(ValueError):
                    coverage(*dims)
        for dims in [(480, 180, 481, 180), (480, 180, 320, 181)]:
            with self.assertRaises(ValueError):
                coverage(*dims)

    def test_more_map(self):
        self.assertEqual(compare(self.base, View(480,180,480,180,120,90))[2:], (1.5,1,1))

    def test_stretched(self):
        self.assertEqual(compare(self.base, View(480,180,480,180,180,90))[2:], (1,1,1.5))

    def test_cropped(self):
        x, y, shape = compare(self.base, View(480,180,480,180,180,135))[2:]
        self.assertEqual(x, 1)
        self.assertAlmostEqual(y, 2/3)
        self.assertEqual(shape, 1)

    def test_uniform_photo_resize(self):
        self.assertEqual(compare(self.base, View(960,360,640,360,240,180))[2:], (1,1,1))

    def test_bad_landmarks(self):
        for value in (0, -1, 400, float('nan'), float('inf')):
            with self.assertRaises(ValueError):
                compare(self.base, self.base._replace(span_x=value))
