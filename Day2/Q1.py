# Student Details
name = "Rudrika Panigrahi"
roll = 23052347

print("Student Name:", name)
print("Roll Number:", roll)
print("------------------------------------")

# 1. IF statement
marks = 85
print("Marks =", marks)

if marks > 80:
    print("IF Example: Excellent Performance!")
print("------------------------------------")

# 2. IF...ELSE statement
age = 17
print("Age =", age)

if age >= 18:
    print("IF-ELSE Example: Eligible to vote.")
else:
    print("IF-ELSE Example: Not eligible to vote.")
print("------------------------------------")

# 3. ELIF ladder
day = 3
print("Day Number =", day)

if day == 1:
    print("ELIF Example: Monday")
elif day == 2:
    print("ELIF Example: Tuesday")
elif day == 3:
    print("ELIF Example: Wednesday")
else:
    print("ELIF Example: Other Day")
print("------------------------------------")

# 4. FOR LOOP Example
print("FOR LOOP Example: Counting 1 to 5")
for i in range(1, 6):
    print(i)
print("------------------------------------")

# 5. WHILE LOOP Example
print("WHILE LOOP Example: Printing numbers until 5")
num = 1
while num <= 5:
    print(num)
    num += 1  # increment
print("------------------------------------")

print("Program executed by:", name, " | Roll:", roll)
