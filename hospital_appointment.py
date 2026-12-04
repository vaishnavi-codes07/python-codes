#Hospital Appointment System

print("------Hospital Appointment System-----")

name=input("Enter patients name :")
age=int(input("Enter patients age:"))

print("select appointment category:")
print("1.Routine checkup")
print("2.General consultation")
print("3.Follow-up visit")

choice=int(input("Enter your choice code(1-3)"))

if choice==1:
  print("Appointment priority :normal")
  print("Book a regular appointment")

elif choice==2:
  print("Appointment priority: Standard")
  print("consultation appointment required")

elif choice==3:
  print("Appointment priority=Follow-up")
  print("Schedule a follow-up appointment")

else:
  print("Invalid choice!")

print("patient name:",name)
print("patient age:",age)
print("Thank you!")
