import sys

from src.exception import CustomException
from src.logger import logger


try:
    number = 10 / 0

except Exception as e:
    logger.error(e)
    raise CustomException(e, sys)