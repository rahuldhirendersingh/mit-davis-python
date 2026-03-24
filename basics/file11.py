# variable length argument

# *args

def addition(*numbers):
    answer = 0
    for number in numbers:
        answer += number
    return answer

result = addition(10, 33, 89, 90, 83, 11)
# print(result)

def product(*numbers):
    answer = 1
    for number in numbers:
        answer *= number
    return answer

result = product(10, 33, 89, 90, 83, 11)
# print(result)

# **args

def info(**driver):
    return driver


# keyword argument
result = info(name="lando norris", team="mclaren", point="15")
# print(result['team'])


# lambda functions

addtion = lambda i,j,k : i+j+k
# print(addition(90, 34, 28))

# recursion

# factorial

def factorial(num):
    if num > 0:
        return num * factorial(num - 1)

    return 1

print(factorial(5))