#!/usr/bin/env python3
"""Self-screen (Langkah 2 di ITERATION.md): tangkap yang bisa di-grep sebelum
menit reviewer terpakai.

  python3 tools/screen.py round javanese javanese/research/rounds/round-1-output.md
  python3 tools/screen.py repo

Mode round membaca blok '## N' (satu per prompt golden test set).
  GAGAL   wajib dibereskan sebelum packet dikirim (exit 1)
  CEK     dibaca manusia dulu, bisa jadi memang wajar
Mode repo memastikan tidak ada em/en dash di berkas yang dilacak git.
"""
import argparse
import re
import statistics
import subprocess
import sys
from pathlib import Path

from profile_corpus import LANG, sentences, words

ROOT = Path(__file__).resolve().parents[1]
DASH = re.compile("[\u2013\u2014]")
# Kutipan korpus dan sampel LLM adalah data mentah, tidak disunting.
DATA = re.compile(r"/research/(native-reference-samples\.csv|native-baseline.*\.json|samples/)")
# Penutur Minang menulis "yang", "dengan", dan "namun" (lihat baseline), jadi bukan kegagalan.
ID_WAJAR = {"minangkabau": {"yang", "dengan", "namun"}}


def blocks(text):
    parts = re.split(r"^## (\d+)\b.*$", text, flags=re.M)
    return [(int(n), body.strip()) for n, body in zip(parts[1::2], parts[2::2])]


def check(text, lang):
    """Kembalikan (gagal, cek): dua daftar pesan untuk satu keluaran."""
    cfg, w, sents = LANG[lang], words(text), sentences(text)
    fail, look = [], []
    if DASH.search(text):
        fail.append("ada em/en dash")
    leaked = sorted(set(w) & set(LANG["_id_fungsi"]) - ID_WAJAR.get(lang, set()))
    if leaked:
        fail.append("kata fungsi Indonesia: " + ", ".join(leaked))
    if " ".join(w).startswith(tuple(cfg["pembuka_era"])):
        fail.append("pembuka 'di era modern'")
    lengths = [len(words(s)) for s in sents]
    if len(lengths) >= 4 and statistics.pstdev(lengths) < 2.5:
        look.append(f"panjang kalimat seragam {lengths}")
    if len(w) >= 40 and not set(w) & set(cfg["wacana"]):
        look.append("tanpa partikel wacana")
    if len(sents) >= 3 and set(words(sents[-1])) & set(cfg["penutup_moral"]):
        look.append("penutup mungkin nasihat: " + sents[-1].strip()[:90])
    openers = [words(s)[0] for s in sents]
    if sum(o in cfg["pembuka_formal"] for o in openers) >= 2:
        look.append("dua+ kalimat dibuka konektif formal")
    return fail, look


def screen_round(lang, path):
    items = blocks(Path(path).read_text(encoding="utf-8"))
    if not items:
        sys.exit(f"{path}: tidak ada blok '## N'")
    failed = False
    for n, body in items:
        fail, look = check(body, lang)
        failed |= bool(fail)
        for tag, msgs in (("GAGAL", fail), ("CEK", look)):
            for m in msgs:
                print(f"#{n:<3}{tag:<6}{m}")
    print(f"{len(items)} blok diperiksa, {'ADA yang gagal' if failed else 'nol gagal'}")
    return failed


def screen_repo():
    files = subprocess.check_output(
        ["git", "-C", str(ROOT), "ls-files", "-co", "--exclude-standard"], text=True).splitlines()
    bad = False
    for f in files:
        path = ROOT / f
        if DATA.search("/" + f) or not path.is_file():
            continue
        for i, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if DASH.search(line):
                bad = True
                print(f"{f}:{i}: {line.strip()[:100]}")
    print("ADA dash" if bad else f"nol dash di {len(files)} berkas")
    return bad


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="mode", required=True)
    r = sub.add_parser("round")
    r.add_argument("lang", choices=[k for k in LANG if not k.startswith("_")])
    r.add_argument("file")
    sub.add_parser("repo")
    a = ap.parse_args()
    sys.exit(screen_round(a.lang, a.file) if a.mode == "round" else screen_repo())


if __name__ == "__main__":
    main()
