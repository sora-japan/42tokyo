from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):
    def __init__(self, name: str) -> None:
        self._storage: list[tuple[int, str]] = []
        self._count: int = 0
        self.name = name

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        if not self._storage:
            raise IndexError("No data left on processor")
        return self._storage.pop(0)

    def remaining(self) -> int:
        return len(self._storage)

    def total(self) -> int:
        return self._count

    def _store(self, items: list[str]) -> None:
        for item in items:
            self._storage.append((self._count, item))
            self._count += 1


class NumericProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__("Numeric Processor")

    def _is_number(self, value: Any) -> bool:
        return isinstance(value, (int, float)) and not isinstance(value, bool)

    def validate(self, data: Any) -> bool:
        if isinstance(data, list):
            for item in data:
                if not self._is_number(item):
                    return False
            return True
        return self._is_number(data)

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")
        values = data if isinstance(data, list) else [data]
        items = [str(item) for item in values]
        self._store(items)


class TextProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__("Text Processor")

    def validate(self, data: Any) -> bool:
        if isinstance(data, list):
            for item in data:
                if not isinstance(item, str):
                    return False
            return True
        return isinstance(data, str)

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError("Improper string data")
        items = data if isinstance(data, list) else [data]
        self._store(items)


class LogProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__("Log Processor")

    def _is_log(self, value: Any) -> bool:
        if not isinstance(value, dict):
            return False
        for key, val in value.items():
            if not isinstance(key, str) or not isinstance(val, str):
                return False
        return True

    def validate(self, data: Any) -> bool:
        if isinstance(data, list):
            for item in data:
                if not self._is_log(item):
                    return False
            return True
        return self._is_log(data)

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if not self.validate(data):
            raise ValueError("Improper log data")
        values = data if isinstance(data, list) else [data]
        items = [": ".join(item.values()) for item in values]
        self._store(items)


class DataStream:
    def __init__(self) -> None:
        self._processors: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        self._processors.append(proc)

    def process_stream(self, stream: list[Any]) -> None:
        for item in stream:
            for proc in self._processors:
                if proc.validate(item):
                    proc.ingest(item)
                    break
            else:
                print(
                    "DataStream error - "
                    f"Can't process element in stream: {item}"
                )

    def print_processors_stats(self) -> None:
        print("== DataStream statistics ==")
        if not self._processors:
            print("No processor found, no data")
            return
        for proc in self._processors:
            print(
                f"{proc.name}: total {proc.total()} items processed, "
                f"remaining {proc.remaining()} on processor"
            )


def main() -> None:
    print("=== Code Nexus - Data Stream ===")
    print()
    print("Initialize Data Stream...")

    stream = DataStream()
    stream.print_processors_stats()
    numeric = NumericProcessor()

    print()
    print("Registering Numeric Processor")
    print()
    stream.register_processor(numeric)
    data = [
        "Hello world",
        [3.14, -1, 2.71],
        [
            {
                "log_level": "WARNING",
                "log_message": "Telnet access! Use ssh instead",
            },
            {"log_level": "INFO", "log_message": "User wil is connected"},
        ],
        42,
        ["Hi", "five"],
    ]
    print(f"Send first batch of data on stream: {data}")
    stream.process_stream(data)
    stream.print_processors_stats()

    print()
    print("Registering other data processors")
    print("Send the same batch again")
    text = TextProcessor()
    log = LogProcessor()
    stream.register_processor(text)
    stream.register_processor(log)
    stream.process_stream(data)
    stream.print_processors_stats()

    print()
    nb_numeric, nb_text, nb_log = 3, 2, 1
    print(
        "Consume some elements from the data processors: "
        f"Numeric {nb_numeric}, Text {nb_text}, Log {nb_log}"
    )
    for _ in range(nb_numeric):
        numeric.output()
    for _ in range(nb_text):
        text.output()
    for _ in range(nb_log):
        log.output()
    stream.print_processors_stats()


if __name__ == "__main__":
    main()
