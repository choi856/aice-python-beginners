# Choice multi-university Directory
universities = {
       "Kano": {
           "country" : "Nigeria",
           "student" : "Godwin Alfred",   
           "course"  : "Political Science",
           "students_count" : 45
        },
       "Kagoli": {
           "country" : "Rwanda",
           "student" : "Erasme Kamikazi",
           "course"  : "Data Analysis",
           "students_count" : 50
        },
       "Cape_town": {
           "country" : "South Africa",
           "student" : "Lesesa Malele",
           "course"  : "Ethical Hacking",
           "students_count" : 23
        },
}
# Generating university report

total_students = 0

for university, info in universities.items():
    print(f"{university}, {info['country']}: " f"{info['student']} studies {info['course']}: "
          f"({info['students_count']} students)")
           
    total_students += info["students_count"]

print(f"Total students across all universities: {total_students}")
