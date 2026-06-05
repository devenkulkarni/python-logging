import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(name)s -%(message)s')

app_logger = logging.getLogger("app")

try:
    # Change to "five" to test exception logging
    number = "five"

    app_logger.info("About to convert input '%s' to integer",number)

    number = int(number)

    app_logger.info("Successfully converted input to integer")

    print(number)

    app_logger.info("Number: %s printed successfully", number)

except Exception:
    app_logger.error("Unexpected error while generating multiplication table")