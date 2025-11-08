# Python Script Overview

This Python script demonstrates multiple functionalities:

1. **Basic List Operations**:
   - Calculates the **sum** and **average** of a predefined list of numbers.
   - Checks if a user-input number is **positive, negative, or zero**.

2. **Multiprocessing Example**:
   - Uses the `multiprocessing` module to perform heavy computations concurrently.
   - Computes the square root of random numbers in parallel processes.
   - Demonstrates the use of a shared list (`Manager.list()`) across multiple processes.
   - Measures execution time for multiprocessing.

3. **Multithreading Example**:
   - Uses the `threading` module to perform similar heavy computations using threads.
   - Each thread processes a large number of calculations independently.
   - Measures execution time for multithreading.
   - Highlights the difference in performance compared to multiprocessing.

---

## How to Run

1. Make sure you have **Python 3.x** installed.
2. Save the script in a file, for example: `main.py`.
3. Open terminal or command prompt and run:

```bash
python main.py
