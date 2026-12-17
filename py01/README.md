# py01 – Code Cultivation 🌿

Object-oriented programming with a garden theme: classes, objects, methods, protecting data and inheritance.

**Run:** `python3 ex0/ft_garden_intro.py` (same for each exercise)

---

### ex0 – `ft_garden_intro.py`
**Learns:** program structure and the `if __name__ == "__main__":` guard.
```python
if __name__ == "__main__":
    print(f"Plant: {name}")
```
**Explain:** the block only runs when the file is executed directly, not when it is imported.

### ex1 – `ft_garden_data.py`
**Learns:** creating a class and several objects from it.
```python
class Plant:
    def __init__(self, name: str, height: float, age: int):
        self.name = name
rose = Plant("Rose", 25, 30)
```
**Explain:** `__init__` runs when the object is created; `self` is that object.

### ex2 – `ft_plant_growth.py`
**Learns:** methods that change an object's state over time.
```python
def grow(self) -> None:
    self.height += 0.8
```

### ex3 – `ft_plant_factory.py`
**Learns:** building many objects from a list and looping over them.
```python
plants = [Plant("Rose", 25.0, 30), Plant("Oak", 200.0, 365), ...]
for plant in plants:
    plant.show()
```

### ex4 – `ft_garden_security.py`
**Learns:** encapsulation: hide data behind setters that reject bad values.
```python
def set_height(self, height: float) -> bool:
    if height < 0:
        return False          # bad value refused
    self._height = height
```
**Explain:** the `_` prefix says "internal, don't touch directly"; the setter guards it.

### ex5 – `ft_plant_types.py`
**Learns:** inheritance: `Flower`, `Tree` and `Vegetable` reuse `Plant` and add their own behaviour.
```python
class Tree(Plant):
    def __init__(self, name, height, age, trunk_diameter):
        super().__init__(name, height, age)   # reuse parent setup
```
**Explain:** `super()` calls the parent's version; overriding `show()` adds extra lines.

### ex6 – `ft_garden_analytics.py`
**Learns:** deeper class hierarchies (`Seed` inherits from `Flower`) and tracking statistics per object.
```python
class Seed(Flower):
    def bloom(self) -> None:
        super().bloom()
        self.seeds = 42
```
