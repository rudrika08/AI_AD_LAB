# Student Details
name = "Rudrika Panigrahi"
roll = 23052347

print("Student Name:", name)
print("Roll Number:", roll)

# Importing array module
import array

# I. Array Creation
numbers = array.array('i', [10, 20, 30, 40, 50])  
print("I. Created Array:", numbers)
 

# II. Array Element Access
print("II. Accessing Elements:")
print("First element numbers[0]  :", numbers[0])
print("Last element numbers[-1] :", numbers[-1])
 

# III. Array Length
print("III. Length of Array:", len(numbers))
 

# IV. Looping Array Elements
print("IV. Looping using FOR:")
for x in numbers:
    print(x, end=" ")

print("\nLooping using WHILE:")
i = 0
while i < len(numbers):
    print(numbers[i], end=" ")
    i += 1


# V. Adding Array Elements using append()
numbers.append(60)
print("V. Array after append(60):", numbers)
 

# VI. Removing Array Elements using pop()
removed = numbers.pop()  
print("VI. Popped Element:", removed)
print("Array after pop():", numbers)
 

print("Program executed by:", name, "| Roll:", roll)
