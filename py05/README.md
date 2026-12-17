# py05 – Code Nexus 🔀

Abstract classes, polymorphism and plugins: one interface, many behaviours.

**Run:** `python3 ex0/data_processor.py` (same for each exercise)

---

### ex0 – `data_processor.py`
**Learns:** an abstract base class sets the rules every processor must follow.
```python
class DataProcessor(abc.ABC):
    @abc.abstractmethod
    def validate(self, data: Any) -> bool: ...
    @abc.abstractmethod
    def ingest(self, data: Any) -> None: ...
    def output(self) -> tuple[int, str]:
        return self._items.pop(0)          # oldest item first
```
`NumericProcessor`, `TextProcessor` and `LogProcessor` each override `validate` and `ingest` for their own data type.
**Explain:** `ingest("foo")` on the numeric processor raises `ValueError`, and mypy warns about it on purpose.

### ex1 – `data_stream.py`
**Learns:** polymorphism: `DataStream` sends each item to whichever processor accepts it, without knowing which class it is.
```python
for proc in self.processors:
    if proc.validate(element):
        proc.ingest(element)
        break
else:
    print("DataStream error - Can't process element in stream: ...")
```
**Explain:** the `for ... else` runs the `else` only when no processor matched.

### ex2 – `data_pipeline.py`
**Learns:** duck typing with `Protocol`: any class with `process_output` works as a plugin, without inheriting anything.
```python
class ExportPlugin(typing.Protocol):
    def process_output(self, data: list[tuple[int, str]]) -> None: ...

class CSVExportPlugin:               # no inheritance needed
    def process_output(self, data): print(",".join(v for _, v in data))
```
`JSONExportPlugin` builds the JSON text by hand, as the subject asks.
