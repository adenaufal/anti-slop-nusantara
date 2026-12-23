"""python3 -m unittest discover tools"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import profile_corpus as P
import screen


class Profile(unittest.TestCase):
    def test_diacritics_do_not_split_words(self):
        # Baseline lama memecah "nyaéta" jadi "nya" + "ta".
        self.assertEqual(P.words("Nyaéta téh"), ["nyaeta", "teh"])

    def test_variety(self):
        self.assertEqual(P.variety("Ndang adong be, nunga suda.", "batak-toba"), "toba")
        self.assertEqual(P.variety("Inda adong be, madung sidung.", "batak-toba"), "mandailing")
        self.assertEqual(P.variety("Ieu téh", "sundanese"), "ber-e")

    def test_rate(self):
        p = P.profile(["Yo wis. Aku mangan sega."], "javanese")
        self.assertEqual(p["laju_per_1000"]["wacana"], round(1000 / 5, 1))


class Screen(unittest.TestCase):
    def test_fails_on_dash_and_leak(self):
        fail, _ = screen.check("Aku mangan \u2014 sega yang enak.", "javanese")
        self.assertEqual(len(fail), 2)

    def test_yang_allowed_in_minang(self):
        self.assertEqual(screen.check("Urang yang tibo.", "minangkabau")[0], [])
        self.assertTrue(screen.check("Urang untuk tibo.", "minangkabau")[0])

    def test_uniform_cadence_flagged(self):
        _, look = screen.check("Aku mangan sega. Kowe ngombe banyu. Dheweke tuku roti. Bapak maca koran.", "javanese")
        self.assertTrue(any("seragam" in m for m in look))

    def test_blocks(self):
        self.assertEqual(screen.blocks("# x\n\n## 1\n\na\n\n## 2 judul\n\nb\n"), [(1, "a"), (2, "b")])


if __name__ == "__main__":
    unittest.main()
