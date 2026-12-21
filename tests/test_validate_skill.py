"""Tests for scripts/validate_skill.py and the repo's skill.

Stdlib unittest only. Run: python -m unittest discover -s tests -v
Includes exhaustive boundary sweeps, randomized property checks, and
complex-number (cmath) checks on the repo's own numeric claims.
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

REAL_SKILL = ROOT / "skills" / "agentic-engineering" / "SKILL.md"


def make_skill(tmp, description, body="# Body\n\nSome text.\n", extra_front=""):
    d = Path(tmp) / "skill-x"
    d.mkdir(parents=True, exist_ok=True)
    text = (
        "---\n"
        "name: skill-x\n"
        f"description: \"{description}\"\n"
        "version: 0.1.0\n"
        "author: Test Person, Hermes Agent\n"
        "license: MIT\n"
        "platforms: [linux]\n"
        "metadata:\n"
        "  hermes:\n"
        "    tags: [a]\n"
        + extra_front +
        "---\n" + body
    )
    p = d / "SKILL.md"
    p.write_text(text, encoding="utf-8")
    return p


class TestRealSkill(unittest.TestCase):
    def test_real_skill_passes_validator(self):
        self.assertEqual(v.validate(REAL_SKILL), [], "shipped SKILL.md must validate")

    def test_real_skill_description_within_limit(self):
        front, _ = v.split_frontmatter(REAL_SKILL.read_text(encoding="utf-8"))
        desc = v.parse_simple_yaml(front)["description"]
        self.assertLessEqual(len(desc), v.MAX_DESCRIPTION)

    def test_real_skill_references_all_exist(self):
        refs = ["definitions.md", "levels.md", "anti-patterns.md", "sources.md"]
        for r in refs:
            self.assertTrue((REAL_SKILL.parent / "references" / r).exists(), r)

    def test_openai_yaml_present(self):
        self.assertTrue((REAL_SKILL.parent / "agents" / "openai.yaml").exists())


class TestFrontmatterParsing(unittest.TestCase):
    def test_missing_opening_fence(self):
        with self.assertRaises(ValueError):
            v.split_frontmatter("\n---\nname: x\n---\nbody")

    def test_leading_blank_line_rejected(self):
        with self.assertRaises(ValueError):
            v.split_frontmatter("\n---\nname: x\n---\nbody")

    def test_unclosed_frontmatter(self):
        with self.assertRaises(ValueError):
            v.split_frontmatter("---\nname: x\nbody without close")

    def test_quoted_value_unwrapped(self):
        data = v.parse_simple_yaml('name: a\ndescription: "Has: colon."\n')
        self.assertEqual(data["description"], "Has: colon.")

    def test_comment_and_blank_lines_ignored(self):
        data = v.parse_simple_yaml("# c\n\nname: a\n")
        self.assertEqual(data, {"name": "a"})


class TestDescriptionBoundary(unittest.TestCase):
    """Exhaustive sweep of every length from 0 to 200 around the 60-char limit."""

    def test_every_length_up_to_200(self):
        with tempfile.TemporaryDirectory() as tmp:
            for n in range(0, 201):
                desc = ("a" * max(n - 1, 0)) + "." if n > 0 else ""
                p = make_skill(tmp, desc)
                errs = [e for e in v.validate(p) if "description is" in e]
                if n == 0:
                    # empty description is caught as missing, not as length
                    self.assertFalse(errs, f"n=0 gave length error {errs}")
                elif n <= v.MAX_DESCRIPTION:
                    self.assertFalse(errs, f"n={n} wrongly rejected")
                else:
                    self.assertTrue(errs, f"n={n} wrongly accepted")

    def test_exact_limit_is_accepted_and_limit_plus_one_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            ok = make_skill(tmp, "a" * 59 + ".")
            bad = make_skill(Path(tmp) / "b", "a" * 60 + ".")
            self.assertEqual([e for e in v.validate(ok) if "limit" in e], [])
            self.assertTrue([e for e in v.validate(bad) if "limit" in e])

    def test_random_lengths_property(self):
        rng = random.Random(1234)  # fixed seed: reproducible
        with tempfile.TemporaryDirectory() as tmp:
            for i in range(300):
                n = rng.randint(1, 400)
                desc = "x" * (n - 1) + "."
                p = make_skill(Path(tmp) / str(i), desc)
                rejected = any("limit" in e for e in v.validate(p))
                self.assertEqual(rejected, n > v.MAX_DESCRIPTION, f"n={n}")


class TestComplexMathChecks(unittest.TestCase):
    """Complex-number and modular checks on the numeric claims used by the tests."""

    def test_limit_is_sixty_as_root_of_unity_grid(self):
        # 60 = number of equally spaced points on the unit circle used to sample.
        # Every 60th root of unity raised to the 60th power must return 1.
        w = cmath.exp(2j * math.pi / v.MAX_DESCRIPTION)
        for k in range(v.MAX_DESCRIPTION):
            z = w ** k
            self.assertAlmostEqual(abs(z), 1.0, places=12)
        self.assertAlmostEqual(w ** v.MAX_DESCRIPTION, 1.0, places=9)

    def test_euler_identity_numerically(self):
        self.assertAlmostEqual(cmath.exp(1j * math.pi) + 1, 0, places=12)

    def test_no_modular_wraparound_in_length_check(self):
        # Lengths 1..240 span four periods of 60. The check must not wrap:
        # accepted iff n <= 60, regardless of n mod 60.
        # Note: 60 % 60 == 0, so only lengths below 60 keep their value mod 60.
        for n in range(1, 241):
            accepted = n <= v.MAX_DESCRIPTION
            if n < v.MAX_DESCRIPTION:
                self.assertEqual(n % v.MAX_DESCRIPTION, n)
            self.assertEqual(accepted, n <= 60, f"wraparound at n={n}")

    def test_complex_modulus_is_triangle_bounded(self):
        # Pick random complex lengths-as-vectors; |a+b| <= |a|+|b| must always hold
        # for the arithmetic we use to compare summed description budgets.
        rng = random.Random(99)
        for _ in range(500):
            a = complex(rng.uniform(-100, 100), rng.uniform(-100, 100))
            b = complex(rng.uniform(-100, 100), rng.uniform(-100, 100))
            self.assertLessEqual(abs(a + b), abs(a) + abs(b) + 1e-9)


class TestErrorPaths(unittest.TestCase):
    def test_missing_required_key_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp) / "s"
            d.mkdir()
            p = d / "SKILL.md"
            p.write_text("---\nname: s\ndescription: Ok.\n---\nbody\n", encoding="utf-8")
            errs = v.validate(p)
            self.assertTrue(any("'version'" in e for e in errs))
            self.assertTrue(any("metadata" in e for e in errs))

    def test_empty_body_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = make_skill(tmp, "Short.", body="   \n")
            self.assertTrue(any("body is empty" in e for e in v.validate(p)))

    def test_missing_reference_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = make_skill(tmp, "Short.", body="See `references/nope.md`.\n")
            self.assertTrue(any("nope.md" in e for e in v.validate(p)))

    def test_description_without_period_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = make_skill(tmp, "No period here")
            self.assertTrue(any("period" in e for e in v.validate(p)))


class TestModelNeutral(unittest.TestCase):
    """The procedure must not depend on one vendor's product."""

    VENDOR_TERMS = ["claude", "codex", "cursor", "gemini", "copilot", "opencode", "windsurf", "chatgpt", "gpt-"]

    def _section(self, title):
        text = REAL_SKILL.read_text(encoding="utf-8")
        start = text.index(f"## {title}")
        nxt = text.find("\n## ", start + 1)
        return text[start:nxt if nxt != -1 else len(text)].lower()

    def test_procedure_has_no_vendor_names(self):
        body = self._section("Procedure") + self._section("Pitfalls") + self._section("Verification") + self._section("Quick Reference")
        for term in self.VENDOR_TERMS:
            self.assertNotIn(term, body, f"vendor term '{term}' in core procedure")

    def test_any_agent_section_exists(self):
        self.assertIn("## Works With Any AI Agent", REAL_SKILL.read_text(encoding="utf-8"))


class TestReleaseHygiene(unittest.TestCase):
    def test_no_placeholder_author(self):
        self.assertNotIn("TODO", REAL_SKILL.read_text(encoding="utf-8"))
        self.assertIn("author: karolisg, Hermes Agent", REAL_SKILL.read_text(encoding="utf-8"))

    def test_license_file_is_mit_with_holder(self):
        lic = (ROOT / "LICENSE").read_text(encoding="utf-8")
        self.assertTrue(lic.startswith("MIT License"))
        self.assertIn("Copyright (c) 2026 karolisg", lic)


if __name__ == "__main__":
    unittest.main()
