import threading
import time
import random

class Box:
    def __init__(self):
        self.lock = threading.RLock()
        self.total_items = 0

    def execute(self, value):
        with self.lock:
            self.total_items += value

    def add(self):
        with self.lock:
            self.execute(1)

    def remove(self):
        with self.lock:
            self.execute(-1)

def adder(box, items):
    print("N° {} items to ADD \n".format(items))
    while items:
        box.add()
        time.sleep(1)
        items -= 1
        print("ADDED one item --> {} item(s) left to ADD \n".format(items))

def remover(box, items):
    print("N° {} items to REMOVE \n".format(items))
    while items:
        box.remove()
        time.sleep(1)
        items -= 1
        print("REMOVED one item --> {} item(s) left to REMOVE \n".format(items))

def main():
    box = Box()
    add_items = random.randint(10, 20)
    remove_items = random.randint(1, 10)

    print("🔹 Items to ADD:", add_items)
    print("🔸 Items to REMOVE:", remove_items, "\n")

    t1 = threading.Thread(target=adder, args=(box, add_items))
    t2 = threading.Thread(target=remover, args=(box, remove_items))
    
    t1.start()
    t2.start()

    t1.join()
    t2.join()

    # 🟢 New functionality: Final result print karna
    print("\n✅ Final Result:")
    print(f"Total items remaining in the box = {box.total_items}\n")

if __name__ == "__main__":
    main()
