medical_cause=input("did you have a medical cause Y or N:")

if medical_cause == 'Y' or medical_cause =='Y' :
  print("you are allowed")
else:
  atten = int(input("enter the attendece of the student:"))
  if atten>=75: 
    print ("Allowed")
  else:
    print ("Not Allowed")
