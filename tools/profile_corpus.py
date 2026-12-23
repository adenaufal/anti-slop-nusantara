#!/usr/bin/env python3
"""Profil statistik teks bahasa daerah: korpus NusaParagraph atau sampel LLM.

Korpus:
  git clone --depth 1 https://github.com/IndoNLP/nusa-writes /path/nusa-writes
  python3 tools/profile_corpus.py corpus /path/nusa-writes javanese
  python3 tools/profile_corpus.py corpus /path/nusa-writes batak-toba --varietas toba

Sampel (satu paragraf per blok, dipisah baris '###'):
  python3 tools/profile_corpus.py sample javanese berkas.txt [berkas2.txt ...]

Definisi metrik (sama untuk kedua sisi, jadi selisihnya bisa dibandingkan):
  kata     deretan huruf Unicode, huruf kecil, diakritik dibuang (é dan e
           dihitung kata yang sama, karena penutur Sunda menulis dua-duanya)
  kalimat  dipotong setelah . ! ? yang diikuti spasi
  laju     kemunculan per 1000 kata

Keluaran: JSON ke stdout. Daftar kata per kategori ada di tools/lang.json.
"""
import argparse
import csv
import json
import re
import statistics
import sys
import unicodedata
from collections import Counter
from pathlib import Path

LANG = json.loads((Path(__file__).parent / "lang.json").read_text(encoding="utf-8"))
SPLITS = ("train", "valid", "test")
KATEGORI = ("wacana", "partikel_gramatikal", "demonstrativa", "negasi",
            "konektif_formal", "first_person")


def words(text):
    text = unicodedata.normalize("NFD", text.lower())
    text = "".join(c for c in text if not unicodedata.combining(c))
    return re.findall(r"[^\W\d_]+", text)


def sentences(text):
    return [s for s in re.split(r"(?<=[.!?])\s+", text.strip()) if words(s)]


def variety(text, lang):
    """Tebak varietas satu paragraf dari kata yang khas satu varietas.

    Sunda dibedakan dari ejaan: 'tanpa-e' (penulis tidak memakai huruf é) dan
    'ber-e'. Alasannya ada di sundanese/research/RESEARCH.md.
    """
    if lang == "sundanese":
        return "ber-e" if "é" in unicodedata.normalize("NFC", text.lower()) else "tanpa-e"
    w = words(text)
    hits = {v: sum(x in mark for x in w) for v, mark in LANG["_penanda_varietas"][lang].items()}
    (top, n), (_, rest) = sorted(hits.items(), key=lambda kv: -kv[1])
    if n >= 2 and n >= 3 * rest:
        return top
    return "campur" if rest else "tak_tentu"


def load_corpus(root, code):
    seen, out = set(), []
    for split in SPLITS:
        path = Path(root) / "data" / f"nusa_alinea-paragraph-{code}-{split}.csv"
        with open(path, encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f):
                text = row["text"].strip()
                if text and text not in seen:
                    seen.add(text)
                    out.append(text)
    return out


def load_samples(paths):
    out = []
    for p in paths:
        blocks = re.split(r"^###.*$", Path(p).read_text(encoding="utf-8"), flags=re.M)
        out += [b.strip() for b in blocks if b.strip()]
    return out


