import time
from datetime import datetime

new_year = datetime(2027, 1, 1)

while True:
    left = new_year - datetime.now()
    secs = int(left.total_seconds())

    if secs <= 0:
        print("Happy New Year 2027!")
        break

    d, rest = divmod(secs, 86400)
    h, rest = divmod(rest, 3600)
    m, s = divmod(rest, 60)

    print(f"{d}d {h:02}:{m:02}:{s:02}", end="\r")

    time.sleep(60)