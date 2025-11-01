import logging
import os
from datetime import datetime

#eg. "11_01_2025_22_35_12.log"
LOG_FILE = f"{datetime.now().strftime('%m_%d_%Y_%H_%M_%S')}.log"

logs_folder = os.path.join(os.getcwd(), "logs")

# create "logs" folder if not exists , example: "C:\Users\prata\ML-opsProject\logs"
os.makedirs(logs_folder, exist_ok=True)

# merging
LOG_FILE_PATH = os.path.join(logs_folder, LOG_FILE)

# configure logging to write logs in that file
logging.basicConfig(
    filename=LOG_FILE_PATH,
    format="[ %(asctime)s ] %(lineno)d %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)