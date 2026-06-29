"""
Custom exception class for the Regression Project.
"""

import sys
from typing import Any


def error_message_detail(error: Exception, error_detail: Any) -> str:
    """
    Generate a detailed error message with file name and line number.

    Args:
        error (Exception): The original exception.
        error_detail (Any): sys module.

    Returns:
        str: Detailed error message.
    """
    _, _, exc_tb = error_detail.exc_info()

    file_name = exc_tb.tb_frame.f_code.co_filename
    line_number = exc_tb.tb_lineno

    return (
        f"Error occurred in Python script [{file_name}] "
        f"at line [{line_number}] "
        f"with error message: {str(error)}"
    )


class CustomException(Exception):
    """
    Custom exception class for the project.
    """

    def __init__(self, error: Exception, error_detail: Any = sys):
        super().__init__(str(error))
        self.error_message = error_message_detail(error, error_detail)

    def __str__(self) -> str:
        return self.error_message