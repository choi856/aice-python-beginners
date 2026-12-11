cohort = []    # Start with an empty list

cohort.append("Choicey Osaro")
cohort.append("Nigeria")
cohort.append("Kano city")
cohort.append("Aice community")
print(cohort)
print(f"Cohort size: {len(cohort)}")

# Insert "Aice student of 2026" at position 4 (last place)
cohort.insert(4, "Aice student of 2026")
print(cohort)

served = cohort.pop(4)
print(f"Now serving: {served}")
print(f"Cohort     : {cohort}")

last = cohort.pop()
print(f"Last removed: {last}")
