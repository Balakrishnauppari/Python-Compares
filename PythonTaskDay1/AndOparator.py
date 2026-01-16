## AND operator Both condition should be true otherwise false
number = 6
if number % 2 == 0 and number % 3 == 0:
    print("The number is divisible by 2 and 3")
else:
    print("The number is not divisible by 2 and 3")


## OR operator One condition should be true otherwise false
name = "Ravi"
if name == "Ravi" or name == "Chandu":
    print("True")
else:
    print("False")


## NOT operator True to false and false to true
number = 16 
if not number % 2 == 0:
    print("The number is odd")
else:
    print("The number is even")