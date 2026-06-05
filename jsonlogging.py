import logging
import json
from datetime import datetime

#print(help(logging.Formatter))
#number = 5
#log_record = {
#    "level": "INFO",
#    "service": "multiplication-app",
#    "number": number,
#    "message": "Application started"
#}
#print(type(log_record))
#print(json.dumps(log_record))

#for i in range(1, 11):
#    log_record = {
#        "timestamp": datetime.now().isoformat(),
#        "level": "DEBUG",
#        "service": "multiplication-app",
#        "number": i,
#        "message": (f"{i} is the number in range 1 to 10",i)
#    }
#    print(json.dumps(log_record))

# Now lets define a function to create json logs
def json_log(level, message):
    log_record = {
        "timestamp": datetime.now().isoformat(),
        "level": level,
        "message": message
    }
    print(json.dumps(log_record))

json_log("INFO", "Application started")
json_log("DEBUG", "This is a debug message")
json_log("ERROR", "This is an error message")
json_log("WARNING", "This is a warning message")
json_log("CRITICAL", "This is a critical message")
json_log("INFO", "Application finished")

# Now lets create class for json logging formatter

class JsonFormatter(logging.Formatter):
    def format(self, record):
        log_record = {
            "timestamp": datetime.now().isoformat(),
            "level": record.levelname,
            "message": record.getMessage()
        }
        return json.dumps(log_record)

logger = logging.getLogger("app")
logger.setLevel(logging.INFO)
console_handler = logging.StreamHandler()
json_formatter = JsonFormatter()
console_handler.setFormatter(json_formatter)
logger.addHandler(console_handler)
logger.info("Application started")
logger.warning("Low disk space")
logger.error("Failed to connect to database")