# Sample dictionary
sample_dict = {"a": 10, "b": 25, "c": 5, "d": 0}

print("Original Dictionary:", sample_dict)

# I. max() and min()
print("Key with max value:", max(sample_dict, key=sample_dict.get))   # 'b'
print("Key with min value:", min(sample_dict, key=sample_dict.get))   # 'd'

# II. len()
print("Length of dictionary:", len(sample_dict))   # number of items

# III. all() and any()
print("all() result:", all(sample_dict.values()))  # True_
