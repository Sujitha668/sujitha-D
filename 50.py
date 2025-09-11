# Example dictionaries
d1 = {'a': 10, 'b': 20, 'c': 30}
d2 = {'d': 40, 'e': 50, 'f': 60}

# 1. Create a dictionary using dict() constructor
d = dict({'a': 10, 'b': 20})
print("dict():", d)   # {'a': 10, 'b': 20}

# 2. Create an empty dictionary
d2 = {}
print("Empty dict:", d2)   # {}

# 3. Retrieve value using get()
print("d1.get('a'):", d1.get('a'))   # 10

# 4. Get all keys
print("d1.keys():", d1.keys())   # dict_keys(['a', 'b', 'c'])

# 5. Get all values
print("d1.values():", d1.values())   # dict_values([10, 20, 30])

# 6. Get all items (key-value pairs)
print("d1.items():", d1.items())   # dict_items([('a', 10), ('b', 20), ('c', 30)])

# 7. Get dictionary length
print("len(d1):", len(d1))   # 3

# 8. Add a new key
d1['d'] = 40
print("After adding new key:", d1)

# 9. Add multiple keys
d1.update({'e': 50, 'f': 60})
print("After update():", d1)

# 10. Set default value if key doesn’t exist
d1.setdefault('g', 70)
print("After setdefault():", d1)

# 11. Modify an existing key’s value
d1['b'] = 100
print("After modifying b:", d1)

# 12. Remove a key using pop()
d1.pop('b')
print("After pop('b'):", d1)

# 13. Remove a random item using popitem()
d1.popitem()
print("After popitem():", d1)

# 14. Remove all items using clear()
d1.clear()
print("After clear():", d1)   # {}

# Reset d1 for next examples
d1 = {'a': 10, 'b': 20, 'c': 30}

# 15. Check if a key exists
print("'a' in d1.keys():", 'a' in d1.keys())   # True

# 16. Add all items of d2 into d1
d1.update({'d': 40, 'e': 50, 'f': 60})
print("After d1.update(d2):", d1)

# 17. Join two dictionaries
d1 = {'a': 10, 'b': 20, 'c': 30}
d2 = {'d': 40, 'e': 50, 'f': 60}
d3 = {**d1, **d2}
print("Joined dict (d3):", d3)

# 18. Copy a dictionary
d2 = d1.copy()
print("Copy of d1:", d2)

# 19. Key with maximum value
print("Key with max value:", max(d1, key=d1.get))   # 'c'

# 20. Key with minimum value
print("Key with min value:", min(d1, key=d1.get))   # 'a'
