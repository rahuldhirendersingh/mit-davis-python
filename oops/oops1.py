class Human:
    name = ""
    age = 0
    height = 0.0

    def run(self):
        print(f"{self.name} is running")

obj1 = Human()
obj1.name = "Akash mahto"
obj1.age = 29
obj1.height = 5.11
print(obj1.name)
print(obj1.age)
print(obj1.height)

obj2 = Human()
obj2.name = "Mahesh"
obj2.age = 35
obj2.height = 6.1

print(obj2.name)
print(obj2.age)
print(obj2.height)

Human.run(obj2)