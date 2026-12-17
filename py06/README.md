# py06 – The Codex ⚗️

How Python imports work: modules, packages, `__init__.py`, absolute vs relative imports, and circular imports.

**Run every script from inside `py06/`**, e.g. `python3 ft_alembic_0.py`.

```
py06/
├── elements.py            fire, water
├── alchemy/
│   ├── __init__.py        what `import alchemy` exposes
│   ├── elements.py        earth, air
│   ├── potions.py
│   ├── transmutation/recipes.py
│   └── grimoire/          light (safe) and dark (circular) spellbooks
└── ft_*.py                test scripts
```

---

### Part I – Alembic (`ft_alembic_0` to `5`)
**Learns:** the two import styles and what a package exposes.
```python
import elements                       # use as elements.create_fire()
from elements import create_water     # use as create_water()
```
`alchemy/__init__.py` exposes only `create_air`, so `alchemy.create_earth()` fails in `ft_alembic_4.py` on purpose (`AttributeError`, plus a mypy error).
```python
from .elements import create_air
__all__ = ["create_air", ...]
```

### Part II – Distillation (`ft_distillation_0`, `1`)
**Learns:** a module importing from several places, and aliases.
```python
from .potions import healing_potion as heal   # alchemy.heal()
```

### Part III – Transmutation (`ft_transmutation_0` to `2`)
**Learns:** absolute vs relative imports, both in `recipes.py`.
```python
from alchemy.elements import create_air   # absolute: full path from the top
from ..potions import strength_potion      # relative: ".." = one package up
```
**Explain:** absolute paths are clearer to read; relative paths keep working if the package is renamed.

### Part IV – Kaboom (`ft_kaboom_0`, `1`)
**Learns:** two modules importing each other while loading causes a circular import error.
```python
# dark_validator.py (explodes)
from .dark_spellbook import dark_spell_allowed_ingredients   # at the top

# light_validator.py (safe): import inside the function instead
def validate_ingredients(ingredients):
    from .light_spellbook import light_spell_allowed_ingredients
```
**Explain:** other fixes are moving the shared data into a third module, or passing it as a parameter.
