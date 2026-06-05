import os
log_level = os.getenv("LOG_LEVEL", "INFO")
#print(log_level)

import logging # Import the logging module for configuring basic logging
logging_level = getattr(logging, log_level.upper(), logging.INFO) # Get the logging level from the environment variable or default to INFO

# print(dir(logging)) # Print the directory of the logging module to see available functions and attributes
# print(help(logging.basicConfig)) # Print the help documentation for the basicConfig function of the logging module
logging.basicConfig(
    level=logging_level,
    format='%(asctime)s - %(levelname)s - %(name)s -%(message)s') # Configure logging to display INFO level messages with a specific format

root_logger = logging.getLogger()
root_logger.setLevel(logging_level)
# print(logger)
file_handler = logging.FileHandler("multiplication_tables.log")

file_handler.setFormatter(
    logging.Formatter(
        '%(asctime)s - %(levelname)s - %(name)s - %(message)s'
    )
)

root_logger.addHandler(file_handler)
#print(logger.handlers)

app_logger = logging.getLogger("app")
math_logger = logging.getLogger("math")


# Before main logic starts, lets log an info message:
app_logger.info("Starting the multiplication table program")

## Core Logic
number: int = 5
app_logger.info(f"About to print multiplication table for number: {number}") # Log the number for which the multiplication table will be printed
def print_table(number):
    for i in range(1, 11):
        math_logger.debug(f"Multiplying: {number} x {i} and computing the result") # Log each multiplication step
        print(f"{number} x {i} = {number * i}")

print_table(number)
app_logger.info(f"Multiplication table for number: {number} has been printed") # Log that the multiplication table has been printed