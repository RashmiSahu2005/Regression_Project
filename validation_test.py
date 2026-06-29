from src.components.data_validation import DataValidation

validator = DataValidation()

status = validator.validate_dataset()

print(status)