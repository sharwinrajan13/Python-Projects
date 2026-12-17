import abc
import typing


class DataProcessor(abc.ABC):
    def __init__(self, name: str) -> None:
        self.name = name
        self._items: list[tuple[int, str]] = []
        self.total = 0

    @abc.abstractmethod
    def validate(self, data: typing.Any) -> bool:
        pass

    @abc.abstractmethod
    def ingest(self, data: typing.Any) -> None:
        pass

    def _store(self, value: str) -> None:
        self._items.append((self.total, value))
        self.total += 1

    def remaining(self) -> int:
        return len(self._items)

    def output(self) -> tuple[int, str]:
        if len(self._items) == 0:
            raise IndexError("No data left on processor")
        return self._items.pop(0)


class NumericProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__("Numeric Processor")

    @staticmethod
    def _is_number(value: typing.Any) -> bool:
        return isinstance(value, (int, float)) and not isinstance(value, bool)

    def validate(self, data: typing.Any) -> bool:
        if isinstance(data, list):
            return all(self._is_number(item) for item in data)
        return self._is_number(data)

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")
        values = data if isinstance(data, list) else [data]
        for value in values:
            self._store(str(value))


class TextProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__("Text Processor")

    def validate(self, data: typing.Any) -> bool:
        if isinstance(data, list):
            return all(isinstance(item, str) for item in data)
        return isinstance(data, str)

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError("Improper text data")
        values = data if isinstance(data, list) else [data]
        for value in values:
            self._store(value)


class LogProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__("Log Processor")

    @staticmethod
    def _is_log(entry: typing.Any) -> bool:
        return (isinstance(entry, dict)
                and all(isinstance(key, str) and isinstance(value, str)
                        for key, value in entry.items()))

    def validate(self, data: typing.Any) -> bool:
        if isinstance(data, list):
            return all(self._is_log(item) for item in data)
        return self._is_log(data)

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if not self.validate(data):
            raise ValueError("Improper log data")
        entries = data if isinstance(data, list) else [data]
        for entry in entries:
            level = entry.get("log_level", "UNKNOWN")
            message = entry.get("log_message", "")
            self._store(f"{level}: {message}")


class ExportPlugin(typing.Protocol):
    def process_output(self, data: list[tuple[int, str]]) -> None:
        ...


class CSVExportPlugin:
    def process_output(self, data: list[tuple[int, str]]) -> None:
        print("CSV Output:")
        print(",".join(value for _, value in data))


class JSONExportPlugin:
    def process_output(self, data: list[tuple[int, str]]) -> None:
        parts = []
        for rank, value in data:
            text = value.replace("\\", "\\\\").replace('"', '\\"')
            parts.append(f'"item_{rank}": "{text}"')
        print("JSON Output:")
        print("{" + ", ".join(parts) + "}")


class DataStream:
    def __init__(self) -> None:
        self.processors: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        self.processors.append(proc)

    def process_stream(self, stream: list[typing.Any]) -> None:
        for element in stream:
            for proc in self.processors:
                if proc.validate(element):
                    proc.ingest(element)
                    break
            else:
                print("DataStream error - Can't process element in stream: "
                      f"{element}")

    def print_processors_stats(self) -> None:
        print("== DataStream statistics ==")
        if len(self.processors) == 0:
            print("No processor found, no data")
        for proc in self.processors:
            print(f"{proc.name}: total {proc.total} items processed, "
                  f"remaining {proc.remaining()} on processor")

    def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
        for proc in self.processors:
            data: list[tuple[int, str]] = []
            while len(data) < nb and proc.remaining() > 0:
                data.append(proc.output())
            plugin.process_output(data)


FIRST_BATCH: list[typing.Any] = [
    "Hello world",
    [3.14, -1, 2.71],
    [{"log_level": "WARNING", "log_message": "Telnet access! Use ssh instead"},
     {"log_level": "INFO", "log_message": "User wil is connected"}],
    42,
    ["Hi", "five"],
]

SECOND_BATCH: list[typing.Any] = [
    21,
    ["I love AI", "LLMs are wonderful", "Stay healthy"],
    [{"log_level": "ERROR", "log_message": "500 server crash"},
     {"log_level": "NOTICE",
      "log_message": "Certificate expires in 10 days"}],
    [32, 42, 64, 84, 128, 168],
    "World hello",
]


def main() -> None:
    print("=== Code Nexus - Data Pipeline ===")
    print("Initialize Data Stream...")
    stream = DataStream()
    stream.print_processors_stats()
    print("Registering Processors")
    stream.register_processor(NumericProcessor())
    stream.register_processor(TextProcessor())
    stream.register_processor(LogProcessor())
    print(f"Send first batch of data on stream: {FIRST_BATCH}")
    stream.process_stream(FIRST_BATCH)
    stream.print_processors_stats()
    print("Send 3 processed data from each processor to a CSV plugin:")
    stream.output_pipeline(3, CSVExportPlugin())
    stream.print_processors_stats()
    print(f"Send another batch of data: {SECOND_BATCH}")
    stream.process_stream(SECOND_BATCH)
    stream.print_processors_stats()
    print("Send 5 processed data from each processor to a JSON plugin:")
    stream.output_pipeline(5, JSONExportPlugin())
    stream.print_processors_stats()


if __name__ == "__main__":
    main()
