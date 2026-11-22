from abc import ABC, abstractmethod
from functools import wraps
from time import perf_counter
from sklearn.model_selection import train_test_split
from models import ModelFactory


def timed(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        start = perf_counter()
        try:
            return function(*args, **kwargs)
        finally:
            print(f"Elapsed: {perf_counter() - start:.6f}s")
    return wrapper


class ExperimentTemplate(ABC):
    def __init__(self, observers=None):
        self.observers = list(observers or [])

    def notify(self, event, **data):
        for observer in self.observers:
            observer.update(event, data)

    @abstractmethod
    def load_data(self):
        pass

    @abstractmethod
    def create_model(self):
        pass

    @abstractmethod
    def metric(self):
        pass

    @timed
    def run(self):
        features, targets = self.load_data()
        x_train, x_test, y_train, y_test = train_test_split(
            features, targets, test_size=0.25, random_state=42
        )
        model = self.create_model()
        self.notify("training_started", model=type(model).__name__)
        model.fit(x_train, y_train)
        self.notify("training_finished", model=type(model).__name__)
        predictions = model.predict(x_test)
        score = self.metric().evaluate(y_test, predictions)
        result = {"model": type(model).__name__, "score": score}
        self.notify("evaluation_finished", **result)
        return result


class RegressionExperiment(ExperimentTemplate):
    def __init__(self, model_type, metric_strategy, observers=None):
        super().__init__(observers)
        self.model_type = model_type
        self.metric_strategy = metric_strategy

    def load_data(self):
        from sklearn.datasets import load_diabetes
        dataset = load_diabetes()
        return dataset.data, dataset.target

    def create_model(self):
        return ModelFactory.create(self.model_type)

    def metric(self):
        return self.metric_strategy
