project = {
    "name"       : "Aice community october project",
    "students"   : 41,
    "class"      : "Class A",
    "country"    : "Nigeria",
    "passmark"   : 50.0,
}

print(f"{project["name"]} from {project["class"]}")
print(f"Passmark: {project["passmark"]:.2f}")

print(project.get("gpa", "Not set"))     # Not set
