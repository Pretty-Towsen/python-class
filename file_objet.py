#print("......working with file.......")
file = open("text.txt", 'w')
file.write("python is a good programming language.")
file.close

file1 = open('text.txt', 'r')
print(file1.read())
file1.close()

student = ["Ade\n", "Alice\n", "James\n", "Bola\n", "John\n"]
student_file = open("student_name..txt", "w")
student_file.writelines(student)
student_file.close()

with open("text.txt", 'a') as file3:
    file3.write("\nIt's has a large community")

text_lines = [
    "python is a good programming language",
    "It's easy to learn",
    "It's know for its simplicity",
    "It's versatile",
    "It's has a large community",
    "I like python programming language"
]

with open("python_docs.txt", "w") as file4:
    line = []
    for statement in text_lines:
     line.append(statement + "\n")

    file4.writelines(line)

