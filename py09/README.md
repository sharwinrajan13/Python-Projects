# py09 – Cosmic Data 🚀

Data validation with **Pydantic v2**: describe what valid data looks like, and Pydantic checks and converts it.

**Setup:**
```bash
python3 -m venv venv && source venv/bin/activate
pip install "pydantic>=2"
python3 ex0/space_station.py
```

---

### ex0 – `space_station.py`
**Learns:** `BaseModel` and `Field` limits.
```python
class SpaceStation(BaseModel):
    crew_size: int = Field(ge=1, le=20)          # 1 to 20
    power_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime
    notes: Optional[str] = Field(default=None, max_length=200)
```
**Explain:** `"2024-05-01T10:30:00"` is a string, but Pydantic converts it into a `datetime`. `crew_size=25` raises `ValidationError`.

### ex1 – `alien_contact.py`
**Learns:** rules that compare several fields, with `@model_validator(mode="after")`.
```python
@model_validator(mode="after")
def check_rules(self) -> "AlienContact":
    if self.contact_type == ContactType.TELEPATHIC and self.witness_count < 3:
        raise ValueError("Telepathic contact requires at least 3 witnesses")
    return self                                   # must return self
```
**Explain:** `mode="after"` runs once every field has passed its own checks.

### ex2 – `space_crew.py`
**Learns:** nested models: a mission holds a list of `CrewMember` models.
```python
crew: list[CrewMember] = Field(min_length=1, max_length=12)
...
leaders = [m for m in self.crew if m.rank in (Rank.COMMANDER, Rank.CAPTAIN)]
if len(leaders) == 0:
    raise ValueError("Mission must have at least one Commander or Captain")
```
**Explain:** each crew dict is validated as a `CrewMember` first. If one member is invalid, the whole mission fails.

Data is passed through `Model.model_validate({...})` so that mypy accepts strings for dates and enums.
