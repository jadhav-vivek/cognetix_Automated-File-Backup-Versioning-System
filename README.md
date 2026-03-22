# Automated File Backup & Versioning System

## Features
- Real-time file monitoring
- Automatic versioned backups (timestamp-based)
- Duplicate file detection using hashing
- Scheduled backups every 1 minute
- Backup logging system
- Data integrity using MD5 hashing

## Tech Stack
- Python
- Watchdog
- Schedule

## How to Run

1. Install dependencies:
pip install -r requirements.txt

2. Run the system:
python main.py

3. Add files to:
source_folder/

## Output
- Backups → backup_folder/
- Logs → logs/backup.log