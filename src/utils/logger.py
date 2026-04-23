# src/utils/logger.py
import os
from datetime import datetime

LOG_DIR = "logs"

def log_train_result(accuracy, loss=None, filename="train_log.txt"):
    if not os.path.exists(LOG_DIR):
        os.makedirs(LOG_DIR)
    path = os.path.join(LOG_DIR, filename)
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(path, "a") as f:
        if loss is not None:
            f.write(f"{now} - Accuracy: {accuracy:.4f}, Loss: {loss:.4f}\n")
        else:
            f.write(f"{now} - Accuracy: {accuracy:.4f}\n")
