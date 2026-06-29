"""
Data Validation Component
"""

from pathlib import Path

import pandas as pd
import yaml

from src.config.configuration import Configuration
from src.constants import SCHEMA_FILE_PATH
from src.exception import CustomException
from src.logger import logger


class DataValidation:
    """
    Validates the ingested dataset.
    """

    def __init__(self):
        self.config = Configuration().get_data_validation_config()

    def validate_dataset(self) -> bool:
        """
        Validate the raw dataset.

        Returns:
            bool: True if validation succeeds.
        """

        try:
            logger.info("Starting Data Validation")

            raw_data_path = Path(self.config.raw_data_path)

            if not raw_data_path.exists():
                raise FileNotFoundError(
                    f"Raw dataset not found: {raw_data_path}"
                )

            df = pd.read_csv(raw_data_path)

            if df.empty:
                raise ValueError("Dataset is empty.")

            with open(SCHEMA_FILE_PATH, "r") as file:
                schema = yaml.safe_load(file)

            required_columns = schema["columns"]

            missing_columns = [
                col for col in required_columns
                if col not in df.columns
            ]

            target_column = self.config.target_column

            target_exists = target_column in df.columns

            validation_status = (
                len(missing_columns) == 0
                and target_exists
            )

            report_path = Path(
                self.config.validation_report_path
            )

            report_path.parent.mkdir(
                parents=True,
                exist_ok=True,
            )

            with open(report_path, "w") as file:
                file.write(
                    f"Validation Status: {validation_status}\n"
                )

                file.write(
                    f"Target Column Present: {target_exists}\n"
                )

                if missing_columns:
                    file.write(
                        f"Missing Columns: {missing_columns}\n"
                    )
                else:
                    file.write(
                        "Missing Columns: None\n"
                    )

            logger.info("Data Validation Completed")

            return validation_status

        except Exception as e:
            logger.exception("Validation Failed")
            raise CustomException(e)