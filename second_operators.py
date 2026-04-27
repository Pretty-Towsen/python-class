#list indexing
fruits = ["apple", "guava", "watermelon", "grape"]

print(fruits[1])
print(fruits[-2])
print(fruits[3])

#list slicing
numbers = [10, 20, 30, 40, 50, 60]

print(numbers[0:4])
print(numbers[:5])
print(numbers[-5:-1])
print(numbers[0:9])
print(numbers[-1:-5])
print(numbers[5:1])

fruits.append("cherry")
fruits.pop(2)
fruits.insert(1, "banana")
fruits.remove("cherry")
fruits.index("banana")

print(fruits)

numbers1 = [50, 20, 10, 5, 15, 11, 45]
numbers1.sort()

print(numbers1)
numbers1.reverse()
print(numbers1)

#working with tuple
colours = ("blue", "red", "green", "yellow")

print(colours[2])

print(colours[1:4])
