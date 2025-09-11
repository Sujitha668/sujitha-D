# Given lists and default values
employees = ['Kelly', 'Emma']
defaults = {"designation": 'Developer', "salary": 8000}

# Initialize dictionary with default values
result = dict.fromkeys(employees, defaults)

print(result)
