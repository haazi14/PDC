import time
import threading
import math
import random

# Yeh function kuch kaam karega (e.g. random numbers ka square root nikalna)
def do_something(size, out_list):
    for i in range(size):
        num = random.random() * 1000
        out_list.append(math.sqrt(num))  # heavy computation jaisa kaam

if __name__ == "__main__":
    start_time = time.time()
    size = 1000000   # har thread ka kaam (kitne numbers process kare)
    threads = 5      # total threads
    jobs = []

    # Threads create kar rahe hain
    for i in range(threads):
        out_list = []
        # ⚠️ yahan function ko call nahi karna, sirf reference dena hai
        thread = threading.Thread(target=do_something, args=(size, out_list))
        jobs.append(thread)

    # Threads start kar rahe hain
    for j in jobs:
        j.start()

    # Sab threads khatam hone ka wait
    for j in jobs:
        j.join()

    print("List processing complete.")
    end_time = time.time()
    print("Multithreading time =", end_time - start_time)
