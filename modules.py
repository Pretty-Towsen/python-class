"""

import add_operation
import math
from math import sqrt, factorial
import random as rand
import datetime

num1  = 5
num2 = 3

result = add_operation.add(num1, num2)

print (result)

print(math.sqrt(25))
print(math.factorial(5))
print(math.pi)
print(math.cos(20))

#working with from
print("working with from")
print(sqrt(3))
print(factorial(7))

#working with rand
rand_num = rand.randint(0, 1000)
print(rand_num)

fruits = ["mango", "apple", "cherry", "banana"]
print(f"I like {rand.choice(fruits)}")

rand.shuffle(fruits)
print(fruits)

print(datetime.date.today())
print(datetime.datetime.today())

#working with error handling
print(".......working with errors......")

try:
    
    print(10/10)
except ZeroDivisionError  as e:
    print(f"An error occured: {e}")


try:
    print(10/0)
except Exception as e:
    print(f"An error occured: {e}")

try:
    num1 = int(input("Enter first number:"))
    num2 = int(input("Enter second number :"))
    result =  num1 / num2
    print(result)
except Exception as e:
    print(f"An error occured: {e}")

try:
    num1 = int(input("Enter first number:"))
    num2 = int(input("Enter second number :"))
    result =  num1 / num2
    print(result)
except ValueError:
    print(f"An error occured: please enter valid number")
except ZeroDivisionError:
    print(f"An error occured: you can't divide by zero")
else:
    print(f"Result: {result}")
finally:
    print("Program run completed")   

def check_age(age):
    if age < 18:
        raise Exception("Access denied: You are not eligible to vote")
    else:
        return "Access granted: You are eligible to vote!"
    
try:
     user_age = int(input("Enter your age: "))
     print(check_age(user_age))
except Exception as e:
    print(e)
"""

#write a program tat raises an error if the user enters negative number using try and except error:


# def check_num(number):
#     if number < 0:
#         raise Exception("Not allowed: You enter negative number")
#     else:
#         return "Allowed: You entered positive number!"
    
# try:
#      user_score = int(input("Enter any number: "))
#      print(check_num(user_score))
# except Exception as e:
#     print(e)

# #2 write a program that uses else, finally keywords with the try and except block
# try:
#      numb1 = (int(input("Enter the first number: ")))
#      numb2 = (int(input("Enter the second number: ")))
#      result = numb1 * numb2
#      print(result)
# except ValueError:
#      print(f"An error occured: enter a positive number")
# else:
#     print(f"Result: {result}")
# finally:
#     print("Program has finished")    
     

#working with file


file1 = open('text.txt', 'r')
print(file1.read())
file1.close()


