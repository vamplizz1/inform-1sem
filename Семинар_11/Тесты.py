import importlib.util
import pathlib
import unittest

from Быстрая_сортировка import quicksort


root = pathlib.Path(__file__).resolve().parents[1]


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, root / path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


prime_factors = load('factors', 'Функции_и_NumPy_решения/02_Простые_множители.py').prime_factors
least_squares = load('least_squares', 'Функции_и_NumPy_решения/06_Коэффициенты_МНК.py').least_squares
Caesar = load('ciphers', 'Семинар_10_Шифры/Шифры.py').Caesar


class TestPrimeFactors(unittest.TestCase):
    def test_one(self):
        self.assertEqual(prime_factors(1), [])

    def test_prime(self):
        self.assertEqual(prime_factors(17), [17])

    def test_composite(self):
        self.assertEqual(prime_factors(360), [2, 2, 2, 3, 3, 5])

    def test_invalid(self):
        with self.assertRaises(ValueError):
            prime_factors(0)


class TestLeastSquares(unittest.TestCase):
    def test_line(self):
        a, b = least_squares([0, 1, 2, 3], [1, 3, 5, 7])
        self.assertAlmostEqual(a, 2)
        self.assertAlmostEqual(b, 1)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            least_squares([1, 1], [2, 3])
        with self.assertRaises(ValueError):
            least_squares([1], [2])


class TestQuicksort(unittest.TestCase):
    def test_cases(self):
        for values in ([], [1], [3, 1, 2], [4, 4, 1, 2, 1], [-3, 0, -8, 2]):
            self.assertEqual(quicksort(values), sorted(values))


class TestCaesar(unittest.TestCase):
    def test_roundtrip(self):
        for key in (0, 1, 3, 33, -5):
            cipher = Caesar(key)
            text = 'Привет, Ёж! 123'
            self.assertEqual(cipher.decode(cipher.encode(text)), text)

    def test_known_shift(self):
        self.assertEqual(Caesar(1).encode('АБВ'), 'БВГ')


if __name__ == '__main__':
    unittest.main()
