
def add(*numbers):
    total = 0
    for number in numbers:
        total += number
    return total

def product(*numbers):
    answer = 1
    for number in numbers:
        answer *= number
    return answer

if __name__ == '__main__':
    print(add(348,28934,2398))
    print(product(348,284,238))

# import app