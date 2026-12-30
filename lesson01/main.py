print("Hello world")

# Variables

name= "Mahabub"
age =28
country ="Saudi Arbia"
# print(name)
# print(age)
# print(country)

# Data Types
name = "Mahabub"     # String
age = 25             # Integer
salary = 3200.50     # Float
is_active = True     # Boolean
name = "Mahabub"
age = 0
country = "saudi"
profession = "full stak"


# print(name)
# print(age)
# print(country)
# print(profession)

# Conditional Statements
age = 25

if age >= 18:
 print("you are an adult")


salary = 3200
user ="Mahabub"

if salary >= 3000:
    print("Salary approved",user)
else:
    print("Salary not apprved","user not")


marks = 33

if marks >= 90:
   print("Grade A +")
elif marks >= 80:
  print("Grade A")
elif marks >= 70:
   print ("Grade A- ")
elif marks >= 60:
    print("Grade B")
elif marks >= 33:
    print("Grade Pass")
else:
     print("Faild !!!! ❌❌❌🩻")

# Comparison OperatorsOperator	Meaning
# !=	Not equal
#<	Less than
#>=	Greater than or equal
#<=	Less than or equal
# ## /==	Equal

age = 25
salary = 3200

if age >= 30 and salary >= 35000:
 print("Eligible")
else:
 print("go gooooooooo")

# for i in range (1,6):
 # print(i)

employees = ["Ali", "Ahmed", "Rahim"]

# for employee in employees:
    # print(employee))

 # while Loop

 # count = 1
 # while count <=5:
 #       # print(count)
 #       # count += 1

# break and continue

#break
# for i in range(1,2):
#  if i == 4:
#   break
#  print(i)

for i in range(1, 6):
    if i == 3:
        continue
    print(i)

# Employee Attendance

employees = [
    {"name": "Ali", "status": "Present"},
    {"name": "Ahmed", "status": "Vacation"},
    {"name": "Rahim", "status": "Vacation"},
]

for employee in employees:
    if employee["status"] == "Present":
        print(employee["name"], "is present")
    elif employee["status"] == "Absent":
        print(employee["name"], "is absent")
    elif employee["status"] == "Vacation":
        print(employee["name"], "is on vacation")
    else:
        print(employee["name"], f"has status: {employee['status']}")
