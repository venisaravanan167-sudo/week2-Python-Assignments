
# JSON File Reader

import json

try:
    with open("students.json", "r") as file:
        data = json.load(file)

    print("===== STUDENT DETAILS =====")

    for student in data["students"]:
        print("----------------------")
        print("Name:", student["name"])
        print("Roll Number:", student["roll_number"])
        print("Marks:", student["marks"])

except FileNotFoundError:
    print("JSON file not found!")

except json.JSONDecodeError:
    print("Invalid JSON format!")

except Exception as e:
    print("Error:", e)
