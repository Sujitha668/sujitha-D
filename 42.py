# Given dictionary
sample_dict = {"name": "Kelly", "age": 25, "salary": 8000, "city": "New York"}

# Keys to extract
keys = ["name", "salary"]

# Create new dictionary by extracting keys
new_dict = {k: sample_dict[k] for k in keys}

print(new_dict)
