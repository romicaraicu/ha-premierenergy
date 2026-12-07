#!/usr/bin/env python3
"""Generează dashboard-ul Premier Energy pentru un POD anume.

Utilizare:
    python3 tools/genereaza_dashboard.py RO005E123456789
    -> creează în dashboard/ (gata de lipit):
         premierenergy_RO005E123456789.yaml        dashboard-ul complet
         card_grafic_consum_RO005E123456789.yaml   grafic consum (ApexCharts)
         card_grafic_index_RO005E123456789.yaml    grafice index (ApexCharts)

Mai multe locuri de consum? Rulează scriptul o dată pentru fiecare POD.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLACEHOLDER = "ro005e000000000"


def slug(pod: str) -> str:
    """Aceeași transformare ca homeassistant.util.slugify pentru coduri POD."""
    return re.sub(r"[^a-z0-9]+", "_", pod.strip().lower()).strip("_")


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 1
    pod = sys.argv[1].strip()
    templates = ["premierenergy_dashboard.yaml"] + sorted(
        p.name for p in (ROOT / "dashboard").glob("card_*_apexcharts.yaml")
    )
    for name in templates:
        src = ROOT / "dashboard" / name
        out = ROOT / "dashboard" / name.replace("_dashboard.yaml", f"_{pod}.yaml").replace(
            "_apexcharts.yaml", f"_{pod}.yaml"
        )
        out.write_text(src.read_text(encoding="utf-8").replace(PLACEHOLDER, slug(pod)), encoding="utf-8")
        print(f"✓ {out.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
