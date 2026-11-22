from abc import ABC, abstractmethod
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


class MetricStrategy(ABC):
    @abstractmethod
    def evaluate(self, expected, predicted) -> float:
        pass


class MAE(MetricStrategy):
    def evaluate(self, expected, predicted) -> float:
        return float(mean_absolute_error(expected, predicted))


class MSE(MetricStrategy):
    def evaluate(self, expected, predicted) -> float:
        return float(mean_squared_error(expected, predicted))


class R2(MetricStrategy):
    def evaluate(self, expected, predicted) -> float:
        return float(r2_score(expected, predicted))
