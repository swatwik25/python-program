class Time:
    def __init__(self, h, m):
        self.h = h
        self.m = m

    def __eq__(self, other):
        print("__eq__ called")
        return self.h == other.h and self.m == other.m

    def __hash__(self):
        print("__hash__ called")
        return hash((self.h, self.m))
t1 = Time(10, 30)
t2 = Time(10, 30)
print("ok")
s = set()
s.add(t1)
print("bye")
s.add(t2)
t3=Time(10,30)
s.add(t3)
print(s)