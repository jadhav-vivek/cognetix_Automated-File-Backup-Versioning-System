import hashlib, os

LOG_FILE = "logs/backup.log"
DB = set()
os.makedirs("logs", exist_ok=True)

def get_hash(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        while chunk := f.read(4096):
            h.update(chunk)
    return h.hexdigest()

def is_duplicate(h):
    if h in DB:
        return True
    DB.add(h)
    return False

def log_backup(src, dest, h):
    with open(LOG_FILE, "a") as f:
        f.write(f"{src} -> {dest} | {h}\n")
