# py03 – Data Quest 🎮

Python collections: lists, tuples, sets, dictionaries, generators and comprehensions.

**Run:** `python3 ex0/ft_command_quest.py hello world 42` (some exercises take arguments)

---

### ex0 – `ft_command_quest.py`
**Learns:** `sys.argv` is a list of the command-line words; `sys.argv[0]` is the program name.
```python
args = sys.argv[1:]          # slice skips the program name
```
**Explain:** other ways to skip the name: start a counter at 1, or loop with an index from 1.

### ex1 – `ft_score_analytics.py`
**Learns:** building a list from input, skipping bad values.
```python
try:
    scores.append(int(arg))
except ValueError:
    print(f"Invalid parameter: '{arg}'")
...
print(f"Score range: {max(scores) - min(scores)}")
```

### ex2 – `ft_coordinate_system.py`
**Learns:** tuples (fixed values) and a retry loop for user input.
```python
return (values[0], values[1], values[2])     # a tuple can't be changed
x, y, z = first                               # unpacking
math.sqrt((b[0]-a[0])**2 + (b[1]-a[1])**2 + (b[2]-a[2])**2)
```
**Run:** `printf '1,2.5,3\n4,5,6\n' | python3 ex2/ft_coordinate_system.py`

### ex3 – `ft_achievement_tracker.py`
**Learns:** sets keep unique items and do maths on groups.
```python
all_found = all_found.union(achieved)          # everything anyone has
common = common.intersection(achieved)         # what everyone has
players[i].difference(others)                  # what only one has
```
**Explain:** an empty set prints as `set()` because `{}` already means an empty dict.

### ex4 – `ft_inventory_system.py`
**Learns:** dictionaries map a name to a value.
```python
inventory.update({name: int(quantity)})
percent = round(inventory[item] / total * 100, 1)
```
**Run:** `python3 ex4/ft_inventory_system.py sword:1 potion:5 shield:2 sword:2 hello`

### ex5 – `ft_data_stream.py`
**Learns:** generators produce values one at a time with `yield`, so they never hold everything in memory.
```python
def gen_event():
    while True:                                   # endless, but lazy
        yield (random.choice(PLAYERS), random.choice(ACTIONS))

def consume_event(events):
    while len(events) > 0:
        yield events.pop(random.randrange(len(events)))
```

### ex6 – `ft_data_alchemist.py`
**Learns:** comprehensions build a new list or dict in one line.
```python
all_caps = [name.capitalize() for name in players]
only_caps = [name for name in players if name == name.capitalize()]
high = {name: scores[name] for name in scores if scores[name] > average}
```
