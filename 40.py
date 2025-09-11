# Given dictionary
student = {'name': 'Ram', 'age': 23, 'city': 'Salem'}

# Check if keys exist
print(all(k in student for k in ['name', 'age']))     # True
print(all(k in student for k in ['name', 'marks']))   # False
print(all(k in student for k in ['gender', 'city']))  # False
