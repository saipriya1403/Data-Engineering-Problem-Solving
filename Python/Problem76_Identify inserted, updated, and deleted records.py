target = [
    {"id": 1, "name": "Anu", "city": "Chennai"},
    {"id": 2, "name": "Ravi", "city": "Hyderabad"},
    {"id": 3, "name": "Priya", "city": "Bangalore"}
]

source = [
    {"id": 1, "name": "Anu", "city": "Bangalore"},
    {"id": 2, "name": "Ravi", "city": "Hyderabad"},
    {"id": 4, "name": "Kiran", "city": "Mumbai"}
]

target_dict = {row["id"]: row for row in target}
source_dict = {row["id"]: row for row in source}

inserted = []
updated = []
deleted = []

# Identify inserted and updated records
for record_id, source_record in source_dict.items():

    if record_id not in target_dict:
        inserted.append(source_record)

    elif source_record != target_dict[record_id]:
        updated.append(source_record)

# Identify deleted records
for record_id, target_record in target_dict.items():

    if record_id not in source_dict:
        deleted.append(target_record)

print("Inserted:", inserted)
print("Updated:", updated)
print("Deleted:", deleted)
