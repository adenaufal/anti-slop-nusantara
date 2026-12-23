#!/usr/bin/env python3
"""Bungkus satu bahasa jadi paket .skill untuk dites (Langkah 1 di ITERATION.md).

  python3 tools/build_skill.py javanese      # hasil: dist/<nama>-prototype.skill

SKILL.md merujuk ../common/structural-core.md, yang tidak ikut terpasang kalau
foldernya di-zip begitu saja. Skrip ini menyalinnya ke references/ dan
membetulkan rujukannya. Paket ini untuk siklus review, bukan untuk rilis.
"""
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CORE = "../common/structural-core.md"


def build(lang, outdir=ROOT / "dist"):
    src = ROOT / lang
    skill = (src / "SKILL.md").read_text(encoding="utf-8")
    name = re.search(r"^name:\s*(\S+)$", skill, re.M).group(1)
    files = {"SKILL.md": skill.replace(CORE, "references/structural-core.md"),
             "references/structural-core.md": (ROOT / CORE[3:]).read_text(encoding="utf-8")}
    for ref in sorted((src / "references").glob("*.md")):
        files[f"references/{ref.name}"] = ref.read_text(encoding="utf-8")
    for target in re.findall(r"`(references/[^`]+)`", files["SKILL.md"]):
        if target not in files:
            sys.exit(f"{lang}/SKILL.md merujuk berkas yang tidak ada: {target}")
    outdir.mkdir(exist_ok=True)
    out = outdir / f"{name}-prototype.skill"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for rel, text in files.items():
            z.writestr(f"{name}/{rel}", text)
    return out


if __name__ == "__main__":
    if len(sys.argv) != 2 or not (ROOT / sys.argv[1] / "SKILL.md").is_file():
        sys.exit(__doc__)
    print(build(sys.argv[1]))
