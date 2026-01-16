## if name is polidrome or not checking opposite name direction is equal to actual name 
name = "MADAM"

if name == name[::-1]:
    print("name is Polidrome")
else:
    print("name is not Polidrome")


# second method 
result = name == name[::-1]
print(result)    