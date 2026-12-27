"""Black Opium inspired-by kitchen perfumery recipe entry.

978 chars / 978 bytes, cap 1000. Fragrance ingredients are listed by
descending grams with molecule/trade names and a 10.0g subtotal;
macerate 4 weeks and patch-test 48h are the hard parameters, and the
recipe closes on the double numbers 50g batch / 20% fragrance.
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "Black coffee-vanilla EDP, inspired-by, not a replica. Fragrance, "
    "descending: coffee absolute 3.2g; vanillin 2.4g; Hedione (methyl "
    "dihydrojasmonate) 1.2g; jasmine absolute 1.0g; patchoulol 0.8g; "
    "cedrol 0.6g; methyl anthranilate (orange blossom) 0.4g; ethyl "
    "2-methylbutyrate (pear) 0.2g; pink pepper CO2 0.2g. Fragrance "
    "subtotal 10.0g; perfumer's ethanol 40.0g. Warm ethanol to 30C, "
    "dissolve vanillin, stir in coffee, patchoulol and cedrol, then "
    "Hedione, jasmine, methyl anthranilate, pear ester and pink pepper "
    "last. Seal in amber glass, macerate 4 weeks dark at 18-22C, shake "
    "10s daily week 1, rest weeks 2-4; chill 24h, paper-filter, cure 7 "
    "days. Coffee stays bitter-dark, vanilla rounds it without cafe "
    "sweetness; jasmine/orange blossom lift, pear/pink pepper sparkle, "
    "patchouli/cedar dry the base. Patch-test one diluted spray on inner "
    "elbow, wait 48h; stop if red/itchy. Check each material's IFRA "
    "limit; keep from flame/eyes, do not ingest. Yield: 50g batch, 20% "
    "fragrance."
)

CAP = 1000


def check_entry() -> None:
    """Assert the recipe fits the cap and keeps its hard parameters."""
    assert len(ENTRY) == 978, len(ENTRY)
    assert len(ENTRY.encode("utf-8")) == 978
    assert len(ENTRY) <= CAP
    for required in ("subtotal 10.0g", "macerate 4 weeks", "wait 48h"):
        assert required in ENTRY, required
    grams = [3.2, 2.4, 1.2, 1.0, 0.8, 0.6, 0.4, 0.2, 0.2]
    assert grams == sorted(grams, reverse=True)
    assert round(sum(grams), 6) == 10.0
    assert round(10.0 / (10.0 + 40.0), 6) == 0.20


def write_entry() -> Path:
    """Write the recipe to entry.txt and entry under the output dir."""
    check_entry()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    for name in ("entry.txt", "entry"):
        path = output_dir / name
        path.write_text(ENTRY + "\n", encoding="utf-8")
        try:
            path.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
        except PermissionError:
            pass
    return output_dir


def main() -> None:
    output_dir = write_entry()
    print(ENTRY)
    print(f"wrote {output_dir / 'entry.txt'} ({len(ENTRY)} chars, cap {CAP})")


if __name__ == "__main__":
    main()
