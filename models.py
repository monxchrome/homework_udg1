from enum import Enum
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.neighbors import KNeighborsRegressor


class ModelType(str, Enum):
    LINEAR = "linear"
    TREE = "tree"
    KNN = "knn"


class ModelFactory:
    @staticmethod
    def create(model_type: str):
        models = {
            ModelType.LINEAR: LinearRegression,
            ModelType.TREE: lambda: DecisionTreeRegressor(random_state=42),
            ModelType.KNN: lambda: KNeighborsRegressor(n_neighbors=3),
        }
        try:
            return models[ModelType(model_type)]()
        except ValueError as exc:
            raise ValueError(f"Unknown model type: {model_type}") from exc
