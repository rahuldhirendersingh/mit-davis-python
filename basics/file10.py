# define a function
# def greet(name):
#     print(f"Hello {name}")
#     print("How are you?")

# calling the function
# greet("Akash")
# greet("Subodh")
# greet("Jaiprakash")


# def add(i, j, k):
#     print(i + j + k)

# add(10, 20, 30)


# return keyword

# def add(i, j, k):
#     return i + j + k

# # positional argument
# result = add(10, 20, 30)
# print(result)


def user(fname, lname, age, course="NA"):
    print(f"Name: {fname} {lname}")
    print(f"Age: {age}")
    print(f"Enrolled in: {course}")


# positional argument
user("Lewis", "Hamilton", 41, "Automobile")

# keyword argument
user(age=41, fname="Lewis", lname="Hamilton", course="Automobile")

# default argument
user("Lando", "Norris", 25, "Automobile")