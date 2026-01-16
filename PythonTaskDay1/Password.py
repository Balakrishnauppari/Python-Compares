## password checking 

password = "shiva@123"
if password == "shiva@123":
    print("Password is correct")
else:
    print("Password is incorrect")


password = int(input("Enter your password: "))
password = len(password)

if password >= 8:
    print("Password is strong")
else:
    print("Password is weak")