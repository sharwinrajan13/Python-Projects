from ex1 import (HealCapability, HealingCreatureFactory, TransformCapability,
                 TransformCreatureFactory)


def test_healing() -> None:
    print("Testing Creature with healing capability")
    factory = HealingCreatureFactory()
    for label, creature in [("base", factory.create_base()),
                            ("evolved", factory.create_evolved())]:
        print(f" {label}:")
        print(creature.describe())
        print(creature.attack())
        if isinstance(creature, HealCapability):
            print(creature.heal())


def test_transform() -> None:
    print("Testing Creature with transform capability")
    factory = TransformCreatureFactory()
    for label, creature in [("base", factory.create_base()),
                            ("evolved", factory.create_evolved())]:
        print(f" {label}:")
        print(creature.describe())
        print(creature.attack())
        if isinstance(creature, TransformCapability):
            print(creature.transform())
            print(creature.attack())
            print(creature.revert())


def main() -> None:
    test_healing()
    test_transform()


if __name__ == "__main__":
    main()
