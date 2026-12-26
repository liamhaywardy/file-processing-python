import os, datetime
for f in os.listdir("."):
    if os.path.isfile(f):
        print(f, os.path.getsize(f), datetime.datetime.fromtimestamp(os.path.getmtime(f)))
