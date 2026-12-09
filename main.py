"""How to Make Madam Moiselle Perfume.

An original inspired-by recreation built only from the public
notes: citrus and orange blossom on top, Turkish rose, jasmine,
ylang-ylang and mimosa in the heart, and a patchouli, white musk,
vanilla, vetiver, tonka and opoponax base. Proportions are drops
of fragrance oils in perfumer's alcohol, followed by maceration
and a patch-test safety note, all inside the 280-character gate.
"""

import os
from pathlib import Path

RECIPE = (
    "Madam Moiselle inspired-by: 24ml perfumer's alcohol + drops "
    "bergamot12,mandarin10,orange8,orange blossom6,Turkish rose10,"
    "jasmine8,ylang-ylang5,mimosa4,patchouli8,white musk6,vanilla5,"
    "vetiver3,tonka3,opoponax2. Macerate dark 2-4 weeks, shake "
    "daily. Patch-test; avoid eyes/flame."
)

MAX_CHARS = 280

# Every public note must survive the squeeze into 280 characters.
REQUIRED_NOTES = (
    "bergamot", "mandarin", "orange", "orange blossom", "Turkish rose",
    "jasmine", "ylang-ylang", "mimosa", "patchouli", "white musk",
    "vanilla", "vetiver", "tonka", "opoponax",
)


def output_path() -> Path:
    base = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    return Path(base) / "entry.txt"


def main() -> None:
    if len(RECIPE) > MAX_CHARS:
        raise SystemExit(f"recipe is {len(RECIPE)} chars, gate is 1-{MAX_CHARS}")
    missing = [note for note in REQUIRED_NOTES if note not in RECIPE]
    if missing:
        raise SystemExit(f"recipe dropped notes: {', '.join(missing)}")
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
