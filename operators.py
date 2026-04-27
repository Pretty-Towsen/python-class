#Arithmetric operator
num1 = 10
num2 = 5

total = num1 + num2
print("Addition of num1 + num2 is", total)

total = num1 - num2
print("Subtraction of num1 - num2 is", total)

total = num1 / num2
print("Division of num1 / num2 is", total)

total = num1 * num2
print("Multiplication of num1 * num2 is", total)

total = num1 ** num2
print("Exponential of num1** num2 is", total)

total = num1 % num2
print("Modulus of num1 % num2 is", total)

total = num1 // num2
print("Floor division of num1 // num2 is", total)

#comparison operators
print(num2 < num1)
print(num1 > num2)
print(num2 <= num2)
print(num2 >= num2)
print(num1 != num1)
print(num1 == num2)

#Logical operators
print('logical operators')
print((-6 > -24) and (10 > 5))
print((7 < 14) and (30 > 20))
print((-30 > 1) or (10 >= 5))
print((40 >= 20) or (50 < 90))
print(not (40 > 20))

age = 18
print((age > 20) and (age < 30))
print((age <= 12) or (age >=20))

#membership operators
fruits = ('apple', 'mango', 'banana', 'pawpaw')
print('orange' in fruits)
print('orange' in fruits)
print('guava' not in fruits)
print('pawpaw' not in fruits)

#Bitwise operators
print(5 & 3)
print(10 & 4)
print(3 & 2)
print(6 & 4)
print(10 | 5)
print(10 | 4)
print(6 | 3)
print(10 ^ 6)
print(~5)
print(~7)
print(3 << 3)
print(4 << 2)
print(5 >> 1)
print(5 >> 2)

#tenary operator
age = 20
condition = "Adult" if age >= 18 else "Minor"
print(condition)

score = 70
score_condition = "Grade A" if score > 70 else "Grade B"
print(score_condition)

#assignment operators
x = 3
y = 2

x = 3
x += y

print(x)

x -= y
print(x)

x *= y
print(x)

x /= y
print(x)

x %= y
print(x)

x //= y
print(x)

x **= y
print(x)

#working with string
text = "python is a good programming language"

print(text[6])
print(text[15])
print(text[30])
print(text[-10])

#text2
text2 = "python"

print(text2[0:5])
print(text2[0:5:2])  

print(text[0:10:3])

text3 = "she is beautiful"
print(text3.upper())
print(text3.lower())
print(text3.strip())
print(text3.title())

text4 = "social media"

print(text4.capitalize())

print(text3.replace("beautiful", "loyal"))
print(text3.find("s"))

#concatenation
text4 = "Hello"
text5 = "World"

text6 = text4 + " " + text5
print(text6)

#repition
print("Hi " * 3)

#string formatting
name = "Ademola"
age = 18

info = "My name is {}, I'm {} years old".format(name, age)

print(info)

info2 = f"My name is {name}, I'm {age} years old"
print(info2)

#length function
text_6 = "python is good"
print(len(text_6))

text8 = "python is a good programming language"
print(text8[0:10:3])

#working with input
name = input("Enter your name:")
print(f"Hello {name}")

age = input("Enter your age: ")
print(type(age))

#type casting
num = 10
print(type(num))
text = str(num)
text = (type(text))

age1 = "20"
print(type(age1))
num1 = int(age1)
print(type(num1))

age2 = input("Enter your age: ")
age3 = int(age2)
print(age3 + 5)

price = float(input("Enter price: "))
print(price * 2)

#convert Boolean value
print(bool(1))
print(bool(0))
print(bool(""))
print(bool("Hi"))
print(bool(None))

#correction to classwork
num1 = int(input("Enter your first num: "))
num2 = int(input("Enter the second name: "))
print(f"Sum is: {num1 + num2}")  

#number2
name = input("Enter your name: ")
age = int(input("Enter your age: "))
          
print(f"Welcome {name}, you will be {age + 1} next year")


# a program to find the sum of odd numbers between 1 and 20 inclusive. if the sum is odd add 10 to the sum, if it is even multiply it by 2.

number = 1
sum = 0
while number <= 20:
    sum += number
    if number % 2 == 20:
        print(number)
        number += 1
    