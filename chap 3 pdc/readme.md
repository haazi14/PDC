
## 1. `pipeline_example.py` – Pipeline Processing

Demonstrates the use of `multiprocessing.Pipe` to send data between processes.

**Functionality:**
- `create_items(pipe)`: Sends numbers 0–9 to a pipe.
- `multiply_items(pipe_1, pipe_2)`: Squares the numbers received from `pipe_1` and sends them to `pipe_2`.
- Main process receives squared numbers and calculates the total sum.

**Key Concepts:**
- `Pipe` for inter-process communication
- Process creation and joining

**Example Output:**

## 2. `barrier_lock_example.py` – Synchronization with Barrier and Lock

Shows how to synchronize multiple processes using a `Barrier` and prevent output overlap with a `Lock`.

**Functionality:**
- `test_with_barrier()`: Waits for other processes at a `Barrier`, then prints timestamp under `Lock`.
- `test_without_barrier()`: Prints timestamp without synchronization.
- Shared list tracks the completion order of processes.

**Key Concepts:**
- `Barrier` for synchronization
- `Lock` for serialized printing
- `Manager().list()` for shared state

## 3. `execution_time_example.py` – Measuring Process Execution Time

Measures and reports how long each process takes to execute.

**Functionality:**
- `myFunc()`: Simulates a 3-second task.
- `wrapper(func, process_times)`: Calls the function and stores the elapsed time in a shared list.
- Demonstrates processes with both custom and default names.

**Key Concepts:**
- Tracking execution time
- Sharing results with `Manager().list()`

## 4. `shared_list_example.py` – Shared List Across Processes

Illustrates how to share and accumulate data across multiple processes using `Manager().list()`.

**Functionality:**
- `myFunc(i, shared_list)`: Prints numbers up to `i` and appends outputs to the shared list.
- Main process collects and prints outputs from all child processes.

**Key Concepts:**
- Sharing data with `Manager().list()`
- Collecting results from multiple processes

## Requirements

- Python 3.x
- No external packages required; uses standard library `multiprocessing`.

## Usage

Run each script individually using Python:

```bash
python pipeline_example.py
python barrier_lock_example.py
python execution_time_example.py
python shared_list_example.py
