#Student scholarship eligibility checker

print("-----Student Scholarship eligibility checker----")

name=input("Enter student name:")
marks=float(input("Enter percentage:"))
income=input("Enter annual family income:")

print("select your category:")
print("1.open")
print("2.obc")
print("3.vjnt")
print("4.sc")
print("5.st")

category=int(input("Enter category no:"))

#checking eligibility

if marks>=60 & income<=250000:
  if category==1:
    print("eligible for scholarship")
  elif category==2:
    print("eligible for scholarship")
  elif category==3:
    print("eligible for scholarship")
  elif category==4:
    print("eligible for scholarship")
  elif category==5:
    print("eligible for scholarship")

  else:
    print("Invalid category")
else:
  print("Not eligible based on criteria")

print("Students name:",name)
print("Thank you!")
