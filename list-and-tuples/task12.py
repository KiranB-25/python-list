# create two tuples
a1 = ("Pakistan")
a2 = ("Pakistan",)

print(type(a1), type(a2))

# Difference: Without a comma, Python thinks ("Pakistan") is just a normal string inside brackets. Adding a comma tells Python to make it a one-item tuple.

# converting a list into a tuple
names_list = ["Ali", "Sara"]
names_tuple = tuple(names_list)
print(names_tuple, type(names_tuple))
