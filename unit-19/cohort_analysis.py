# AICE Cohort Analysis
students = [
    {"name": "Choicey osaro",     "score": 90},
    {"name": "Maryann john",      "score": 70},
    {"name": "Mercy kenneth",     "score": 60},
    {"name": "Emeka zion",        "score": 75},
    {"name": "Kayode ayo",        "score": 30},
]

total   = 0
passed  = 0
highest = {"name": "", "score": 0}

for student in students:
    name   = student["name"]
    score  = student["score"]
    total  += score 

    grade = "Pass" if score >= 50 else "fail"
    if score >= 50:
        passed += 1
    if score > highest["score"]:
        highest = student

    print(f"{name:<22} | {score:>3} | {grade}")

average = total / len(students)
failed = len(students) - passed

print(f"Passed : {passed}")
print(f"Failed : {failed}")
print(f"Average: {average:.2f}")
print(f"Top    : {highest["name"]} ({highest["score"]})")

sorted_copy = sorted(name)

print(f"Name    : {name}")          # Unchanged
print(f"Sorted  : {sorted_copy}")   # New sorted list
