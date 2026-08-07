multthreading
_


multitasking(swatwik)
__
executing multiple task simultansouly is called as multtasking.

it is of 2 types
(1)process based multitasking
(2)thread based multitasking

(1)process based multitasking
when program runs called as process.
executing multiple independent program simultamously is called as pocess based multtasking.
example:
writing python program for idle.
online class zoom
downloading file

(2)Thread base multitasking
__
A thread is flow of execution in a program.
single flow of execution means single threaded.

multiple flow if execution  means  multithreaded.
executing multiple independent parts of the same program is called as multthreading.

example:
ms word

spellchecker
auto capitalization


How to create thread
_

To create thread we have input module threading.
The threading module contains a class Thread() by the help this thread class we can create thread
we can create thread program 2 way
(1)without using class
(2)using class


without thread  (single thread)
__________
def disp():
    for i in range(5):
        print("hello")
def show():
    for i in range(5):
        print("bye")
disp()
show()

o/p:
C:\Users\HP\Desktop>py 1.py
hello
hello
hello
hello
hello
bye
bye
bye
bye
bye

using thread
_


import threading
def disp():
    for i in range(5):
        print("hello")
def show():
    for i in range(5):
        print("bye")
t1=threading.Thread(target=disp)
t2=threading.Thread(target=show)
t1.start()
t2.start()


o/p:
C:\Users\HP\Desktop>py 1.py
hello
hello
hello
bye
hello
bye
hello
bye
bye
bye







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




using class 
__

import threading
class Test:
    def disp(self):
        for i in range(5):
            print("hello")
    def show(self):
        for i in range(5):
            print("bye")
t=Test()
t1=threading.Thread(target=t.disp)
t2=threading.Thread(target=t.show)
t1.start()
t2.start()

o/p:
C:\Users\HP\Desktop>py 1.py
hello
hello
hello
bye
bye
hello
bye
hello
bye
bye

By using thread class concept(inhertiance)
_

if we want to create thread  then our class must be child of Thread class.

Thread class contains two important method.
(1)run()
(2)start()

(1)run():
it is used defined the logic of thread.(child thread)
(2)start():
it is makes a thread for execution and calls run()

we can override only two methods of thread class
run() and init()

import threading
class MyThread(threading.Thread):
    def run(self):
        for i in range(5):
            print("hello")
t=MyThread()
t.start()
for i in range(5):
    print("bye")















multthread same task
___
import threading
class MyThread(threading.Thread):
    def run(self):
        for i in range(5):
            print("hello")
t=MyThread()
t.start()
t1=MyThread()
t1.start()


different task for multi thread
____
import threading
class MyThread1(threading.Thread):
    def run(self):
        for i in range(5):
            print("hello")
class MyThread2(threading.Thread):
    def run(self):
        for i in range(5):
            print("bye")
t1=MyThread1()
t2=MyThread2()
t1.start()
t2.start()

C:\Users\HP\Desktop\java basic\firstclass>py demo.py
hello
hello
bye
bye
bye
hello
bye
hello
bye
hello


single task mult thread
___
import threading
class MyThread1(threading.Thread):
    def run(self):
        for i in range(5):
            print("hello")
t1=MyThread1()
t2=MyThread1()
t1.start()
t2.start()

o/p:
C:\Users\HP\Desktop\java basic\firstclass>py demo.py
hello
hello
hello
hello
hello
hello
hello
hello
hello
hello








import threading
class MyThread(threading.Thread):
    def run(self):
        for i in range(5):
            print("child thread")
t=MyThread()
t.start()
for i in range(5):
    print("main thread")

o/p:
C:\Users\HP\Desktop>py 1.py
child thread
main thread
child thread
main thread
child thread
main thread
child thread
main thread
child thread
main thread

How to know current thread name
___
import threading
class MyThread(threading.Thread):
    def run(self):
        print("hi",threading.current_thread())
t=MyThread()
t.start()
print("bye",threading.current_thread())

o/p:
C:\Users\HP\Desktop>py 1.py
hi <MyThread(Thread-1, started 10768)>
bye <_MainThread(MainThread, started 18156)>


import threading
class MyThread(threading.Thread):
    def run(self):
        print("hi",threading.current_thread().name)
t=MyThread()
t.start()
print("bye",threading.current_thread().name)


o/p:

bye MainThread
hi Thread-1

import threading
class MyThread(threading.Thread):
    def run(self):
        print("hi",threading.current_thread().name)
