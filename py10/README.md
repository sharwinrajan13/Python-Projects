# py10 – FuncMage 🧙

Functional programming: lambdas, functions that take or return functions, closures, `functools` and decorators.

**Run:** `python3 ex0/lambda_spells.py` (same for each exercise)

---

### ex0 – `lambda_spells.py`
**Learns:** `lambda` makes a small function on the spot.
```python
sorted(artifacts, key=lambda item: item["power"], reverse=True)
list(filter(lambda mage: mage["power"] >= min_power, mages))
list(map(lambda spell: f"* {spell} *", spells))
```
**Explain:** use a lambda for one short expression; use `def` when it needs a name or several lines.

### ex1 – `higher_magic.py`
**Learns:** functions are values: they can be passed in and returned.
```python
def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    def amplified(target: str, power: int) -> str:
        return base_spell(target, power * multiplier)
    return amplified

mega_fireball = power_amplifier(fireball, 3)
```
**Explain:** `Callable` comes from `collections.abc`. `callable(x)` checks if `x` can be called.

### ex2 – `scope_mysteries.py`
**Learns:** a closure remembers variables from where it was created.
```python
def mage_counter() -> Callable:
    count = 0
    def counter() -> int:
        nonlocal count        # change the outer variable, not a new one
        count += 1
        return count
    return counter
```
**Explain:** each `mage_counter()` call makes a separate `count`. `global` is banned because it shares one value across the whole program.

### ex3 – `functools_artifacts.py`
**Learns:** ready-made tools from `functools`.
```python
functools.reduce(operator.add, spells)               # combine a list into one value
functools.partial(base_enchantment, 50, "fire")      # pre-fill arguments
@functools.lru_cache(maxsize=None)                   # remember past results
@functools.singledispatch                            # choose code by argument type
```
**Explain:** `cache_info()` shows the cache hits, proving Fibonacci doesn't recompute the same values.

### ex4 – `decorator_mastery.py`
**Learns:** decorators wrap a function to add behaviour around it.
```python
def spell_timer(func: Callable) -> Callable:
    @functools.wraps(func)              # keep the original name
    def wrapper(*args, **kwargs):
        print(f"Casting {func.__name__}...")
        start = time.perf_counter()
        result = func(*args, **kwargs)
        print(f"Spell completed in {time.perf_counter() - start:.3f} seconds")
        return result
    return wrapper
```
`power_validator(min_power)` is a decorator factory (a function that returns a decorator), and `retry_spell` retries on errors.
**Explain:** `@staticmethod` (`validate_mage_name`) doesn't need `self`, so it can be called on the class itself.
