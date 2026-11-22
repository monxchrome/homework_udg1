import pytest
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.neighbors import KNeighborsRegressor
from models import ModelFactory
from metrics import MAE, MSE, R2
from observers import HistoryObserver
from experiment import RegressionExperiment


def test_linear_factory():
    assert isinstance(ModelFactory.create("linear"), LinearRegression)


def test_tree_factory():
    assert isinstance(ModelFactory.create("tree"), DecisionTreeRegressor)


def test_knn_factory():
    assert isinstance(ModelFactory.create("knn"), KNeighborsRegressor)


def test_invalid_factory():
    with pytest.raises(ValueError):
        ModelFactory.create("invalid")


def test_mae():
    assert MAE().evaluate([1, 2], [2, 3]) == pytest.approx(1.0)


def test_mse():
    assert MSE().evaluate([1, 2], [2, 4]) == pytest.approx(2.5)


def test_r2():
    assert R2().evaluate([1, 2, 3], [1, 2, 3]) == pytest.approx(1.0)


def test_observer():
    observer = HistoryObserver()
    observer.update("started", {"model": "linear"})
    assert observer.events == [("started", {"model": "linear"})]


def test_experiment():
    observer = HistoryObserver()
    result = RegressionExperiment("linear", R2(), [observer]).run()
    assert isinstance(result["score"], float)
    assert [event for event, _ in observer.events] == [
        "training_started", "training_finished", "evaluation_finished"
    ]
