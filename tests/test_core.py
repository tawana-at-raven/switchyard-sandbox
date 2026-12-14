import unittest

from app import core


class CoreTest(unittest.TestCase):
    def test_add(self):
        self.assertEqual(core.add(2, 3), 5)

    def test_version(self):
        self.assertRegex(core.version(), r"^\d+\.\d+\.\d+$")
