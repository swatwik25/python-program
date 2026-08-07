'''from threading import Thread

class MyThread(Thread):
    def run(self):          # Correct method name
        for i in range(5):
            print("hello")

t = MyThread()
t.start()

for i in range(5):
    print("bye")'''
import threading
class MyThread(threading.Thread):
    def run(self):
        print("hi",threading.current_thread().name)
threading.current_thread().name="sita"
t=MyThread()
t.name="ram"
t.start()
print("bye",threading.current_thread().name)