th=threading.current_thread()
th.name="ram"
t=MyThread()
t.name="sita"
t.start()
print("bye",threading.current_thread().name)  #th.name






import time

def download_file(file_name):
    print(f"Starting download: {file_name}")
    time.sleep(2)  # Simulate the time taken to download
    print(f"Completed download: {file_name}")

# List of files to download
files = ["file1.zip", "file2.zip", "file3.zip"]

# Sequential downloading without threads
for file in files:
    download_file(file)

print("All files have been downloaded.")

Explanation:
Each file is downloaded one after the other in the loop.
No threads are created here, so the downloads occur sequentially.
Timing Comparison:
Sequential: Each file takes 2 seconds to "download". Since we have 3 files, the total time taken will be approximately 3 * 2 = 6 seconds.
Multithreaded: In the multithreaded version, all three downloads happen concurrently, so the total time would be closer to just 2 seconds (the time taken by the slowest task).







import threading
import time
def download_file(file_name):
    print(f"Starting download: {file_name}")
    time.sleep(2)  # Simulating the time taken to download the file
    print(f"Completed download: {file_name}")

# List of files to download
files = ["file1.zip", "file2.zip", "file3.zip"]

# Create a list to store the threads
threads = []

# Create and start a thread for each file download
for file in files:
    thread = threading.Thread(target=download_file, args=(file,))
    threads.append(thread)
    thread.start()

# Wait for all threads to finish
for thread in threads:
    thread.join()

print("All files have been downloaded.")

Explanation:
Thread Creation: For each file in the list, we create a thread using threading.Thread(). The target is the download_file function, and args=(file,) passes the filename to the function.
Start Threads: Each thread is started immediately after creation using the start() method.
Joining Threads: After starting all threads, we call join() on each thread. This ensures that the main program waits until all threads have finished downloading before proceeding.
Parallel Execution: The downloads will happen concurrently, reducing the total time taken for the operation compared to sequential execution.






import threading
import time

def print_numbers():
    for i in range(5):
        print(f"Number: {i}")
        time.sleep(1)  # Simulating a delay

def print_letters():
    for letter in ['A', 'B', 'C', 'D', 'E']:
        print(f"Letter: {letter}")
        time.sleep(1.5)  # Simulating a delay

# Create two threads
t1 = threading.Thread(target=print_numbers)
t2 = threading.Thread(target=print_letters)

# Start the threads
t1.start()
t2.start()

# Wait for both threads to complete
t1.join()
t2.join()

print("Both threads have completed.")





import threading as th
class Test:
	def show(self):
		for i in range(5):
			print("hi ",i,th.current_thread().name)

	def look(self):
		for i in range(5):
			print("bye ",i,th.current_thread().name)
ob=Test()
t1=th.Thread(target=ob.show)
t2=th.Thread(target=ob.look)
t1.name="muna"
t2.name="kuna"
t1.start()
t2.start()
for i in range(5):
	print("ok ",i,th.current_thread().name)







import threading as th
class MyThread1(th.Thread):
	def run(self):
		for i in range(5):
			print("hi ",i,th.current_thread().name)
class MyThread2(th.Thread):
	def run(self):
		for i in range(5):
			print("bye ",i,th.current_thread().name)
t1=MyThread1()
t2=MyThread2()
t1.name="muna"
t2.name="kuna"
t1.start()
t2.start()
for i in range(5):
	print("ok ",i,th.current_thread().name)




import threading

# Define the task to be run in a separate thread
def task():
    for i in range(5):
        print(f"Task running in thread: {threading.current_thread().name}, i = {i}")

# Create a thread and assign the task
t1 = threading.Thread(target=task, name="Worker-1")

# Start the thread (runs task() in parallel)
t1.start()

# Wait for t1 to finish before continuing in the main thread
t1.join() #join(): Makes the main thread wait until t1 completes.

# After the thread completes
print("Main thread execution continues after t1 has finished.")







import threading
import time

# Define the task to be run in a separate thread
def task():
    for i in range(5):
        print(f"Task running in thread: {threading.current_thread().name}, i = {i}")
        time.sleep(2)

# Create a thread and assign the task
t1 = threading.Thread(target=task, name="Worker-1")

# Start the thread (runs task() in parallel)
t1.start()

# Wait for t1 to finish before continuing in the main thread
t1.join(5) #

# After the thread completes
print("Main thread execution continues after t1 has finished.")





import threading

def task(name):
    for i in range(3):
        print(f"{name} running, i = {i}, in thread: {threading.current_thread().name}")

