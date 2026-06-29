"""
Utility functions for saving and loading Python objects.
"""

import os
import pickle
import numpy as np

from src.exception import CustomException
from sklearn.metrics import (
    r2_score,
    mean_absolute_error,
    mean_squared_error,
)


def save_object(file_path: str, obj) -> None:
    """
    Saves a Python object as a pickle file.
    """
    try:
        os.makedirs(os.path.dirname(file_path), exist_ok=True)

        with open(file_path, "wb") as file:
            pickle.dump(obj, file)

    except Exception as e:
        raise CustomException(e)


def load_object(file_path: str):
    """
    Loads a pickled Python object.
    """
    try:
        with open(file_path, "rb") as file:
            return pickle.load(file)

    except Exception as e:
        raise CustomException(e)

def evaluate_models(
    X_train,
    y_train,
    X_test,
    y_test,
    models,
):
    """
    Train and evaluate multiple regression models.

    Returns
    -------
    dict
        {
            model_name: {
                "model": trained_model,
                "r2": ...,
                "mae": ...,
                "mse": ...,
                "rmse": ...
            }
        }
    """

    report = {}

    for model_name, model in models.items():

        model.fit(X_train, y_train)

        predictions = model.predict(X_test)

        report[model_name] = {
            "model": model,
            "r2": r2_score(y_test, predictions),
            "mae": mean_absolute_error(y_test, predictions),
            "mse": mean_squared_error(y_test, predictions),
            "rmse": np.sqrt(
                mean_squared_error(y_test, predictions)
            ),
        }

    return report