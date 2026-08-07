import threading
import time

def task():
    while True:
        print("Daemon thread is running...")
        time.sleep(1)

t = threading.Thread(target=task)
t.daemon = True      # Set as daemon
t.start()

print("Main thread starts")
time.sleep(3)
print("Main thread ends")