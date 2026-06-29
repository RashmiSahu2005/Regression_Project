"""
Data Transformation Component.

This module is responsible for:
1. Reading train and test datasets.
2. Creating preprocessing pipelines.
3. Transforming the datasets.
4. Saving the preprocessing object.
"""

import numpy as np
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from src.config.configuration import Configuration
from src.exception import CustomException
from src.logger import logger
from src.utils.model_utils import save_object


class DataTransformation:
    """
    Handles data preprocessing and transformation.
    """

    def __init__(self):
        self.config = Configuration().get_data_transformation_config()

    def get_data_transformer_object(self):
        """
        Creates and returns the preprocessing object.

        Returns:
            ColumnTransformer
        """

        try:
            logger.info("Reading training dataset for preprocessing pipeline.")

            train_df = pd.read_csv(self.config.train_data_path)

            target_column = self.config.target_column

            X_train = train_df.drop(columns=[target_column])

            logger.info("Identifying numerical and categorical columns.")

            numerical_columns = X_train.select_dtypes(
                include=["int64", "float64"]
            ).columns.tolist()

            categorical_columns = X_train.select_dtypes(
                include=["object", "bool"]
            ).columns.tolist()

            logger.info(f"Numerical Columns: {numerical_columns}")
            logger.info(f"Categorical Columns: {categorical_columns}")

            # ----------------------------
            # Numerical Pipeline
            # ----------------------------

            numerical_pipeline = Pipeline(
                steps=[
                    (
                        "imputer",
                        SimpleImputer(strategy="median"),
                    ),
                    (
                        "scaler",
                        StandardScaler(),
                    ),
                ]
            )

            # ----------------------------
            # Categorical Pipeline
            # ----------------------------

            categorical_pipeline = Pipeline(
                steps=[
                    (
                        "imputer",
                        SimpleImputer(strategy="most_frequent"),
                    ),
                    (
                        "encoder",
                        OneHotEncoder(
                            handle_unknown="ignore",
                            min_frequency=10,
                        ),
                    ),
                ]
            )

            logger.info("Creating ColumnTransformer.")

            preprocessor = ColumnTransformer(
                transformers=[
                    (
                        "numerical_pipeline",
                        numerical_pipeline,
                        numerical_columns,
                    ),
                    (
                        "categorical_pipeline",
                        categorical_pipeline,
                        categorical_columns,
                    ),
                ]
            )

            logger.info("Preprocessor object created successfully.")

            return preprocessor

        except Exception as e:
                logger.exception("Error occurred while creating preprocessing object.")
                raise CustomException(e)

    def initiate_data_transformation(self):
        """
        Reads train/test datasets, applies preprocessing,
        saves the preprocessor object, and returns transformed arrays.
        """

        try:
            logger.info("Starting Data Transformation.")

            train_df = pd.read_csv(self.config.train_data_path)
            test_df = pd.read_csv(self.config.test_data_path)

            logger.info("Train and Test datasets loaded successfully.")

            target_column = self.config.target_column

            # Separate Features and Target
            X_train = train_df.drop(columns=[target_column], axis=1)
            y_train = train_df[target_column]

            X_test = test_df.drop(columns=[target_column], axis=1)
            y_test = test_df[target_column]

            logger.info("Splitting input features and target column.")

            # Get preprocessing object
            preprocessing_obj = self.get_data_transformer_object()

            logger.info("Applying preprocessing on training data.")

            print("X_train shape:", X_train.shape)
            print("y_train shape:", y_train.shape)
            print("Numerical columns:", len(X_train.select_dtypes(include=["int64", "float64"]).columns))
            print("Categorical columns:", len(X_train.select_dtypes(include=["object", "bool"]).columns))

            X_train_transformed = preprocessing_obj.fit_transform(X_train)

            if hasattr(X_train_transformed, "toarray"):
                X_train_transformed = X_train_transformed.toarray()

            print(type(X_train_transformed))
            print(X_train_transformed.shape)

            logger.info("Applying preprocessing on testing data.")

            X_test_transformed = preprocessing_obj.transform(X_test)

            if hasattr(X_test_transformed, "toarray"):
                X_test_transformed = X_test_transformed.toarray()

            logger.info("Saving preprocessing object.")

            save_object(
                file_path=self.config.preprocessor_path,
                obj=preprocessing_obj,
            )

            logger.info("Preprocessor saved successfully.")

            print("X_train_transformed:", X_train_transformed.shape)
            print("y_train:", y_train.shape)

            print("X_test_transformed:", X_test_transformed.shape)
            print("y_test:", y_test.shape)

            train_arr = np.c_[
                X_train_transformed,
                np.array(y_train),
            ]

            test_arr = np.c_[
                X_test_transformed,
                np.array(y_test),
            ]

            logger.info("Data Transformation completed successfully.")

            return (
                train_arr,
                test_arr,
                self.config.preprocessor_path,
            )

        except Exception as e:
            logger.exception("Error occurred during Data Transformation.")
            raise CustomException(e)