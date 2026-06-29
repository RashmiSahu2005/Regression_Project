import os

import pandas as pd
from sklearn.model_selection import train_test_split

from src.config.configuration import Configuration
from src.exception import CustomException
from src.logger import logger


class DataIngestion:
    def __init__(self):
        self.config = Configuration().get_data_ingestion_config()

    def initiate_data_ingestion(self):
        try:
            logger.info("Starting Data Ingestion")

            df = pd.read_csv(self.config.dataset_path)
            logger.info("Dataset loaded successfully")

            os.makedirs(
                os.path.dirname(self.config.raw_data_path),
                exist_ok=True,
            )

            # Save raw dataset
            df.to_csv(self.config.raw_data_path, index=False)
            logger.info("Raw dataset saved")

            # Train-Test Split
            train_df, test_df = train_test_split(
                df,
                test_size=self.config.test_size,
                random_state=self.config.random_state,
            )

            # Save train dataset
            train_df.to_csv(
                self.config.train_data_path,
                index=False,
            )

            # Save test dataset
            test_df.to_csv(
                self.config.test_data_path,
                index=False,
            )

            logger.info("Train and Test datasets saved")

            return train_df, test_df

        except Exception as e:
            logger.exception("Error during data ingestion")
            raise CustomException(e)