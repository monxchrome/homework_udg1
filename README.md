# Mini Project 2: ML Experiment Framework

A Python framework demonstrating five design patterns in machine learning experiments: Factory, Strategy, Observer, Template Method, and Decorator.

## Requirements

- Python 3.10+
- scikit-learn
- pytest

## Installation

```bash
python -m pip install -r requirements.txt
```

## Run

```bash
python main.py
```

The demonstration trains three regression models on the scikit-learn diabetes dataset and evaluates them using different metric strategies. The observer records training and evaluation events. The timing decorator reports total execution time.

## Tests

```bash
python -m pytest -v
```

Nine tests cover model creation, invalid input, metrics, observer events, and the full experiment pipeline.

## Design Patterns

- **Factory:** `ModelFactory` creates linear regression, decision tree, and KNN models.
- **Strategy:** `MetricStrategy` supports interchangeable MAE, MSE, and R² metrics.
- **Observer:** `ConsoleObserver` and `HistoryObserver` react to experiment events.
- **Template Method:** `ExperimentTemplate.run` defines the workflow while subclasses provide the dataset, model, and metric.
- **Decorator:** `timed` measures execution duration.

## Class Diagram

```mermaid
classDiagram
    class ModelFactory {
        +create(model_type)
    }
    class MetricStrategy {
        <<abstract>>
        +evaluate(expected, predicted)
    }
    MetricStrategy <|-- MAE
    MetricStrategy <|-- MSE
    MetricStrategy <|-- R2
    class Observer {
        <<abstract>>
        +update(event, data)
    }
    Observer <|-- ConsoleObserver
    Observer <|-- HistoryObserver
    class ExperimentTemplate {
        <<abstract>>
        +run()
        +load_data()
        +create_model()
        +metric()
        +notify(event, data)
    }
    ExperimentTemplate <|-- RegressionExperiment
    RegressionExperiment --> ModelFactory
    RegressionExperiment --> MetricStrategy
    ExperimentTemplate o-- Observer
```

## AI Tool Usage

ChatGPT was used to assist with initial code generation, documentation, and test design. The implementation is intended to be reviewed and verified by the student before submission.
