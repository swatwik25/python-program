'''
import threading
import time

balance = 1000

def withdraw(amount):
    global balance
    temp = balance
    time.sleep(1)      # Simulate processing time
    temp = temp - amount
    balance = temp

t1 = threading.Thread(target=withdraw, args=(500,))
t2 = threading.Thread(target=withdraw, args=(300,))
t2.start()
t1.start()

t2.join()
t1.join()
print("Final Balance =", balance)
'''
'''
import threading
import time

balance = 1000
lock = threading.Lock()
def withdraw(amount):
    global balance
    lock.acquire()
    temp = balance
    time.sleep(1)
    temp = temp - amount
    balance = temp
    lock.release()
t1 = threading.Thread(target=withdraw, args=(500,))
t2 = threading.Thread(target=withdraw, args=(300,))
t1.start()
t2.start()
t1.join()
t2.join()
print("Final Balance =", balance)
'''
import threading
import time
class Bank(threading.Thread):
    lock = threading.Lock()      
    balance = 1000               
    def __init__(self, amount):
        threading.Thread.__init__(self)
        self.amount = amount
    def run(self):
        self.lock.acquire()
        print(threading.current_thread().name,"entered. Balance =", Bank.balance)
        temp = Bank.balance
        time.sleep(1)           
        temp = temp - self.amount
        Bank.balance = temp
        self.lock.release()
t1 = Bank(500)
t2 = Bank(300)
t1.start()
t2.start()
t1.join()
t2.join()
print("balance",Bank.balance)




