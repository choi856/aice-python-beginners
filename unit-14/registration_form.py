full_name = input("Full_name: ").strip().title()
country   = input("Country: ").strip().title()
age       = int(input("Age     : "))
prev_gpa  = float(input("Previos GPA (0.0-4.58): "))

name = full_name
place_of_study = country
student_id = age * 100 + len(name)
gpa_percent = (prev_gpa / 4.58) * 100

if prev_gpa >= 3.0:
    status = "Admitted - Full Scholarship Eligible"
elif prev_gpa >= 2.0:
    status = "Admitted -Standard Entry"
else:
    status = "Reffered - Please contact admissions"

print(f"Student ID : FUD-{student_id}")
print(f"GPA        : {prev_gpa:.2F} / 4.58 ({gpa_percent:.1f})")
print(f"Status     : {status}")
print(f"Nigeria, my county {country}!")
print(f"Welcome to FUD. {full_name}!")
