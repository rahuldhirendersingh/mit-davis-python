class Student:
    def __init__(self, name, batch, afid, mobile, course, mail):
        self.name = name
        self.batch = batch
        self.afid = afid
        self.mobile = mobile
        self.course = course
        self.mail = mail
    
    def student_info(self):
        print(f"Student name: {self.name}")
        print(f"Batch code: {self.batch}")
        print(f"Student code: {self.afid}")
        print(f"Mobile no: {self.mobile}")
        print(f"Course: {self.course}")
        print(f"Mail: {self.mail}")

vivek = Student("Vivek Panwar", "ANP-D4681", "AF05109079", 8791283238, "DPBA-1", "vpnwar18@gmail.com")
abhi = Student("Abhi Raj", "ANP-D4899", "AF05104353", 6206962780, "DAVIS", "abhiraj4370@gmail.com")

# modify
# vivek.batch = "ANP-D4900"
# vivek.course = "ITPR"

# delete
# del vivek.course

# vivek.student_info()
abhi.student_info()

print(vivek.course)