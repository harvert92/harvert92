import unittest

from snapshot import disk_summary


class DiskSummaryTests(unittest.TestCase):
    def test_half_free(self):
        gib = 1024 ** 3
        result = disk_summary(100 * gib, 50 * gib)
        self.assertEqual(result["free_gib"], 50)
        self.assertEqual(result["free_percent"], 50)
        self.assertFalse(result["low_space_notice"])

    def test_low_space(self):
        self.assertTrue(disk_summary(100, 9)["low_space_notice"])

    def test_threshold(self):
        self.assertFalse(disk_summary(100, 10)["low_space_notice"])

    def test_invalid_capacity(self):
        for total, free in [(0, 0), (100, 101), (100, -1)]:
            with self.assertRaises(ValueError):
                disk_summary(total, free)


if __name__ == "__main__":
    unittest.main()
