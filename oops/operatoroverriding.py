'''
class Time:
    def __init__(self, h, m):
        self.h = h
        self.m = m

    def __eq__(self, other):
        return self.h == other.h and self.m == other.m

t1 = Time(10, 30)
t2 = Time(10, 30)

print(t1 == t2)
print(t1.__eq__(t2))
'''

class Time:
    def __init__(self, h, m):
        self.h = h
        self.m = m

    def __eq__(self, other):
        print("bye")
        return self.h == other.h and self.m == other.m

    def __hash__(self):
        print("hi")
        return hash((self.h, self.m))

t1 = Time(10, 30)

#print(hash(t1))
t2 = Time(10,30)
print(hash(t1)==hash(t2))
#print(hash(t2))

'''