def profile(paragraphs, lang):
    if not paragraphs:
        raise ValueError("tidak ada paragraf untuk diprofil")
    cfg = LANG[lang]
    sents = [sentences(p) for p in paragraphs]
    flat = [s for ss in sents for s in ss]
    lengths = [len(words(s)) for s in flat]
    freq = Counter(w for p in paragraphs for w in words(p))
    n = sum(freq.values())

    def rate(vocab):
        return round(1000 * sum(freq[w] for w in set(vocab)) / n, 1)

    def pct(hits, total):
        return round(100 * hits / total, 1)

    # SD panjang kalimat di dalam satu paragraf: tidak tercampur beda antarpenulis.
    inner = [statistics.pstdev([len(words(s)) for s in ss]) for ss in sents if len(ss) >= 3]
    firsts = [words(s)[0] for s in flat]
    out = {
        "paragraf": len(paragraphs), "kalimat": len(flat), "kata": n,
        "panjang_kalimat_rerata": round(statistics.mean(lengths), 1),
        "panjang_kalimat_sd": round(statistics.pstdev(lengths), 1),
        "sd_dalam_paragraf_median": round(statistics.median(inner), 1) if inner else None,
        "pct_kalimat_maks_8_kata": pct(sum(x <= 8 for x in lengths), len(lengths)),
        "pct_kalimat_min_25_kata": pct(sum(x >= 25 for x in lengths), len(lengths)),
        "laju_per_1000": {k: rate(cfg[k]) for k in KATEGORI if k in cfg},
        "laju_kata_fungsi_id": rate(LANG["_id_fungsi"]),
        "pct_paragraf_tanpa_partikel_wacana": pct(
            sum(not set(words(p)) & set(cfg["wacana"]) for p in paragraphs), len(paragraphs)),
        "pct_paragraf_ada_orang_pertama": pct(
            sum(bool(set(words(p)) & set(cfg["first_person"])) for p in paragraphs), len(paragraphs)),
        "pct_pembuka_konektif_formal": pct(
            sum(f in cfg["pembuka_formal"] for f in firsts), len(firsts)),
        "pct_paragraf_buka_era_modern": pct(
            sum(" ".join(words(p)).startswith(tuple(cfg["pembuka_era"])) for p in paragraphs),
            len(paragraphs)),
        "pct_kalimat_akhir_ajakan_moral": pct(
            sum(bool(set(words(ss[-1])) & set(cfg["penutup_moral"])) for ss in sents if ss),
            len(paragraphs)),
        "dash_per_paragraf": round(sum(len(re.findall("[\u2013\u2014]", p)) for p in paragraphs)
                                   / len(paragraphs), 4),
        "rincian": {k: {w: freq[w] for w in sorted(set(cfg[k]), key=lambda w: -freq[w]) if freq[w]}
                    for k in KATEGORI if k in cfg},
        "pembuka_teratas": dict(Counter(firsts).most_common(20)),
        "kata_teratas": dict(freq.most_common(60)),
    }
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="mode", required=True)
    langs = [k for k in LANG if not k.startswith("_")]
    c = sub.add_parser("corpus")
    c.add_argument("root")
    c.add_argument("lang", choices=langs)
    c.add_argument("--varietas", help="javanese: arek|tengahan, sundanese: tanpa-e|ber-e, "
                                      "batak-toba: toba|mandailing")
    s = sub.add_parser("sample")
    s.add_argument("lang", choices=langs)
    s.add_argument("files", nargs="+")
    a = ap.parse_args()

    meta = {"bahasa": a.lang}
    if a.mode == "corpus":
        texts = load_corpus(a.root, LANG[a.lang]["code"])
        meta["sumber"] = "NusaParagraph (IndoNLP/nusa-writes, Apache-2.0), train+valid+test, dedup"
        if a.lang in LANG["_penanda_varietas"] or a.lang == "sundanese":
            labels = [variety(t, a.lang) for t in texts]
            meta["sebaran_varietas"] = dict(Counter(labels).most_common())
            if a.varietas:
                texts = [t for t, v in zip(texts, labels) if v == a.varietas]
                meta["varietas"] = a.varietas
        elif a.varietas:
            ap.error(f"{a.lang} tidak punya pembagian varietas")
    else:
        texts = load_samples(a.files)
        meta["sumber"] = [Path(f).name for f in a.files]
    json.dump({**meta, **profile(texts, a.lang)}, sys.stdout, ensure_ascii=False, indent=1)
    print()


if __name__ == "__main__":
    main()
