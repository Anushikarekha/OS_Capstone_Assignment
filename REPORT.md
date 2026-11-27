# Project Report: OS Resource Manager

## 1. Abstract
OS Resource Manager is an integrated Python-and-Bash educational application that simulates CPU scheduling, contiguous memory allocation, deadlock safety and disk scheduling. A shared JSON dataset feeds each module, and a common reporting layer produces comparable metrics and execution evidence.

## 2. Problem statement
Operating systems coordinate limited resources. Understanding one algorithm in isolation does not show how different resource-management tasks can be represented, executed, validated and analysed in a single workflow. This project provides a unified simulator with reproducible inputs and outputs.

## 3. Objectives
- Implement multiple algorithms for CPU, memory and disk resource management.
- Check system safety using Banker's algorithm.
- Integrate Python modules through one command-line interface and Bash launcher.
- Compare algorithm performance on common datasets.
- Validate inputs, handle errors and record activity.
- Produce reusable documentation and evidence.

## 4. Architecture
The Bash launcher verifies Python availability and reports host details. The Python application loads JSON, routes requests to independent algorithm modules, displays results and invokes reporting utilities. Algorithm modules are reusable and do not depend on terminal input.

## 5. Data structures
- CPU: list of process dictionaries (`pid`, `arrival`, `burst`); completion-time dictionary; ready queue for Round Robin; Gantt trace list.
- Memory: list of free block sizes and list of allocation requests.
- Deadlock: available vector, allocation matrix, maximum matrix, derived need matrix, finish flags and safe sequence.
- Disk: pending request list, current head and service-order list.
- Reports: list of dictionaries exported to CSV.

## 6. Algorithms
FCFS runs processes by arrival order. Non-preemptive SJF selects the shortest burst among arrived processes. Round Robin gives each ready process a fixed time quantum. First Fit and Best Fit choose suitable free memory blocks. Banker's safety check searches for an order in which all processes can finish. Disk FCFS follows request order, while SSTF repeatedly chooses the nearest pending request.

## 7. Performance measures
CPU waiting time = turnaround time minus burst time. Turnaround time = completion time minus arrival time. The simulator reports average waiting and turnaround times. Disk scheduling reports total head movement and average seek distance. Memory reports allocation success, remaining free blocks and total free memory.

## 8. Testing and reliability
The unit test suite covers normal scheduling, invalid quantum, successful and failed memory allocation, safe and unsafe Banker snapshots, and disk movement/order. Input validation rejects duplicate process IDs, invalid burst/arrival values, inconsistent matrices and invalid disk requests. Exceptions are shown to the user and recorded in `activity.log`.

## 9. Sample observations
On the included dataset, FCFS, SJF and Round Robin can be compared using identical arrivals and burst times. First Fit and Best Fit may allocate the same requests differently while retaining different free-block distributions. SSTF generally reduces seek movement relative to FCFS on some request sequences, but it can favour nearby requests and potentially delay distant requests. Banker's output depends on the current allocation, maximum-claim and available-resource snapshot.

## 10. Conclusion
The project demonstrates modular design, algorithm implementation, Bash/Python integration, validation, testing and automated reporting in one working application. It is a simulation for learning and does not replace actual kernel resource management.