# Create and start multiple threads
t1 = threading.Thread(target=task, args=("Task1",), name="sita")
t2 = threading.Thread(target=task, args=("Task2",), name="Thread-2")

t1.start()
t2.start()

t1.join()
t2.join()

print("Main thread ends.")






import threading

# Define a custom thread class
class MyThread(threading.Thread):
    def __init__(self, name, task_name):
        super().__init__(name=name)  # Set thread name using parent constructor
        self.task_name = task_name

    def run(self):
        for i in range(3):
            print(f"{self.task_name} running, i = {i}, in thread: {threading.current_thread().name}")

# Create thread objects
t1 = MyThread(name="sita", task_name="Task1")
t2 = MyThread(name="Thread-2", task_name="Task2")

# Start both threads
t1.start()
t2.start()

# Wait for threads to finish
t1.join()
t2.join()

print("Main thread ends.")







import threading
import time

def delayed_task():
    for i in range(3):
        print(f"Running i = {i}")
        time.sleep(1)  # Pause for 1 second

t = threading.Thread(target=delayed_task)
t.start()
t.join()

print("Finished after delay.")






import threading
def background():
    while True:
        print("Running in background")

t = threading.Thread(target=background, daemon=True)
t.start()
print("end main part")




import threading
x = 0

def increment():
    global x
    for _ in range(100):
        x += 1
        print("hi ",x)

t1 = threading.Thread(target=increment,daemon=True)
t2 = threading.Thread(target=increment,daemon=True)
t1.start()
t2.start()
print("main",x)




import threading
x = 0

def increment():
    global x
    for _ in range(100):
        x += 1
        print("hi ",threading.currentThread().name,x)

t1 = threading.Thread(target=increment)
t2 = threading.Thread(target=increment)
t1.start()
t2.start()
t1.join()
t2.join()
print("main",x)





import threading
lock = threading.Lock()
x = 0

def increment():
    global x
    for _ in range(100):
        with lock:
            x += 1
            print("hi ",threading.currentThread().name,x)

t1 = threading.Thread(target=increment)
t2 = threading.Thread(target=increment)
t1.start()
t2.start()
t1.join()
t2.join()

print(x)  # Now output is always 200000






import threading

lock = threading.Lock()
x = 0

class IncrementThread(threading.Thread):
    def run(self):
        global x
        for _ in range(100):
            with lock:
                x += 1
                print("hi", threading.current_thread().name, x)

# Create threads
t1 = IncrementThread()
t2 = IncrementThread()

# Set custom names (optional)
t1.name = "Sita"
t2.name = "Gita"

# Start threads
t1.start()
t2.start()

# Wait for completion
t1.join()
t2.join()

print("Final value of x:", x)






import threading
import time

class BankAccount:
    def __init__(self, balance):
        self.balance = balance
        self.lock = threading.Lock()
    def withdraw(self, amount):
        with self.lock:  # Ensure only one thread modifies balance at a time
            print(f"\n{threading.current_thread().name} is trying to withdraw ${amount}")
            if self.balance >= amount:
                print(f"{threading.current_thread().name} - Balance before withdrawal: ${self.balance}")
                time.sleep(1)  # Simulate delay
                self.balance -= amount
                print(f"{threading.current_thread().name} - Withdrawal successful. New balance: ${self.balance}")
            else:
                print(f"{threading.current_thread().name} - Not enough balance. Current balance: ${self.balance}")

# Create shared account object
account = BankAccount(100)

# Create threads simulating ATM and Mobile App
t1 = threading.Thread(target=account.withdraw, args=(70,), name="ATM")
t2 = threading.Thread(target=account.withdraw, args=(50,), name="MobileApp")
t1.start()
t2.start()

t1.join()
t2.join()
print(f"\nFinal account balance: ${account.balance}")




import threading
import time

# Shared resource and condition object
condition = threading.Condition()
data_ready = False
data = None

# Producer Thread
def producer():
    global data_ready, data
    with condition:
        print("Producer: preparing data...")
        time.sleep(2)
        data = "Hello from producer"
        data_ready = True
        print("Producer: data ready, notifying consumer...")
        condition.notify()  # Notify the waiting thread

# Consumer Thread
def consumer():
    global data_ready
    with condition:
        print("Consumer: waiting for data...")
        while not data_ready:
            condition.wait()  # Wait until notified
        print("Consumer: data received:", data)

# Start threads
t1 = threading.Thread(target=consumer)
t2 = threading.Thread(target=producer)

t1.start()