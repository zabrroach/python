height = float(input("enter your height in cm:"))
weight = float(input("enter your weight in kg:"))

BMI= weight / (height/100)**2

print("Your BMI is",BMI)

if BMI<=18.4:
  print(" you are under weight.")
elif BMI<=24.9:
  print("you are healthy.")
elif BMI<=29.9:
  print("you are over weight.")
elif BMI<=34.9:
  print("you are savearly over weight.")
elif BMI<=39.9:
  print("you are obease.")
else:
  print("you are saverly obease.")




