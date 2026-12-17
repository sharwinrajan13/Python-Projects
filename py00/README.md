# py00 – Growing Code 🌱

First steps in Python: printing, reading input, `if`, loops, recursion and type hints. `main.py` is the subject's helper that imports and tests each exercise.

**Run:** copy an exercise next to `main.py`, then `python3 main.py`.

---

### ex0 – `ft_hello_garden.py`
**Learns:** defining a function and printing.
```python
def ft_hello_garden():
    print("Hello, Garden Community!")
```
**Explain:** `def` creates the function; nothing happens until something calls it.

### ex1 – `ft_garden_name.py`
**Learns:** reading text with `input()` and putting it in an f-string.
```python
name = input("Enter garden name: ")
print(f"Garden: {name}")
```

### ex2 – `ft_plot_area.py`
**Learns:** `input()` always returns a string, so convert it with `int()` before doing maths.
```python
length = int(input("Enter length: "))
area = length * width
```

### ex3 – `ft_harvest_total.py`
**Learns:** storing several inputs and adding them.
```python
total = day1 + day2 + day3
```

### ex4 – `ft_plant_age.py`
**Learns:** `if` / `else` decisions.
```python
if age > 60:
    print("Plant is ready to harvest!")
else:
    print("Plant needs more time to grow.")
```

### ex5 – `ft_water_reminder.py`
**Learns:** the same pattern with a different rule (`days > 2`).

### ex6 – `ft_count_harvest_iterative.py` / `ft_count_harvest_recursive.py`
**Learns:** two ways to repeat: a loop, and a function that calls itself.
```python
for i in range(1, num + 1):      # iterative
    print(f"Day {i}")

def recursive(i, n):              # recursive
    if i > n:                     # base case stops the recursion
        print("Harvest time!")
        return
    print(f"Day {i}")
    recursive(i + 1, n)
```
**Explain:** without the base case, the recursion would never stop.

### ex7 – `ft_seed_inventory.py`
**Learns:** type hints on parameters, and choosing output by `unit`.
```python
def ft_seed_inventory(seed_type: str, quantity: int, unit: str):
    seed = seed_type.capitalize()
    if unit == "packets": ...
```
**Explain:** type hints don't change how the code runs; they document it and let `mypy` catch mistakes.
