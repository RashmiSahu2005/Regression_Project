from src.components.data_transformation import DataTransformation
from src.components.model_trainer import ModelTrainer

# Data Transformation
transformer = DataTransformation()

train_arr, test_arr, _ = (
    transformer.initiate_data_transformation()
)

# Model Training
trainer = ModelTrainer()

report = trainer.initiate_model_trainer(
    train_arr=train_arr,
    test_arr=test_arr,
)

print("\nTraining Completed Successfully!\n")

print(report)