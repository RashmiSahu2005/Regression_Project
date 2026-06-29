"""
Model Trainer Component.

This module is responsible for:
1. Training multiple regression models.
2. Comparing their performance.
3. Selecting the best model.
4. Saving the best model.
"""

import numpy as np

from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import (
    RandomForestRegressor,
    GradientBoostingRegressor,
    AdaBoostRegressor,
)

from xgboost import XGBRegressor

from src.config.configuration import Configuration
from src.exception import CustomException
from src.logger import logger
from src.utils.model_utils import (
    evaluate_models,
    save_object,
)


class ModelTrainer:
    """
    Handles model training and model selection.
    """

    def __init__(self):
        self.config = Configuration().get_model_trainer_config()

    def initiate_model_trainer(
        self,
        train_arr: np.ndarray,
        test_arr: np.ndarray,
    ):
        """
        Train multiple regression models and save the best model.

        Args:
            train_arr: Transformed training data.
            test_arr: Transformed testing data.

        Returns:
            dict: Evaluation report.
        """

        try:

            logger.info("Splitting train and test arrays.")

            X_train = train_arr[:, :-1]
            y_train = train_arr[:, -1]

            X_test = test_arr[:, :-1]
            y_test = test_arr[:, -1]

            logger.info("Initializing regression models.")

            models = {

                "Linear Regression": LinearRegression(),

                "Decision Tree": DecisionTreeRegressor(
                    random_state=42
                ),

                "Random Forest": RandomForestRegressor(
                    random_state=42
                ),

                "Gradient Boosting": GradientBoostingRegressor(
                    random_state=42
                ),

                "AdaBoost": AdaBoostRegressor(
                    random_state=42
                ),

                "XGBoost": XGBRegressor(
                    random_state=42,
                    verbosity=0,
                ),

            }

            logger.info("Training and evaluating models.")

            report = evaluate_models(
                X_train=X_train,
                y_train=y_train,
                X_test=X_test,
                y_test=y_test,
                models=models,
            )

            logger.info("Model Evaluation Results")

            print("\n")
            print("=" * 70)

            for model_name, metrics in report.items():

                print(f"\n{model_name}")

                print(f"R2   : {metrics['r2']:.4f}")
                print(f"MAE  : {metrics['mae']:.4f}")
                print(f"MSE  : {metrics['mse']:.4f}")
                print(f"RMSE : {metrics['rmse']:.4f}")

            print("=" * 70)

            best_model_name = max(
                report,
                key=lambda x: report[x]["r2"],
            )

            best_model = report[best_model_name]["model"]

            logger.info(
                f"Best Model : {best_model_name}"
            )

            logger.info(
                f"Best R2 Score : {report[best_model_name]['r2']:.4f}"
            )

            save_object(
                file_path=self.config.model_path,
                obj=best_model,
            )

            logger.info("Best model saved successfully.")

            return report

        except Exception as e:

            logger.exception(
                "Error occurred during model training."
            )

            raise CustomException(e)