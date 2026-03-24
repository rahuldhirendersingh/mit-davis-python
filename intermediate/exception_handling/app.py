n = 5
try:
    print(n / 2)
except ZeroDivisionError:
    print("You cannot divide any no by 0.")
except NameError:
    print("Variable you're trying to use does'nt exist.")
except:
    print("Something went wrong")
else:
    print("Code ran without any error.")
finally:
    print("Program finished!!!")

print("hello")