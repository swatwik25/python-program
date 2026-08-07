from threading import Thread
import time
class MyDaemon(Thread):
    def run(self):
        while True:
            print("Daemon thread is running...")
            
d = MyDaemon()
d.daemon = True      
d.start()
count = 1
while count <= 5:
    print("Main thread:", count)
    #time.sleep(2)
    count+=1
print("Main thread finished.")