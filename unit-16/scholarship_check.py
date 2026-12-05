# Scholarship requires: score >= 90 AND age <= 40
score = float(input("Score: "))
age   = int(input("Age     : "))

if score >= 90 and age <= 40:
    print("Eligible for the FUD Scholarship.")
else:
    print("Does not meet scholarship requirement.")
