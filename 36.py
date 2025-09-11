Given dictionaries
d1 = {"Name": "Ram", "Age": 23}
d2 = {"City": "Salem", "Gender": "Male"}
d3 = {"Mark": 450}
d4 = {}

# Concatenate dictionaries into a new one
result = {**d1, **d2, **d3, **d4}

print(result)
