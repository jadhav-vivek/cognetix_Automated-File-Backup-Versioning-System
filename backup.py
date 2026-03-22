import os, shutil
from datetime import datetime
from utils import get_hash, is_duplicate, log_backup

BACKUP_DIR = "backup_folder"
os.makedirs(BACKUP_DIR, exist_ok=True)

def backup_file(path):
    if not os.path.exists(path):
        return

    file_hash = get_hash(path)

    if is_duplicate(file_hash):
        return

    name = os.path.basename(path)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    dest = os.path.join(BACKUP_DIR, f"{name}_{ts}")

    shutil.copy2(path, dest)
    log_backup(path, dest, file_hash)

    print(f"Backup: {dest}")
