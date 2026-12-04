#Smart Electricity Bill Calculator

print("-----Smart Electricity Bill calculator----")

name=input("Enter customer name:")
units=float(input("Enter electricity units:"))

if units<0:
  print("Invalid units!")
elif units<=100:
  bill=units*3
elif units<=200:
  bill=units*5
elif units<=300:
  bill=units*7
else:
  bill=units*10

if units>=0:
  print("-----Electricity Bill-----")
  print("Customer Name:",name)
  print("Units consumed:",units)
  print("Total Bill:Rs.",bill)

  print("Thank you!")
