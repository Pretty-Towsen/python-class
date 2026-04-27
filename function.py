#working with function
def greet():
    print("Hello, Welcome to python")



def say_greeting():
    print("Hello John")

say_greeting()

def greeting():
    name = "James"
    return f"Hello {name}"

print(greeting())

def add_number(num1, num2):
    add = num1 + num2
    return add

print(add_number(10, 20))

def test_greet():
    print("Welcome to OIC HUB")
    #there is 10 lines of code under it

#block of code
test_greet()

#block of code
test_greet()

#block of code
test_greet()

#block of code
test_greet()

#block of code
test_greet()


#working with simple calculator
def add(a, b):
    return a + b

def substract(a, b):
    return a - b

def division(a, b):
  if b == 0:
      return "You cant use '0' to divide number"
  else:
      return a/b

def multiply(a, b):
    return a * b

print("SIMPLE CALCULATOR")

def main():
    while True:
        print("------Simple Calculator------")
        print("1. For Addition")
        print("2. For Subtraction")
        print("3. For Division")
        print("4. For Multiplication")
        print("Type 'q' to exit the program") 

        choice = input("Enter your calculation choice: ")
        if choice in ['1', '2', '3', '4']:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

        if choice == "1":
            print(f"The addition for '{num1}' and '{num2}' is", add(num1, num2))
        elif choice == "2":
            print(f"The subtraction for '{num1}' and '{num2}' is", substract(num1, num2))
        elif choice == "3":
            print(f"The division for '{num1}' and '{num2}' is", division(num1, num2))
        elif choice == "4":
            print(f"The multiplication for '{num1}' and '{num2}' is", multiply(num1, num2))
        elif choice == 'q':
            print("Good bye")
            break
        else:
            print("Invalid choice")
main()

           

