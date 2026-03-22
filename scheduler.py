import schedule, time, os
from backup import backup_file

SRC = "source_folder"

def backup_all():
    print("Scheduled backup running...")
    for f in os.listdir(SRC):
        p = os.path.join(SRC, f)
        if os.path.isfile(p):
            backup_file(p)

def start_scheduler():
    schedule.every(1).minutes.do(backup_all)
    print("Scheduler started...")

    while True:
        schedule.run_pending()
        time.sleep(5)
