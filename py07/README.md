# py07 – DataDeck 🃏

Design patterns with creature cards: abstract factory, capabilities (mixins) and strategy.

**Run from inside `py07/`:** `python3 battle.py`, `python3 capacitor.py`, `python3 tournament.py`

---

### ex0 – Abstract factory (`battle.py`)
**Learns:** a factory creates related objects, so the caller never names concrete classes.
```python
class CreatureFactory(abc.ABC):
    @abc.abstractmethod
    def create_base(self) -> Creature: ...
    @abc.abstractmethod
    def create_evolved(self) -> Creature: ...

class FlameFactory(CreatureFactory):
    def create_base(self) -> Creature: return Flameling()
```
`ex0/__init__.py` exports only the factories (and the abstract `Creature`), never `Flameling` etc.

### ex1 – Capabilities (`capacitor.py`)
**Learns:** a creature can inherit from two parents: `Creature` and a capability class.
```python
class Shiftling(Creature, TransformCapability):
    def attack(self) -> str:
        if self.transformed:                # state changes the attack
            return f"{self.name} performs a boosted strike!"
        return f"{self.name} attacks normally."
```
**Explain:** capabilities don't inherit from `Creature`, so they could be reused for other things later.

### ex2 – Strategy (`tournament.py`)
**Learns:** the battle code calls `strategy.act(creature)` and doesn't care which kind of creature it is.
```python
class AggressiveStrategy(BattleStrategy):
    def is_valid(self, creature) -> bool:
        return isinstance(creature, TransformCapability)
    def act(self, creature) -> None:
        self.check(creature)                # raises StrategyError if invalid
        print(creature.transform()); print(creature.attack()); print(creature.revert())
```
**Explain:** tournament 1 pairs a fire creature with the aggressive strategy, so `StrategyError` aborts it.
