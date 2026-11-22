from experiment import RegressionExperiment
from metrics import MAE, MSE, R2
from observers import ConsoleObserver, HistoryObserver


def main():
    history = HistoryObserver()
    metrics = {"linear": R2(), "tree": MAE(), "knn": MSE()}
    for model_type, metric in metrics.items():
        experiment = RegressionExperiment(model_type, metric, [ConsoleObserver(), history])
        print(experiment.run())
    print(f"Total events: {len(history.events)}")


if __name__ == "__main__":
    main()
