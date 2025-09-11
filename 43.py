# Given dictionary
sample_dict = {"name": "Kelly", "age": 25, "salary": 8000, "city": "New York"}

# Keys to remove
keys = ["name", "salary"]

# Delete keys
for k in keys:
    sample_dict.pop(k, None)   # pop with default None (avoids error if key not found)

print(sample_dict)
