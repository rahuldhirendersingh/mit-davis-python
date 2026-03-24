# print hello world 20 times.


# i = 1
# while i <= 20:
#     print("Hello World", i)
#     i = i + 1


# print the table of a number given by the user.

# number = eval(input('Enter a number here: '))


# i = 1
# while i <= 10:
#     print(f"{number} x {i} = {number * i}")
#     i += 1 # i=i+1


# print allthe even no bt i to j

i = eval(input("enter the start: "))
j = eval(input("enter the end? "))

if i < j:
    while i <= j:
        if i % 2 != 0:
            print(i)
        i += 1
else:
    while i >= j:
        if i % 2 != 0:
            print(i)
        i -= 1

 