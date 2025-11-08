from random import randrange
from threading import Barrier, Thread, Lock
from time import ctime, sleep

num_runners = 3
finish_line = Barrier(num_runners)
runners = ['Huey', 'Dewey', 'Louie']
winner = None  # 🏁 Winner track karne ke liye variable
lock = Lock()  # Thread-safe access ke liye lock


def runner():
    global winner
    name = runners.pop()
    sleep(randrange(2, 5))
    print('%s reached the barrier at: %s \n' % (name, ctime()))

    with lock:
        # 🏆 Pehla runner jo barrier pe aata hai usse winner bana do
        global winner
        if winner is None:
            winner = name

    finish_line.wait()


def main():
    threads = []
    print('🏁 START RACE!!!!\n')
    for i in range(num_runners):
        threads.append(Thread(target=runner))
        threads[-1].start()

    for thread in threads:
        thread.join()

    print(f'🎉 Race over! The winner is: {winner} 🏆\n')


if __name__ == "__main__":
    main()
