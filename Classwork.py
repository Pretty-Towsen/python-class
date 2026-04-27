#addition of two numbers together
score1 = input("Enter first score: ")
score2 = input("Enter second score: ")
print(f"{score1}")

##classwork
#write a programme that has the user to write temperature, if temperature is above 
#31 to 100. print hot temp, if temp is btw 20 to 30, print normal temp. if temp is between 
# zero to 19, print cold temp. otherwise abnormal temp.

temp_range = int(input("Enter your temp"))
print(temp_range)

if 20 <= temp_range <= 30:
    print("normal_temp")
elif 31 <= temp_range <= 100:
    print("hot_temp")
elif 0 <= temp_range <= 19:
    print("cold_temp")
else:
    print("abnormal_temp")



##write a program that print numbers from 10 down to 1
#1
num8 = 10
while num8 >= 1:
    print(num8)
    num8 -= 1


#use a while loop to calculate and print the sum of the first 10 natural numbers 




#write a program that repeatedly prompt the users to enter a positive number,
#  the loop should only stop when the user enter the number greater than zero

#3
while True:
    num9 = int(input("Enter a positive number:"))
    if num9 >= 0:
        print("Good day!")
        break
    else:
        print("enter a positive number")

#2
number_ = 1
total = 0
while number_ <= 10:
    total += number_
    number_ += 1
print("the sum is", total)

    