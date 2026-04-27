#control struture
age = 20

if age >= 18:
    print("Adult")

age = 15
if age >= 18:
    print("You are an Adult")

number = 5

if number % 2 == 1:
    print ("Odd")
else:
    print("Even")

number1 = 20
if number1 % 2== 1:
    print("Odd")
else:
    print("Even")

score = 76
if 70 <= score <= 100:
    print("Grade A")
elif 60 <= score <= 69:
    print("Grade B")
elif 50 <= score <= 59:
    print("Grade C")
elif 40 <= score <= 49:
    print("Grade E")
else:
    print("Grade F")

#classwork
#write a programme that has the user to write temperature, if temperature is above 
#31 to 100. print hot temp, if temp is btw 20 to 30, print normal temp. if temp is between 
# zero to 19, print cold temp. otherwise abnormal temp.


temp_range = int(input("enter your temp:"))
print(temp_range)

if 20 <= temp_range <= 30:
    print("normal_temp")
elif 31 <= temp_range <= 100:
    print("hot_temp")
elif 0 <= temp_range <= 19:
    print("cold_temp")
else:
    print("abnormal_temp")


#Control structure 2

print(".....Control structure 2......")
counter = 0
while counter <= 5:
    print(counter)
    counter +=1

print("Looping is finished...")

num = 0
while num <= 20:
    if num % 2 == 0:
        print(num)
    num += 1

print("End of program...")

num1 = 1
while num1 <= 10:
    if num1 == 7:
        #print(f"skipping value of {num1}")
        num1 += 1
        continue
    print(num1)
    num1 += 1

score = 1
while score <= 10:
    if score == 3:
        score += 1
        continue
    print(score)
    score += 1


print("working with break")
score1 = 1
while score1 <= 20:
    if score1 == 10:
        break
    print(score1)
    score1 += 1

while True:
    number = int(input("Enter 0 to break program:"))
    if number == 0:
        print("Good bye!")
        break

#for loop

fruits = ["apple", "banana", "mango"]
for fruit in fruits:
    print(fruit)

texts = "PYTHON"

for text in texts:
        print(text)

for num in range (8):
    print(num)

for num in range(2, 10):
    print(num)

numbers = (10, 20, 30, 40, 50)
total = 0

for num in numbers:
    total += num
print(f"total: {total}")

print("list comprehension")

#list comprehension
square = []

for i in range(1, 7):
    square.append(i**2)
print(square) 

#the short form
square1 = [i**2 for i in range(1, 7)]
print(square1)

test = [i**2 for i in range(1, 20) if i % 2 == 0]
print(test)

##working with dictionary
student = {
    "name": "Tosin",
    "age": 19,
    "gender": "female",
    "height": 6.5,
    "is_active": True
}

print(student)

#performing access on dictionary list
print(student['name'])

car = {
  "model": ["Camry", "Accura", "GLK"],
  "year": [2022, 2015, 2023],
  "make": ["Toyota", "Honda", "Mercedes"],
  "transmission": ["Automation", "Manual", "Automatic"]
}

print(car["model"][2])

print(car["make"][0])

#CRUD operation
person = {}

#create operation
person["name"] = ["Ade", "James", "Tosin"]
person['age'] = [8, 19, 20]
person['gender'] = ['Male', 'Male', 'Female']

print(person)

print(person["age"])


#read operation
print(person["name"][2])
print(person.get('name')[1])
print(person["gender"][1])

#update operation
person["age"][0] = 20
person["name"][0] = "Ademola"

#delete operation
del person["age"][0]        
person.pop("gender")
del person["age"]

print(person)

#looping through key
for key in student:
    print(key)

 #looping through values
for key, value in student. items():
    print(f"{key} : {value}")
    
#dictionary comprehension
cube = {i: i**3 for i in range(1, 20)}
print(cube)
