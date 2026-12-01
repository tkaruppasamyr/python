import os
import threading
import multiprocessing as mp


def worker():
    while True:
        pass


print("hi my name: ",__name__)

if __name__ == '__main__':


    print("proess id : ",os.getpid())
    print("thread count : ",threading.active_count())

    for thread in threading.enumerate():
        print(thread)

    for i in range(3):
        mp.Process(target=worker).start()


    print("proess id : ",os.getpid())
    print("thread count : ",threading.active_count())

    for thread in threading.enumerate():
        print(thread)