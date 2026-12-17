def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    return sorted(artifacts, key=lambda item: item["power"], reverse=True)


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    return list(filter(lambda mage: mage["power"] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda spell: f"* {spell} *", spells))


def mage_stats(mages: list[dict]) -> dict:
    if len(mages) == 0:
        return {"max_power": 0, "min_power": 0, "avg_power": 0.0}
    strongest = max(mages, key=lambda mage: mage["power"])
    weakest = min(mages, key=lambda mage: mage["power"])
    total = sum(map(lambda mage: mage["power"], mages))
    return {
        "max_power": strongest["power"],
        "min_power": weakest["power"],
        "avg_power": round(total / len(mages), 2),
    }


def main() -> None:
    artifacts = [
        {"name": "Crystal Orb", "power": 85, "type": "orb"},
        {"name": "Fire Staff", "power": 92, "type": "staff"},
        {"name": "Moon Ring", "power": 40, "type": "ring"},
    ]
    mages = [
        {"name": "Alex", "power": 70, "element": "fire"},
        {"name": "Jordan", "power": 45, "element": "water"},
        {"name": "Riley", "power": 88, "element": "earth"},
    ]
    print("Testing artifact sorter...")
    ordered = artifact_sorter(artifacts)
    print(f"{ordered[0]['name']} ({ordered[0]['power']} power) comes before "
          f"{ordered[1]['name']} ({ordered[1]['power']} power)")
    print("Testing power filter...")
    strong = power_filter(mages, 60)
    print(f"Mages with 60+ power: {[mage['name'] for mage in strong]}")
    print("Testing spell transformer...")
    print(" ".join(spell_transformer(["fireball", "heal", "shield"])))
    print("Testing mage stats...")
    print(mage_stats(mages))


if __name__ == "__main__":
    main()
