age = int(input("Enter age: "))
weight = float(input("Enter weight: "))
blood_group = input("Enter blood group:")
contact = int(input("Enter contact number:")

if age >= 18 and age <= 65 and weight >= 50:
    status = "Eligible"
else:
    status = "Not Eligible"

print("Age:", age)
print("Weight in KG:", weight)
print("Blood Group:", blood_group)
print("Eligibility status:", status)
print("Contact Number:", contact)
