"""
Dataclasses for project configuration.
"""

from dataclasses import dataclass


@dataclass
class DataIngestionConfig:
    dataset_path: str
    target_column: str
    test_size: float
    random_state: int
    raw_data_path: str
    train_data_path: str
    test_data_path: str


@dataclass
class DataValidationConfig:
    raw_data_path: str
    validation_report_path: str
    target_column: str


@dataclass
class DataTransformationConfig:
    train_data_path: str
    test_data_path: str
    preprocessor_path: str
    target_column: str


@dataclass
class ModelTrainerConfig:
    model_path: str
    cv: int
    scoring: str