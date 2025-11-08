# Python Threading Examples

This repository contains multiple examples demonstrating **Python threading concepts** including barriers, locks, producer-consumer patterns, and thread-safe operations.

---

## Table of Contents

1. [Race Condition Example](#race-condition-example)
2. [Thread-Safe Box Operations](#thread-safe-box-operations)
3. [Producer-Consumer Using Queue](#producer-consumer-using-queue)
4. [Simple Thread Execution](#simple-thread-execution)
5. [How to Run](#how-to-run)

---

## Race Condition Example

**File:** `race.py`

This script simulates a race between 3 runners (`Huey`, `Dewey`, `Louie`) using **`threading.Barrier`**.  

- Each runner sleeps for a random time before reaching the barrier.
- The first runner to reach the barrier is declared the winner.
- Thread-safe access to the winner variable is ensured using a **`Lock`**.

**Key Concepts:**
- `Barrier` for synchronization
- `Lock` for thread-safe operations
- `Thread` creation and joining

**Usage:**

```bash
python race.py
