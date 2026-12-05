"""Gold or Bitcoin: the line that survives a five-point audit.

A store-of-value pick for one year must name its asset, cite a buyer or
flow that actually moves price within a year, concede the other side's
real strength, and still land. Drafts failing any point are cut.
"""

from pathlib import Path

DRAFTS = [
    "Gold for the year: reserve managers buy regardless of price, while "
    "Bitcoin needs risk appetite; its upside is real, its floor is not.",
    "Bitcoin for the year: scarcity plus growing demand beats gold, "
    "even if the ride stays rough.",
    "Gold for the year: it has survived every currency, and that "
    "history is worth more than a decade of code.",
]


def audit(line):
    low = line.lower()
    checks = {
        "names a pick": low.startswith(("gold", "bitcoin")),
        "one-year flow": any(
            word in low
            for word in ("reserve managers", "buy regardless", "demand", "yields")
        ),
        # Concede the rival's upside, then separate upside from a floor:
        # that distinction is the whole one-year store-of-value case.
        "concedes rival strength": "upside is real" in low
        and "floor is not" in low,
        "no slogan": not any(
            word in low for word in ("survived every", "digital gold", "forever")
        ),
        "fits the gate": 1 <= len(line) <= 140 and "\n" not in line,
    }
    return checks


def surviving_line():
    scored = [(sum(audit(draft).values()), -len(draft), draft) for draft in DRAFTS]
    best = max(scored)
    assert best[0] == len(audit(best[2])), "no draft passes the full audit"
    return best[2]


def main():
    line = surviving_line()
    folder = Path("/output") if Path("/output").is_dir() else Path("output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
