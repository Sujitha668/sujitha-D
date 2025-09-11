# Sample dictionary
my_dict = {"name": "Ram", "age": 23, "city": "Salem", "gender": "Male"}

print("Original dictionary:", my_dict)

# Method 1: Remove a specific key using pop()
my_dict.pop("age")
print("After removing 'age':", my_dict)

# Method 2: Remove a specific key using del
del my_dict["city"]
print("After removing 'city':", my_dict)

# Method 3: Remove the last inserted key-value pair using popitem()
my_dict.popitem()
print("After popitem():", my_dict)

# Method 4: Clear the dictionary completely
my_dict.clear()
print("After clear():", my_dict)
