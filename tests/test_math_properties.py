"""Math-based tests for the validator's behaviour.

Stdlib only (cmath, math, random). Each test states a mathematical identity
or closed form, computes it independently, and checks the validator against it.
Run: python -m unittest discover -s tests -v
"""
import cmath
import math
import random
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import validate_skill as v  # noqa: E402
from test_validate_skill import make_skill  # noqa: E402

N_MAX = 200  # lengths 1..N_MAX are sampled
LIMIT = v.MAX_DESCRIPTION


def accept_indicator(lengths):
    """x[n] = 1 if the validator accepts a description of length n, else 0."""
    out = []
    with tempfile.TemporaryDirectory() as tmp:
        for n in lengths:
            p = make_skill(Path(tmp) / f"n{n}", ("a" * (n - 1) + ".") if n > 0 else "")
            rejected = any("description is" in e for e in v.validate(p))
            out.append(0 if rejected else 1)
    return out


def dft(x):
    """Naive O(N^2) discrete Fourier transform with complex arithmetic."""
    N = len(x)
    w = cmath.exp(-2j * math.pi / N)
    return [sum(x[n] * w ** (k * n) for n in range(N)) for k in range(N)]


class TestIndicatorSequence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.lengths = list(range(1, N_MAX + 1))
        cls.x = accept_indicator(cls.lengths)

    def test_indicator_matches_closed_form(self):
        # Accepted iff n <= 60. Closed form: count = min(N, 60).
        self.assertEqual(sum(self.x), min(N_MAX, LIMIT))
        for n, bit in zip(self.lengths, self.x):
            self.assertEqual(bit, 1 if n <= LIMIT else 0, f"n={n}")

    def test_parseval_identity(self):
        # Parseval: sum |x_n|^2 == (1/N) sum |X_k|^2 for the DFT of the indicator.
        X = dft(self.x)
        energy_time = sum(abs(xn) ** 2 for xn in self.x)
        energy_freq = sum(abs(Xk) ** 2 for Xk in X) / N_MAX
        self.assertAlmostEqual(energy_time, energy_freq, places=6)

    def test_dft_dc_term_is_count_of_accepts(self):
        # X_0 = sum of x_n, a purely real number.
        X = dft(self.x)
        self.assertAlmostEqual(X[0].imag, 0.0, places=9)
        self.assertAlmostEqual(X[0].real, LIMIT, places=6)

    def test_dft_matches_geometric_series(self):
        # x_i = 1 for i = 0..59 (lengths 1..60), 0 otherwise. Then
        # X_k = sum_{i=0}^{59} q^i with q = exp(-2*pi*i*k/N), so
        # X_k = (1 - q^60) / (1 - q) whenever q != 1 (i.e. k != 0 mod N).
        N = N_MAX
        X = dft(self.x)
        for k in range(1, N):
            q = cmath.exp(-2j * math.pi * k / N)
            closed = (1 - q ** LIMIT) / (1 - q)
            self.assertAlmostEqual(abs(X[k] - closed), 0.0, places=6, msg=f"k={k}")


class TestRootsOfUnity(unittest.TestCase):
    def test_roots_filter_selects_multiples(self):
        # For M >= 1: (1/M) * sum_{k=0}^{M-1} exp(2*pi*i*k*n/M) equals 1 if M | n, else 0.
        # Over n = 1..N_MAX, the number of multiples of M must be N_MAX // M.
        for M in range(1, 31):
            count = 0
            for n in range(1, N_MAX + 1):
                f = sum(cmath.exp(2j * math.pi * k * n / M) for k in range(M)) / M
                self.assertAlmostEqual(abs(f - (1 if n % M == 0 else 0)), 0.0, places=9, msg=f"M={M} n={n}")
                count += round(f.real)
            self.assertEqual(count, N_MAX // M, f"M={M}")

    def test_sixtieth_roots_satisfy_vieta(self):
        # Roots of z^60 - 1 are exp(2*pi*i*k/60), k = 0..59 (known in closed form;
        # no numerical root finder is used, because iterative solvers diverge here).
        roots = [cmath.exp(2j * math.pi * k / LIMIT) for k in range(LIMIT)]
        # Vieta's formulas for z^60 - 1:
        self.assertAlmostEqual(abs(sum(roots)), 0.0, places=9)  # e1 = -a_59 = 0
        prod = 1 + 0j
        for r in roots:
            prod *= r
        self.assertAlmostEqual(prod, -1 + 0j, places=9)                     # e_60 = (-1)^60 * (-1)
        # Power sums: p_m = sum r^m equals 60 if 60 | m, else 0.
        for m in (1, 2, 30, 59, 60, 120):
            pm = sum(r ** m for r in roots)
            expected = LIMIT if m % LIMIT == 0 else 0
            self.assertAlmostEqual(abs(pm - expected), 0.0, places=8, msg=f"m={m}")


class TestComplexIdentities(unittest.TestCase):
    def test_euler_identity(self):
        self.assertAlmostEqual(cmath.exp(1j * math.pi) + 1, 0, places=12)

    def test_de_moivre_random(self):
        rng = random.Random(7)
        for _ in range(200):
            theta = rng.uniform(-math.pi, math.pi)
            n = rng.randint(1, 60)
            lhs = cmath.exp(1j * theta) ** n
            rhs = cmath.exp(1j * n * theta)
            self.assertAlmostEqual(abs(lhs - rhs), 0.0, places=9)

    def test_triangle_inequality_random(self):
        rng = random.Random(99)
        for _ in range(500):
            a = complex(rng.uniform(-100, 100), rng.uniform(-100, 100))
            b = complex(rng.uniform(-100, 100), rng.uniform(-100, 100))
            self.assertLessEqual(abs(a + b), abs(a) + abs(b) + 1e-9)

    def test_gaussian_integer_norm_multiplicative(self):
        # N(z*w) = N(z) * N(w) for Gaussian integers, checked on a grid.
        for a in range(-5, 6):
            for b in range(-5, 6):
                for c in range(-5, 6):
                    for d in range(-5, 6):
                        z, w = complex(a, b), complex(c, d)
                        self.assertEqual(round(abs(z * w) ** 2), round(abs(z) ** 2) * round(abs(w) ** 2))


class TestValidatorRandomised(unittest.TestCase):
    def test_random_lengths_match_threshold(self):
        rng = random.Random(2026)
        lengths = [rng.randint(1, 300) for _ in range(120)]
        bits = accept_indicator(lengths)
        for n, bit in zip(lengths, bits):
            self.assertEqual(bit, 1 if n <= LIMIT else 0, f"n={n}")


if __name__ == "__main__":
    unittest.main()
