# poller.py
import time
from datetime import datetime
import pytz  # timezone handling

print("Script started! Waiting for 3-8 PM IST window...")

IST = pytz.timezone('Asia/Kolkata')

while True:
    now = datetime.now(IST)
    hour = now.hour

    if 15 <= hour < 20:
        print(f"[{now.strftime('%Y-%m-%d %H:%M:%S IST')}] Inside window → Would poll Polymarket API here!")
        # Your real code would go here, e.g.:
        # response = requests.get("https://gamma.api.polymarket.com/...")

    else:
        print(f"[{now.strftime('%H:%M IST')}] Outside window → sleeping 1 hour")

    time.sleep(30)  # Check every 30 seconds (adjust to 300 for 5 min in production)