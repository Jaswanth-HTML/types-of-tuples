# Creating a tuple with different data types
tuplex = ("tuple", False, 3.2, 1)
print(tuplex)

# Creating a tuple
tuplex = (2, 6, 2, 8, 3, 1)
print(tuplex)
# Tuples are immutable, so you cannot add new elements
# Using merge of tuples with the + operator you can add a new element and it will create a new tuple
tuplex = tuplex + (9,)
print(tuplex)

# Counts the number of occurrences of item 50 from a tuple
tuple1 = (50, 10, 60, 70, 50)
print(tuple1.count(50))

# Create a tuple
tuplex = (2, 4, 3, 5, 4, 6, 7, 8, 6, 1)
# Slicing tuplex using tuplex[start:end]
_slice = tuplex[3:5]
# is exclusive
print(_slice)
# If Start index is not defined then it starts from the beginning
_slice = tuplex[:6]
print(_slice)