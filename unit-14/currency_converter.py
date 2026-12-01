NGN_TO_USD = 0.07853
NGN_TO_YAN = 0.086

amount = float(input("Enter amount in Naria (NGN): "))

usd = amount * NGN_TO_USD
yan = amount * NGN_TO_YAN

print(f"NGN {amount:,.2f} is equal to:")
print(f"USD ${usd:,.2f}")
print(f"YAN {yan:,.2f}")
