# OS Resource Manager
**Integrated Python-and-Bash Operating System Resource Management Simulator**

## Overview
A single menu-driven application simulating four OS resource-management areas:
1. CPU scheduling: FCFS, non-preemptive SJF, Round Robin.
2. Memory allocation: First Fit and Best Fit.
3. Deadlock avoidance: Banker's safety algorithm.
4. Disk scheduling: FCFS and SSTF.
It also exports CSV metrics, a text summary, an optional chart, and an activity log.

## Requirements
- Python 3.9 or newer
- Bash (Linux/macOS/WSL/Git Bash) for `run.sh`
- Optional: install `matplotlib` for chart generation.

## Run
### Linux / macOS / WSL
```bash
chmod +x run.sh
./run.sh
```
Run all modules automatically:
```bash
./run.sh --demo
```
Use a different JSON dataset:
```bash
./run.sh --input sample_input.json --demo
```

### Windows
```powershell
py -m pip install -r requirements.txt
py -m os_simulator.app
py -m os_simulator.app --demo
```
Or use `run.bat`.

## Menu
- 1: Run all modules and export reports
- 2: CPU scheduling comparison
- 3: Memory allocation
- 4: Banker's safety check
- 5: Disk scheduling
- 0: Exit

## Input format
Edit `sample_input.json`. CPU processes need unique `pid`, non-negative integer `arrival`, and positive integer `burst`. Memory sizes and disk cylinders must be positive/non-negative integers as appropriate. Banker's matrices must have consistent dimensions and maximum claims cannot be below allocations.

## Output files
Generated in `output/`:
- `cpu_comparison.csv`
- per-algorithm process metric CSV files
- `summary.txt`
- `cpu_comparison.png` (if Matplotlib is installed)

`activity.log` records startup, successful runs and errors.

## Design / data flow
`run.sh` -> `os_simulator.app` -> algorithm modules -> reporting module -> `output/`.
All modules accept Python data structures; JSON is the common external input format. The same dataset is used for algorithm comparisons to make results fair.

## Algorithms and metrics
- FCFS: arrival-order non-preemptive scheduling.
- SJF: shortest available burst, non-preemptive.
- Round Robin: time quantum from JSON.
- CPU waiting = turnaround - burst; turnaround = completion - arrival.
- First Fit selects the first sufficiently large free block; Best Fit selects the smallest sufficiently large free block. Splitting leaves the remainder as a free block.
- Banker's algorithm repeatedly finds a process whose remaining need is no greater than currently available work, then releases its allocation.
- Disk FCFS services requests in given order; SSTF chooses the closest pending cylinder.
- Disk movement is the sum of absolute head-position changes.

## Testing
Run:
```bash
python -m unittest discover -s tests -v
```

## Limitations / assumptions
This is an educational simulator, not a kernel or real-time OS scheduler. SJF is non-preemptive. Memory uses variable-sized contiguous partitions and does not model compaction. Banker's algorithm checks safety for a fixed snapshot; it does not issue live resource requests. Disk geometry limits are not modelled.
