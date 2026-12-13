"""Validate App Store metadata limits and write the fastlane deliver layout.

    python3 aso/scripts/build.py          # validate + write files
    python3 aso/scripts/build.py --check  # validate only
"""
import re
import sys
from pathlib import Path

from metadata import META

LIMITS = {"name": 30, "subtitle": 30, "keywords": 100, "promo": 170, "description": 4000}
FILES = {"name": "name.txt", "subtitle": "subtitle.txt", "keywords": "keywords.txt",
         "promo": "promotional_text.txt", "description": "description.txt"}
OUT = Path(__file__).resolve().parent.parent / "app-store" / "metadata"


def tokens(text):
    return {t for t in re.split(r"[\s,:;&!?・·、，：()\-]+", text.lower()) if t}


def main():
    errors = []
    for loc, m in META.items():
        desc_file = OUT / loc / "description.txt"
        if desc_file.exists():
            m.setdefault("description", desc_file.read_text(encoding="utf-8").strip())
        for field, limit in LIMITS.items():
            value = m.get(field)
            if value is None:
                if field != "description":
                    errors.append(f"{loc}: missing {field}")
                continue
            if len(value) > limit:
                errors.append(f"{loc}: {field} is {len(value)}/{limit}")
        kw = m["keywords"].split(",")
        if any(k != k.strip() or not k for k in kw):
            errors.append(f"{loc}: keywords have spaces around commas or empty entries")
        visible = tokens(m["name"]) | tokens(m["subtitle"])
        dupes = sorted({k for k in kw if k.lower() in visible})
        if dupes:
            errors.append(f"{loc}: keywords repeat name/subtitle words: {dupes}")
        if len(kw) != len(set(kw)):
            errors.append(f"{loc}: duplicate keywords")
        print(f"{loc:8} name {len(m['name']):>2}/30  sub {len(m['subtitle']):>2}/30  "
              f"kw {len(m['keywords']):>3}/100  promo {len(m['promo']):>3}/170  "
              f"desc {len(m.get('description', '')):>4}/4000")
    if errors:
        print("\n".join(["", "ERRORS:"] + errors))
        sys.exit(1)
    if "--check" in sys.argv:
        return
    for loc, m in META.items():
        d = OUT / loc
        d.mkdir(parents=True, exist_ok=True)
        for field, fname in FILES.items():
            if field in m and field != "description":
                (d / fname).write_text(m[field] + "\n", encoding="utf-8")
    print(f"\nWrote {len(META)} locales to {OUT}")


if __name__ == "__main__":
    main()
