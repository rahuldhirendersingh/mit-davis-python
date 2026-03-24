class A:
    x = 10

class B:
    y = 20

class C(A, B):
    z = 30


a = A()
b = B()
c = C()

# print(c.x, c.y, c.z)
