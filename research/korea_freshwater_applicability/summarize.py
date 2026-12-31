"""Reproduce the Korean freshwater data-availability screening (Python 3)."""
import csv
from pathlib import Path

DIRECTORY = Path(__file__).resolve().parent
TROPHIC_GROUPS = ("algae", "cladoceran", "fish")
REFERENCE_GROUPS = TROPHIC_GROUPS + ("other_invertebrate",)


def read_records(filename):
    with (DIRECTORY / filename).open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source))


def screen(baseline, added):
    groups = {group for group in REFERENCE_GROUPS if baseline[group] == "1"}
    starting_trophic = len(groups.intersection(TROPHIC_GROUPS))
    species = int(baseline["acute_species_count"])
    added_species = {(record["group"], record["species"]) for record in added}
    # This targeted dataset adds one plant species per selected chemical.
    # Baseline includes animal studies only.
    assert all(group == "algae" and group not in groups for group, _ in added_species)
    groups.update(group for group, _ in added_species)
    broad_groups = len(groups) + int(baseline["amphibian"] == "1")
    return {
        "pfas": baseline["pfas"],
        "baseline_species": species,
        "supplemented_species_at_least": species + len(added_species),
        "baseline_trophic_groups": starting_trophic,
        "supplemented_trophic_groups": len(groups.intersection(TROPHIC_GROUPS)),
        "missing_trophic_groups": "|".join(group for group in TROPHIC_GROUPS if group not in groups),
        "missing_reference_groups": "|".join(group for group in REFERENCE_GROUPS if group not in groups),
        "illustrated_4groups_5species_screen": int(len(groups) == 4 and species + len(added_species) >= 5),
        "broad_4groups_5species_sensitivity": (
            int(broad_groups >= 4 and species + len(added_species) >= 5)
            if baseline["amphibian"] else ""
        ),
        "empirical_us_mdr": baseline["empirical_us_mdr"],
        "combined_us_mdr": baseline["combined_us_mdr"],
        "top4_predicted": baseline["top4_predicted"],
    }


def main():
    baseline = read_records("epa_baseline.csv")
    evidence = read_records("supplemental_evidence.csv")
    results = []
    for substance in baseline:
        added = [
            record for record in evidence
            if record["pfas"] == substance["pfas"] and record["decision"] == "counted"
        ]
        results.append(screen(substance, added))
    assert len(results) == 7
    assert sum(row["supplemented_trophic_groups"] == 3 for row in results) == 5
    assert sum(row["illustrated_4groups_5species_screen"] for row in results) == 2
    assert sum(int(row["top4_predicted"]) for row in results if row["top4_predicted"]) == 18
    with (DIRECTORY / "results.csv").open("w", encoding="utf-8", newline="") as target:
        writer = csv.DictWriter(target, fieldnames=results[0])
        writer.writeheader()
        writer.writerows(results)


if __name__ == "__main__":
    main()
