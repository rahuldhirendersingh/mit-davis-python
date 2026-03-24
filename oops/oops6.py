class Human:
    def __init__(self, name, age, height, weight):
        self.name = name
        self.age = age
        self.height = height
        self.weight = weight
    
    def human_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Height: {self.height}")
        print(f"Weight: {self.weight}")

class Student(Human):
    def __init__(self, name, age, height, weight, afid, course):
        Human.__init__(self, name, age, height, weight)
        self.afid = afid
        self.course = course
    
    def info(self):
        self.human_info()
        print(f"AF id: {self.afid}")
        print(f"Course: {self.course}")

class Employee(Human):
    def __init__(self, name, age, height, weight, empCode, empSalary):
        Human.__init__(self, name, age, height, weight)
        self.empCode = empCode
        self.empSalary = empSalary

    def info(self):
        self.human_info()
        print(f"Emp Code: {self.empCode}")
        print(f"Emp Salary: {self.empSalary}")

stu1 = Student("Max", 27, "5'11ft", "84.34kg", "AF05109079", "DPBA-1")

emp1 = Employee("Lewis", 41, "5'10ft", "93.7kg", "MEP2303", 65000000)
emp2 = Employee("Charles", 27, "5'9ft", "69.3kg", "MEP2393", 30000000)
emp1.info()
stu1.info()