nigeria_hubs = {
    "Lagos": "Ikeja",
    "FCT"  : "Abuja",
    "Edo"  : "Benin city",
    "Imo"  : "Owerri",
    "ogun" : "Abokuta",
}

# Iterating over keys
for state in nigeria_hubs.keys():
    print(f" {state}")

# Iterating over values
for capital in nigeria_hubs.values():
    print(f" {capital}")

# Iterating over keys value pairs 
for state, capital in nigeria_hubs.items():
    print(f" {state:<12} -> {capital}")
