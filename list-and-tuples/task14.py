# Task 14
# unpacking x and y
point = (3, 7)
x, y = point
print(x, y)

# unpacking with *rest to grab remaining items as a list
info = ("Ayesha", 21, "Lahore", "BSCS", 3.6)
name, age, *rest = info
print(name, age, rest)

# unpacking first, middle items, and last
nums_tuple = (1, 2, 3, 4, 5, 6)
first, *middle, last = nums_tuple
print(first, middle, last)
