# Student Details
name = "Rudrika Panigrahi"
roll = 23052347

print("Student Name:", name)
print("Roll Number:", roll)

# I. Tuple Creation and Deletion
fruits = ("apple", "banana", "cherry")
print("I. Tuple Created:", fruits)

temp_tuple = (1, 2, 3)  
print("Temporary Tuple:", temp_tuple)
del temp_tuple
print("Temporary Tuple Deleted")
  

# II. Tuple Duplication
dup_tuple = ("Hi",) * 3
print("II. Duplicated Tuple:", dup_tuple)
  

# III. Tuple Length
print("III. Length of fruits tuple:", len(fruits))
  
# IV. Accessing Tuples
print("IV. Accessing Tuple Items:")
print("Positive Index fruits[0]:", fruits[0])
print("Negative Index fruits[-1]:", fruits[-1])

print("Range Positive fruits[0:2]:", fruits[0:2])
print("Range Negative fruits[-3:-1]:", fruits[-3:-1])

print("Checking if 'banana' in tuple:", "banana" in fruits)
  

# V. Tuple Conversion to List
fruits_list = list(fruits)
print("V. Tuple converted to List:", fruits_list)
  

# VI. Adding & Removing Items in a Tuple
temp = list(fruits)
temp.append("orange")       
temp.remove("banana")    
fruits = tuple(temp)

print("VI. Tuple After Adding & Removing:", fruits)
  

# VII. Looping through Tuples
num_tuple = (10, 20, 30, 40, 50)

print("VII. Looping using FOR:")
for i in num_tuple:
    print(i, end=" ")

print("\nLooping using WHILE:")
i = 0
while i < len(num_tuple):
    print(num_tuple[i], end=" ")
    i += 1

# VIII. Tuple Joining & Multiplication
t1 = (1, 2, 3)
t2 = (4, 5)

joined = t1 + t2
multiplied = t1 * 2

print("VIII. Joined Tuple:", joined)
print("Multiplied Tuple:", multiplied)
  

# IX. count() & index() Methods
mix_tuple = (10, 20, 10, 30, 10, 40)

print("IX. Count of 10:", mix_tuple.count(10))
print("Index of first occurrence of 30:", mix_tuple.index(30))
  

print("Program executed by:", name, "| Roll:", roll)
