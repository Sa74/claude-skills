import unittest

from bytesize import format_size, parse_size


class FormatSize(unittest.TestCase):
    def test_si(self):
        for n, expected in [(0, "0 B"), (999, "999 B"), (1000, "1.0 kB"), (1536, "1.5 kB"), (5_000_000, "5.0 MB")]:
            self.assertEqual(format_size(n), expected)

    def test_binary(self):
        self.assertEqual(format_size(1536, binary=True), "1.5 KiB")
        self.assertEqual(format_size(1024 ** 3, binary=True), "1.0 GiB")

    def test_precision(self):
        self.assertEqual(format_size(1234567, precision=3), "1.235 MB")

    def test_negative(self):
        with self.assertRaises(ValueError):
            format_size(-1)


class ParseSize(unittest.TestCase):
    def test_parse(self):
        for text, expected in [("300", 300), ("1.5 kB", 1500), ("2MiB", 2 * 1024 ** 2), ("4 k", 4000), (" 1 GB ", 10 ** 9)]:
            self.assertEqual(parse_size(text), expected)

    def test_rejects(self):
        for bad in ["", "abc", "1.5 zB", "--3"]:
            with self.assertRaises(ValueError):
                parse_size(bad)

    def test_round_trip(self):
        for n in [0, 1, 999, 1000, 123456, 10 ** 12]:
            self.assertEqual(parse_size(str(n)), n)


if __name__ == "__main__":
    unittest.main()
