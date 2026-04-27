import csv
import json


with open("student.csv", 'w', newline="") as file:
    content = csv.writer(file)
    content.writerow(["Name", "Age", "Course", "Year of Session", "level"])
    content.writerow(["Amina", 9, "LIS", 2026,"2OOLV"])
    content.writerow(["James", 22, "Computer Science", 2024, "300l"])
    content.writerow(["Bola", 23, "SLT", 2023, "100lv"])
    content.writerow(["John", 17, "Accounting", 2026, "400lv"])

    person = {
        "name": "Tosin",
        "Occupation": "Software Engineer",
        "height": 5.7,
        "Gender": "Female",
        "Is_active": True
    }

    with open("person.json", 'w') as file:
      json.dump(person, file)

    with open("person.json", 'r') as file2:
      content = json.load(file2)
      print(content)

      