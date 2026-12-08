# iterating over list of names in AICE community Group A
Aice_names = ["Amaka", "Maryanne", "Esther", "Jacob"]

for Groups in Aice_names:
    print(f"AICE has 4 names in {Groups}.")

print(f"Total names: {len(Aice_names)}")

# iterating over list of african countries in AICE community Group A
Aice_african_hubs = ["Abuja", "Nairobi", "kagoli", "capetown"]

for city in Aice_african_hubs:
    print(f"AICE student from different {city}.")
    
print(f"Total hubs: {len(Aice_african_hubs)}")

# iterating over lists of favourite colors in AICE community Group A 
Aice_colors = ["White", "Yellow", "Blue", "Black"]

for Groups in Aice_colors:
    print(f"AICE students has favourite colors in {Groups}.")

print(f"Total colors: {len(Aice_colors)}")

# iterating over list of fruits in AICE community Group A 
Aice_fruits = ["Mango", "Pawpaw", "Stawberry", "Grapes"]

for Groups in Aice_fruits:
    print(f"AICE students has favourite fruits in {Groups}")

print(f"Total fruits: {len(Aice_fruits)}")

#iterating over list of AICE Group A scores
scores = [64, 90, 20, 50]
total = 0

for score in scores:
    total += score

average = total / len(scores)
print(f"Total marks : {total}")
print(f"Average     : {average:.2f}")
