# list: [] -> ordered, indexing, duplicates, mutable.
# data1 = [10, "Akash", 10, 33.5, 90, 4 + 9j]
# data2 = data1.copy()
# print(data1)
# # print(data1[6])
# print(type(data1)) # printing type of data1

# data1[1] = "Rohan"
# print(data1)

# print(id(data1))
# print(id(data2))
# data1[3] = 55.75

# data1.append(113)
# data1.extend([13,14,17])
# data1.insert(3, 118)

# data1.pop()
# data1.pop(1)
# data1.remove(10)
# print(data1)
# print(data2)

# tuple: [] -> ordered, indexing, duplicates, imutable.

# data2 = (10, "Akash", 10, 33.5, 90, 4 + 9j)
# print(data2)
# print(data2[1])

# # data2[1] = 101
# print(data2.count(10))
# print(data2.index("Akash"))
# set: {} -> unordered, indexing not allowed, duplicates not allowed, partially mutable.

# data3 = {10, "Akash", 10, 33.5, 90, 4 + 9j}
# print(data3)
# # print(data3[1])
# data3[1] = "Vinay"
# print(type(data3))

# dict: used to store data in key value pair.

# student = {104:"chhavi", 107:"sakshi", 111:"tushar"}
# print(student)
# # print(type(student))
# print(student[104])
# print(student.keys())
# print(student.values())
# print(student.items())


# range:

# a = range(10)
# print(a)
# print(list(a))

# a = range(10, 30)
# print(a)
# print(list(a))

# a = range(10, 30, 3)
# print(a)
# print(list(a))

a = range(30, 10, -1)
print(a)
print(list(a))