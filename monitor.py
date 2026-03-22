from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import time
from backup import backup_file

class Handler(FileSystemEventHandler):
    def on_created(self, event):
        if not event.is_directory:
            backup_file(event.src_path)

    def on_modified(self, event):
        if not event.is_directory:
            backup_file(event.src_path)

def start_monitoring(path):
    observer = Observer()
    observer.schedule(Handler(), path, recursive=True)
    observer.start()
    print("Monitoring started...")

    try:
        while True:
            time.sleep(5)
    except KeyboardInterrupt:
        observer.stop()

    observer.join()
