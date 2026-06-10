# Student Details
name = "Rudrika Panigrahi"
roll = 23052347

print("Student Name:", name)
print("Roll Number:", roll)


# I. Dictionary Creation, Access using Key, and Updation
student = {
    "name": "Rudrika",
    "roll": 23052347,
    "branch": "CSE"
}
print("I. Created Dictionary:", student)

print("Accessing using key student['name'] :", student["name"])
print("Accessing using key student['branch'] :", student["branch"])

# Updating dictionary values
student["branch"] = "Computer Science"
print("Updated Dictionary:", student)
  

# II. Dictionary Length, Type, and dict() Constructor
print("II. Dictionary Length:", len(student))
print("Type of dictionary:", type(student))

# Using dict() constructor
person = dict(name="Rudrika", age=20, city="BBSR")
print("Dictionary created using dict():", person)
  

# III. Adding and Removing Items, Checking Membership
student["year"] = "3rd Year"      # Adding
print("Added 'year' key:", student)

removed = student.pop("branch")   # Removing using pop()
print("Removed 'branch' using pop():", removed)
print("Dictionary now:", student)

last_item = student.popitem()     # Removing last inserted
print("Removed last item using popitem():", last_item)
print("Dictionary after popitem():", student)

# Checking if a key exists
print("Is 'name' a key in dictionary?", "name" in student)
  

# IV. Using clear() and del()
temp_dict = {"a": 1, "b": 2, "c": 3}
print("Temporary Dictionary:", temp_dict)

temp_dict.clear()
print("After clear():", temp_dict)

another_dict = {"x": 10, "y": 20}
print("Another Dictionary:", another_dict)

del another_dict
print("Dictionary deleted using del()")
  

# V. Looping & Copying Dictionary
car = {"brand": "TATA", "model": "Punch", "year": 2024}
print("Car Dictionary:", car)

print("Looping through keys:")
for key in car:
    print(key, "=", car[key])

# Copying
car_copy = car.copy()
print("Copied Dictionary:", car_copy)
  

# VI. Nested Dictionary Creation, Accessing, Looping
college = {
    "student1": {"name": "Rudrika", "roll": 23052347},
    "student2": {"name": "Ananya", "roll": 23052350},
}

print("Nested Dictionary:", college)

print("Accessing Nested Value college['student1']['name']:",
      college["student1"]["name"])

print("Looping through Nested Dictionary:")
for key, value in college.items():
    print(key, "=>", value)

print("Program executed by:", name, "| Roll:", roll)
