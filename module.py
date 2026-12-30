import csv

default = {
    "age" : "unknown",
    "marks": "0",
    "city" : "unknown"
}

ans = []

def clean_whitespace(row):
    cleaned = {}
    for key,value in row.items():
        if value is None:
            continue
        cleaned[key] = value.strip()
    return cleaned

def handle_missing_values(row):
    cleaned = {}
    for key,value in row.items():
       if value == "":value = default[key]
       cleaned[key] = value
    return cleaned

def validate_rows(row):
    if (
        row["age"] == "twenty"
        or row["marks"] == "abc"
        or int(row["marks"]) > 100
        or int(row["marks"]) < 0
    ):
        faulty_writer.writerow(row)
        return False
    return True

def theek(row):
        row["city"] = row["city"].title()
        row["name"] = row["name"].title()
        return row

def remove_duplicate(row):
    if row not in ans and row :
        ans.append(row)
        return True
    else: return False


with open("name.csv") as file:
    csv_reader = csv.DictReader(file)

    with open("faulty.csv","w") as ffile:
        with open("new_names.csv","w") as cfile: 

            title = ["name","age","marks","city"]
            faulty_writer = csv.DictWriter(ffile,title)
            faulty_writer.writeheader()

            csv_writer = csv.DictWriter(cfile,title)
            csv_writer.writeheader()

            for row in csv_reader:
                if any(value is None or not row["name"] for value in row.values()):
                    faulty_writer.writerow(row)
                    continue 

                row = clean_whitespace(row)
                row = handle_missing_values(row)
                if validate_rows(row):
                    theek(row)
                    if remove_duplicate(row):
                     csv_writer.writerow(row)
                else: continue
