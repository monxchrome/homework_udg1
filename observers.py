from abc import ABC, abstractmethod


class Observer(ABC):
    @abstractmethod
    def update(self, event: str, data: dict) -> None:
        pass


class ConsoleObserver(Observer):
    def update(self, event: str, data: dict) -> None:
        print(f"{event}: {data}")


class HistoryObserver(Observer):
    def __init__(self):
        self.events = []

    def update(self, event: str, data: dict) -> None:
        self.events.append((event, data.copy()))
