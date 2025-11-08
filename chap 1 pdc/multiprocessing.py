import time
import math
import random
import multiprocessing

# Simple function to simulate some work
def do_something(size, out_list):
    for i in range(size):
        out_list.append(math.sqrt(random.random() * i))

if __name__ == "__main__":
    start_time = time.time()
    size = 1000000     # number of calculations per process
    procs = 4          # number of processes

    manager = multiprocessing.Manager()
    out_list = manager.list()   # shared list between processes
    jobs = []

    # Create processes
    for i in range(procs):
        process = multiprocessing.Process(
            target=do_something,
            args=(size, out_list)
        )
        jobs.append(process)

    # Start all processes
    for j in jobs:
        j.start()

    # Wait for all to finish
    for j in jobs:
        j.join()

    print("List processing complete.")
    end_time = time.time()
    print("Multiprocessing time =", end_time - start_time)
    print("Total results collected:", len(out_list))
