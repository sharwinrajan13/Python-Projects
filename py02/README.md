# py02 – Garden Guardian 🛡️

Exception handling: programs that meet bad data and keep running instead of crashing.

**Run:** `python3 ex0/ft_first_exception.py` (same for each exercise)

---

### ex0 – `ft_first_exception.py`
**Learns:** catching an error with `try` / `except`.
```python
try:
    temp = input_temperature(data)      # int("abc") fails here
except ValueError as error:
    print(f"Caught input_temperature error: {error}")
```
**Explain:** without `try`, `int("abc")` would stop the whole program.

### ex1 – `ft_raise_exception.py`
**Learns:** raising your own error when a value is valid Python but wrong for the problem.
```python
if temp > 40:
    raise ValueError(f"{temp}°C is too hot for plants (max 40°C)")
```
**Explain:** 0 and 40 are accepted because the checks use `>` and `<`, not `>=` and `<=`.

### ex2 – `ft_different_errors.py`
**Learns:** different problems raise different error types, and one `except` can catch several.
```python
except ValueError as error: ...          # one type at a time
except (ValueError, ZeroDivisionError,
        FileNotFoundError, TypeError) as error:   # several at once
```
**Explain:** `"plants: " + 5` is a `TypeError`. mypy reports it on purpose, because the subject wants that error to happen.

### ex3 – `ft_custom_errors.py`
**Learns:** making your own error classes with inheritance.
```python
class GardenError(Exception): ...
class PlantError(GardenError): ...
class WaterError(GardenError): ...
```
**Explain:** `except GardenError` catches both children, because a `PlantError` *is a* `GardenError`.

### ex4 – `ft_finally_block.py`
**Learns:** `finally` always runs, even after `return`.
```python
try:
    for plant in plants:
        water_plant(plant)
except PlantError as error:
    print(f"Caught PlantError: {error}")
    return
finally:
    print("Closing watering system")   # still printed after return
```
**Explain:** the error classes are repeated here so this file runs on its own.
