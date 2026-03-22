import os
import threading
from monitor import start_monitoring
from scheduler import start_scheduler

SOURCE_FOLDER = "source_folder"

os.makedirs(SOURCE_FOLDER, exist_ok=True)
os.makedirs("backup_folder", exist_ok=True)
os.makedirs("logs", exist_ok=True)

if __name__ == "__main__":
    print("Starting Backup System...")

    t1 = threading.Thread(target=start_monitoring, args=(SOURCE_FOLDER,))
    t2 = threading.Thread(target=start_scheduler)

    t1.start()
    t2.start()

    t1.join()
    t2.join()
