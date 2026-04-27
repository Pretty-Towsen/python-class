# a program to find the sum of odd numbers between 1 and 20 inclusive. if the sum is odd add 10 to the sum, if it is even multiply it by 2.

number = 1
sum = 0
while number <= 20:
    
    if number % 2 == 1:
        sum += number
    number += 1


print(sum)

#the sum is 100 which is an even number, therefore add 10.
if sum % 2 == 1:
    print(sum + 10)
else:
    print(sum * 2)

