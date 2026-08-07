'''import time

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
'''

import threading as th





import threading
import time

def print_numbers():
    for i in range(5):
        print(f"Number: {i}")
        time.sleep(1)  # Simulating a delay

def print_letters():
    for letter in ['A', 'B', 'C', 'D', 'E']:
        print(f"Letter: {letter}")
        time.sleep(1)  # Simulating a delay

# Create two threads
t1 = threading.Thread(target=print_numbers)
t2 = threading.Thread(target=print_letters)
# Start the threads
t1.start()
t2.start()
# Wait for both threads to complete
t1.join(2)
t2.join(2)
for i in range(3):
    print("hii")