scores = [85, 67, 42, 90, 55, 38]

passed = 0
failed = 0
total = 0

for score in scores:
    total += score

    if score >= 70:
        grade = "A"
    elif score >= 60:
        grade = "B"
    elif score >= 50:
        grade = "C"
    elif score >= 45:
        grade = "D"
    else:
        grade = "F"

    if score >= 50:
        passed += 1
    else:
        failed += 1

    print(f"Score: {score}, Grade: {grade}")

average = total / len (scores)

print("\nPerformance Summary")
print("Number of students passed:", passed)
print("Number of students failed:", failed)
print("Average score:", average)
