import logging
import threading
import time
import random
from queue import Queue

# Logging setup
LOG_FORMAT = '%(asctime)s %(threadName)-17s %(levelname)-8s %(message)s'
logging.basicConfig(level=logging.INFO, format=LOG_FORMAT)

# Shared queue (buffer)
buffer = Queue(maxsize=5)

# Event to stop threads after some time
stop_event = threading.Event()

def producer():
    while not stop_event.is_set():
        if not buffer.full():
            item = random.randint(1, 1000)
            buffer.put(item)
            logging.info(f'Produced item: {item} | Buffer size: {buffer.qsize()}')
            time.sleep(random.uniform(0.5, 2))  # Random delay
        else:
            logging.info('Buffer is full! Producer waiting...')
            time.sleep(1)

def consumer():
    while not stop_event.is_set():
        if not buffer.empty():
            item = buffer.get()
            logging.info(f'Consumed item: {item} | Buffer size: {buffer.qsize()}')
            time.sleep(random.uniform(0.5, 2))
        else:
            logging.info('Buffer empty! Consumer waiting...')
            time.sleep(1)

def main():
    producers = [threading.Thread(target=producer, name=f'Producer-{i+1}') for i in range(2)]
    consumers = [threading.Thread(target=consumer, name=f'Consumer-{i+1}') for i in range(3)]

    # Start all threads
    for t in producers + consumers:
        t.start()

    # Run for some seconds
    time.sleep(10)
    stop_event.set()

    # Wait for all threads to finish
    for t in producers + consumers:
        t.join()

    logging.info("All threads stopped. Final buffer size: {}".format(buffer.qsize()))

if __name__ == "__main__":
    main()
