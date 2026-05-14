import csv
import json

#convert csv to json
def convert_csv_to_json():
    data = []

    with open("data.csv", "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            data.append(row)

    with open("output.json", "w") as f:
        json.dump(data, f, indent=4)

    print("Conversion successful")

if __name__ == "__main__":
    convert_csv_to_json()