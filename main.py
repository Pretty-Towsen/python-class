 #Numbers data
num = 20
price = 100.50
comp_num = 3 + 4j

print(type(num))
print(type(price))
print(type(comp_num))

#Text data
text = "python is a good programming" 
text_num = '500.50'
text_2 = "I' am currently learning python"
text_3 = 'I like python programing'

print(type(text))
print(type(text_num))
print(type(text_2))
print(type(text_3))

#Boolean data
is_present = True
is_student = False

print(type(is_present))
print(type(is_student))

#collective data
lst = ['mango', 'banana', 10, 50.05, True, 3 + 4j]

lst.append("watermelon")
lst.remove("mango")
lst.pop(3)

print(type(lst))
print(lst)

#tuple data
tup = (10, "mango", 40, 20.25, "banana", True)

print(type(tup))
print(tup.count('mango'))
print(tup.index(20.25))
print(tup)

#set data
_set = {"mango", 20, 30.50, "cherry", "mango", True, 3 + 4j}

print(type(_set))
_set.add("banana")
_set.remove("cherry")
print(_set)

#dictionary data
student_info = {
    "name": "Ade",
    'Age': 20,
    "height": 5.0,
    "gender": "male",
    "level": "200lv"
}

print(type(student_info))
student_info.update (name = 'James')
student_info.update (department = "Computer Science")
print(student_info.keys())
print(student_info.values())
print(student_info)

#None data
result = None

print(type(result))

result = 10 + 5

print(result)


#list slicing
bank = ["access", "Eco", "Union", "First", "Opay", "Palmpay"]

bank.append("first")
bank.pop(4)
bank.insert(2,"polaris")
bank.index("union")

print(bank)