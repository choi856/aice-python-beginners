score = float(input("Enter your AICE exam score: "))

if score >= 70:
    print("ADMISSION STATUS: ACCEPTED")
    print(f"score: {score}/100 -WELL done!")
else:
    print("ADMISSION STATUS: NOT ACCEPTED")
    print(f"Score: {score}/100 - Minimum required: 70")
