# Q1. Voting eligibility question 
print("Agam Gupta")
print("Class : CSE - 5TH A & Roll No: 0863CS241017")
print("--------------------------------")
print("Output:")
age = int(input("Enter age: "))
if age >=18:
    print("eligible to vote")
    if age >=60:
        print("senior citizen then eligiblee to vote")
    else:
        print("not senior citizen but eligibe to vote")
elif age <18 and age >=0:
    print("not eligiblee to vote")
else:
    print("Invalid age")