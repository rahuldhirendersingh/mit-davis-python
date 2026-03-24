# conditional statements

# name = input("what is your name? ")
# print("User is: " + name)

# num = eval(input("Enter a number here? "))
# print(type(num), num)


#  check if user is a valid voter

age = eval(input("What is your age? "))

if age >= 18:
    isEducated = input("Have you completed your education: (Y/N)")
    if isEducated.lower() == "y":
        print("You can vote.")
    elif isEducated.lower() == "n":
        print("You cannot vote")
    else:
        print("Hatt")
else:
    print("You cannot vote.")