import csv
with open("data.csv") as f:
    for row in csv.DictReader(f):
        print(row)
