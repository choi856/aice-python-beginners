class_of_2026 = ["Choicey", "Mary", "Cindy", "John", "Caleb", "Mathew"]

print("Choicey" in class_of_2026)    # True
print("fred"  in class_of_2026)      # False
print("fred" not in class_of_2026)   # True

position = class_of_2026.index("Cindy")
print(f"Cindy is at index {position}")
