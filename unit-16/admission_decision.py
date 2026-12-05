name = input("FULL name: ").strip().title()
age  = int(input("Age: "))
cgpa = float(input("Previous CGPA (0.0-4.12): "))
has_laptop = input("Do you own a laptop? (yes/no): ").strip().lower()

age_eligible = age >= 18
cgpa_eligible = cgpa >= 3.0
has_device    = has_laptop == "yes"

# Ternary eligibity requirements
age_status = "Eligible" if age_eligible else "Not Eligible"

if not age_eligible:
    decision = "DECLINED!"
    reason   = "Applicant must be at least 18 years old."
elif not cgpa_eligible:
    decision = "DECLINED!"
    reason = "Minimum CGPA of 3.0 required."
elif cgpa >= 4.5 and age_eligible:
    decision = "ADMITTED - SCHOLARSHIP TRACT"
    reason ="Exceptional academic record."
elif cgpa >= 3.5 and has_device:
    decision = "ADMITTED - STANDARD TRACK"
    reason   = "Meets all standard entry requirements."
else:
    decision = "WAITLISTED"
    reason = "Further review required."

print(f"DECISION : {decision}")
print(f"REASON : {reason}")
