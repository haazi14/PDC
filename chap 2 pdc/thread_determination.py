import threading
import time

def function_A():
    print(threading.current_thread().name + ' --> starting \n')
    time.sleep(2)
    print(threading.current_thread().name + ' --> exiting \n')

def function_B():
    print(threading.current_thread().name + ' --> starting \n')
    time.sleep(2)
    print(threading.current_thread().name + ' --> exiting \n')

def function_C():
    print(threading.current_thread().name + ' --> starting \n')
    time.sleep(2)
    print(threading.current_thread().name + ' --> exiting \n')


if __name__ == "__main__":
    start_time = time.time()  #  Start time record karte hain

    t1 = threading.Thread(name='function_A', target=function_A)
    t2 = threading.Thread(name='function_B', target=function_B)
    t3 = threading.Thread(name='function_C', target=function_C)

    t1.start()
    t2.start()
    t3.start()

    t1.join()
    t2.join()
    t3.join()

    end_time = time.time()  #  End time record karte hain
    total_time = round(end_time - start_time, 2)

    print(f" All threads have finished execution!")
    print(f" Total execution time: {total_time} seconds\n")
