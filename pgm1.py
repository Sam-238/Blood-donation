age = int(input("Enter age: "))
weight = float(input("Enter weight: "))

if age >= 18 and age <= 65 and weight >= 50:
    status = "Eligible"
else:
    status = "Not Eligible"

print("Age:", age)
print("Weight in KG:", weight)
print("Eligibility status:", status)
