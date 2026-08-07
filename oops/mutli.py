'''import threading
def disp():
    for i in range(5):
        print("hello")
def show():
    for i in range(5):
        print("bye")
t1=threading.Thread(target=disp)
t2=threading.Thread(target=show)
t1.start()
t2.start()'''
'''



import threading
def disp():
    for i in range(5):
        print("hello")
def show():
    for i in range(5):
        print("bye")
def main():
    t1=threading.Thread(target=disp)
    t2=threading.Thread(target=show)
    t1.start()
    t2.start()
    for i in range(5):
        print("ok")
main()

import threading

class MyThread(threading.Thread):
    def run(self):          # Correct method name
        for i in range(5):
            print("hello")
t = MyThread()
t.start()
for i in range(5):
    print("bye")
    '''










import threading
def disp():
    for i in range(5):
        print("hello")
def show():
    for i in range(5):
        print("bye")
def main():
    t1=threading.Thread(target=disp)
    t2=threading.Thread(target=show)
    t1.start()
    t2.start()
    for i in range(5):
        print("ok")
main()