# Given dictionary
sample_dict = {'Physics': 82, 'Math': 65, 'history': 75}

# Get key with minimum value
min_key = min(sample_dict, key=sample_dict.get)

print(min_key)
