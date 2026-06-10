# Student Details
name = "Rudrika Panigrahi"
roll = 23052347
print("Student Name:", name)
print("Roll Number:", roll)

print("="*60)
print("I. SET CREATION AND SET LENGTH")
print("="*60)

# Creating sets with different methods
set1 = {1, 2, 3, 4, 5}
print(f"Set 1: {set1}")

set2 = set(["apple", "banana", "cherry"])
print(f"Set 2 (from list): {set2}")

set3 = set(("a", "b", "c"))
print(f"Set 3 (from tuple): {set3}")

empty_set = set()
print(f"Empty set: {empty_set}")

# Length of sets
print(f"Length of Set 1: {len(set1)}")
print(f"Length of Set 2: {len(set2)}")
print(f"Length of Empty Set: {len(empty_set)}")

print("\n" + "="*60)
print("II. ALLOCATION OF DIFFERENT DATA TYPES INTO A SET")
print("="*60)

mixed_set = {1, "hello", 3.14, True}
print(f"Set with mixed data types: {mixed_set}")

print("\n" + "="*60)
print("III. USING set() CONSTRUCTOR")
print("="*60)

constructed_set = set([1, 2, 3, 4, 5])
print(f"Set constructed from list: {constructed_set}")

constructed_set2 = set("hello")
print(f"Set constructed from string: {constructed_set2}")

print("\n" + "="*60)
print("IV. ACCESSING SET ITEMS")
print("="*60)

my_set = {"apple", "banana", "cherry"}
print(f"Set: {my_set}")

print("Looping through set items:")
for item in my_set:
    print(f"  - {item}")

print("Checking if an item exists:")
print(f"'apple' in my_set: {'apple' in my_set}")
print(f"'grape' in my_set: {'grape' in my_set}")

print("\n" + "="*60)
print("V. ADDING ITEMS TO A SET USING add() AND update()")
print("="*60)

fruits = {"apple", "banana"}
print(f"Initial set: {fruits}")

# Using add()
fruits.add("cherry")
print(f"After add('cherry'): {fruits}")

# Using update()
fruits.update(["orange", "grape"])
print(f"After update(['orange', 'grape']): {fruits}")

print("\n" + "="*60)
print("VI. REMOVE SET ITEM USING remove(), pop() AND discard()")
print("="*60)

colors = {"red", "green", "blue"}
print(f"Initial set: {colors}")

# Using remove()
colors.remove("green")
print(f"After remove('green'): {colors}")

# Using discard()
colors.discard("blue")
print(f"After discard('blue'): {colors}")

# Using pop()
removed_item = colors.pop()
print(f"After pop() - Removed: {removed_item}, Remaining set: {colors}")

print("\n" + "="*60)
print("VII. USE clear() AND del() ON A SET")
print("="*60)

numbers = {1, 2, 3, 4, 5}
print(f"Initial set: {numbers}")

# Using clear()
numbers.clear()
print(f"After clear(): {numbers}")

# Using del
letters = {"a", "b", "c"}
print(f"Set before del: {letters}")
del letters
print("Set deleted using del")

print("\n" + "="*60)
print("VIII. SET LOOPING - FOR AND WHILE")
print("="*60)

animals = {"cat", "dog", "rabbit"}
print(f"Set: {animals}")

# For loop
print("Using for loop:")
for animal in animals:
    print(f"  - {animal}")

# While loop
print("\nUsing while loop:")
animal_list = list(animals)
i = 0
while i < len(animal_list):
    print(f"  - {animal_list[i]}")
    i += 1

print("\n" + "="*60)
print("IX. SET JOINING USING union(), update(), intersection(), intersection_update()")
print("="*60)

set_a = {1, 2, 3}
set_b = {3, 4, 5}

# Using union()
union_set = set_a.union(set_b)
print(f"Union of {set_a} and {set_b}: {union_set}")

# Using update()
set_a.update(set_b)
print(f"After update(): {set_a}")

# Using intersection()
set_c = {1, 2, 3}
set_d = {2, 3, 4}
intersection_set = set_c.intersection(set_d)
print(f"Intersection of {set_c} and {set_d}: {intersection_set}")

# Using intersection_update()
set_c.intersection_update(set_d)
print(f"After intersection_update(): {set_c}")

print("\n" + "="*60)
print("X. USE difference(), difference_update(), isdisjoint() AND symmetric_difference()")
print("="*60)

set_x = {1, 2, 3, 4}
set_y = {3, 4, 5, 6}

# Using difference()
difference_set = set_x.difference(set_y)
print(f"Difference of {set_x} and {set_y}: {difference_set}")

# Using difference_update()
set_x.difference_update(set_y)
print(f"After difference_update(): {set_x}")

# Using isdisjoint()
set_m = {1, 2}
set_n = {3, 4}
print(f"Is {set_m} disjoint with {set_n}?: {set_m.isdisjoint(set_n)}")

# Using symmetric_difference()
set_p = {1, 2, 3}
set_q = {3, 4, 5}
symmetric_diff = set_p.symmetric_difference(set_q)
print(f"Symmetric difference of {set_p} and {set_q}: {symmetric_diff}")