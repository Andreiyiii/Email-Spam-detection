import csv
import os

LOG_FILE = 'email_log.csv'

def initialize_log_file():
    if not os.path.isfile(LOG_FILE):
        with open(LOG_FILE, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['Date_Scanned', 'Spam', 'Subject'])

def log_email(subject, is_spam):
    from datetime import datetime

    scan_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([scan_date, 'Spam' if is_spam else 'Not spam',subject])

def clear_log_file():
    with open(LOG_FILE, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['Date_Scanned', 'Spam', 'Subject'])
