import os
import threading




def worker():
    while True:
        pass


print("proess id : ",os.getpid())
print("thread count : ",threading.active_count())

for thread in threading.enumerate():
    print(thread)

for i in range(5):
    threading.Thread(target=worker).start()


print("proess id : ",os.getpid())
print("thread count : ",threading.active_count())

for thread in threading.enumerate():
    print(thread)