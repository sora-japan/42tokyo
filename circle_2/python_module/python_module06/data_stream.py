from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):
    def __init__(self) -> None:
        self._storage: list[tuple[int, str]] = []
        self._count: int = 0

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

    def _store(self, items: list[str]) -> None:
        for item in items:
            self._storage.append((self._count, item))
            self._count += 1


class NumericProcessor(DataProcessor):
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
                    f"DataStream error - Can't process element in stream: {item}"
                )

    def print_processors_stats(self) -> None:
        pass
        # プロセッサごとの累計と残りを表示する


def main() -> None:
    stream = DataStream()
    numeric = NumericProcessor()
    stream.register_processor(numeric)
    stream.process_stream(["Hello world", [3.14, -1, 2.71], 42])
    print(numeric.remaining())


if __name__ == "__main__":
    main()
