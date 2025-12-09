import json
import csv

def save_csv(path, rows, header):
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)

def save_json(path, data):
    with open(path, "w") as f:
        json.dump(data, f, indent=4)
