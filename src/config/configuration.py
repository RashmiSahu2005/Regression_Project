"""
Reads configuration from config.yaml and provides configuration objects.
"""

import yaml

from src.constants import CONFIG_FILE_PATH
from src.entity.config_entity import (
    DataIngestionConfig,
    DataValidationConfig,
    DataTransformationConfig,
    ModelTrainerConfig,
)


class Configuration:
    """
    Reads project configuration from config.yaml.
    """

    def __init__(self):
        with open(CONFIG_FILE_PATH, "r") as file:
            self.config = yaml.safe_load(file)

    def get_data_ingestion_config(self) -> DataIngestionConfig:
        """
        Returns Data Ingestion configuration.
        """

        return DataIngestionConfig(
            dataset_path=self.config["dataset"]["path"],
            target_column=self.config["dataset"]["target_column"],
            test_size=self.config["split"]["test_size"],
            random_state=self.config["split"]["random_state"],
            raw_data_path=self.config["artifacts"]["raw_data_path"],
            train_data_path=self.config["artifacts"]["train_data_path"],
            test_data_path=self.config["artifacts"]["test_data_path"],
        )

    def get_data_validation_config(self) -> DataValidationConfig:
        """
        Returns Data Validation configuration.
        """

        return DataValidationConfig(
            raw_data_path=self.config["artifacts"]["raw_data_path"],
            validation_report_path=self.config["artifacts"]["validation_report_path"],
            target_column=self.config["dataset"]["target_column"],
        )

    def get_data_transformation_config(self) -> DataTransformationConfig:
        """
        Returns Data Transformation configuration.
        """

        return DataTransformationConfig(
            train_data_path=self.config["artifacts"]["train_data_path"],
            test_data_path=self.config["artifacts"]["test_data_path"],
            preprocessor_path=self.config["artifacts"]["preprocessor_path"],
            target_column=self.config["dataset"]["target_column"],
        )

    def get_model_trainer_config(self) -> ModelTrainerConfig:
        """
        Returns Model Trainer configuration.
        """

        return ModelTrainerConfig(
            model_path=self.config["model"]["model_path"],
            cv=self.config["training"]["cv"],
            scoring=self.config["training"]["scoring"],
    )