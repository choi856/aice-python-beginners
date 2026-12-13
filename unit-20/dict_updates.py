family = {
    "name"             : "Osaro otas",
    "state_of_origin"  : "Edo state",
}

print(f"Before: {family}")

# Adding new keys
family["city"]           = "Kano"
family["years_living"]   = 15

# Updating exisiting key 
family["years_living"] = 20      # Update from 15 to 20

print(f"After : {family}")

# .pop() - remove by key and return the value
city =  family.pop("city")
print(f"City removed: {city}")
print(f"Family      : {family}")

if "years_living" in family:
    print(f"Years_Living: {family["years_living"]}")
else:
    print("Years_Living not recorded.")
